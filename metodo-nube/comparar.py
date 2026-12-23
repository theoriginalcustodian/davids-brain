#!/usr/bin/env python3
"""Compara los cuatro repos de coordinación con el tronco común, y lo copia cuando se pide.

  python3 metodo-nube/comparar.py                      lee main de cada repo por la API de GitHub (gh)
  python3 metodo-nube/comparar.py --clones <carpeta>   lee clones locales (<carpeta>/<repo>)
  python3 metodo-nube/comparar.py --clones <carpeta> --copiar   además escribe el tronco en esos clones

Salida: 0 todo igual; 1 hay diferencias; 2 no se pudo comprobar (falta un clon, falló la red). Sólo usa la biblioteca
estándar. No escribe nunca en GitHub: después de --copiar se revisa el diff y se abre un PR en cada repo.
"""
import argparse
import base64
import json
import re
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRONCO = AQUI / "tronco"
INSTRUCCIONES = "INSTRUCCIONES-PROYECTO.md"
HUECO = "{{PROPIO}}"


class NoSePudo(Exception):
    """No hay forma de leer el repo: ni igual ni distinto."""


def gh(ruta):
    r = subprocess.run(["gh", "api", ruta], capture_output=True, text=True)
    if r.returncode:
        raise NoSePudo(f"gh api {ruta}: {r.stderr.strip()[:160]}")
    return json.loads(r.stdout)


class Remoto:
    def __init__(self, owner, repo):
        self.base = f"repos/{owner}/{repo}"
        arbol = gh(f"{self.base}/git/trees/main?recursive=1")
        if arbol.get("truncated"):
            raise NoSePudo(f"{repo}: GitHub devolvió la lista de archivos incompleta")
        self.blobs = {e["path"]: e["sha"] for e in arbol["tree"] if e["type"] == "blob"}

    def leer(self, ruta):
        if ruta not in self.blobs:
            return None
        return base64.b64decode(gh(f"{self.base}/git/blobs/{self.blobs[ruta]}")["content"])


class Local:
    def __init__(self, raiz):
        if not (raiz / ".git").exists():
            raise NoSePudo(f"no hay un clon en {raiz}")
        self.raiz = raiz

    def leer(self, ruta):
        p = self.raiz / ruta
        return p.read_bytes() if p.is_file() else None


def normal(datos):
    """El fin de línea de Windows no cuenta como diferencia."""
    return datos.replace(b"\r\n", b"\n")


def esperado(ruta, excepciones):
    datos = normal((TRONCO / ruta).read_bytes())
    for viejo, nuevo in excepciones.get(ruta, {}).get("reemplazos", []):
        if datos.count(viejo.encode()) != 1:
            raise SystemExit(f"proyectos.json: «{viejo}» no aparece una sola vez en tronco/{ruta}")
        datos = datos.replace(viejo.encode(), nuevo.encode())
    return datos


def sin_codigo(texto):
    return re.sub(r"^```.*?^```", "", texto, flags=re.S | re.M)


def revisar(fuente, proyecto, conf, rutas):
    fallas = []
    for ruta in rutas:
        hay = fuente.leer(ruta)
        if hay is None:
            fallas.append(f"falta {ruta}")
        elif normal(hay) != esperado(ruta, proyecto["excepciones"]):
            fallas.append(f"distinto del tronco: {ruta}")
    for ruta, titulos in conf["secciones"].items():
        hay = fuente.leer(ruta)
        if hay is None:
            fallas.append(f"falta {ruta}")
            continue
        tiene = re.findall(r"^## (.+?)\s*$", sin_codigo(normal(hay).decode()), flags=re.M)
        if tiene != titulos:
            fallas.append(f"{ruta}: las secciones no son las comunes, en el mismo orden")
    hay = fuente.leer(INSTRUCCIONES)
    if hay is None:
        fallas.append(f"falta {INSTRUCCIONES}")
    else:
        texto, desde = normal(hay).decode().rstrip(), 0
        plantilla = (AQUI / "INSTRUCCIONES-PLANTILLA.md").read_text(encoding="utf-8").rstrip()
        for i, trozo in enumerate(t for t in plantilla.split(HUECO) if t.strip()):
            donde = texto.find(trozo.rstrip() if i == 0 else trozo, desde)
            if donde < 0:
                titulo = trozo.strip().splitlines()[0]
                fallas.append(f"{INSTRUCCIONES}: cambió un bloque común, el que empieza en «{titulo}»")
                break
            desde = donde + len(trozo.rstrip())
    return fallas


def revisar_etiquetas(owner, repo, comunes):
    tiene = {e["name"]: e["color"] for e in gh(f"repos/{owner}/{repo}/labels?per_page=100")}
    return [f"etiqueta {n}: " + ("falta" if n not in tiene else f"color {tiene[n]}, tendría que ser {c}")
            for n, c in comunes.items() if tiene.get(n) != c]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--clones", type=Path, help="carpeta que tiene los clones de los cuatro repos")
    ap.add_argument("--copiar", action="store_true", help="escribe el tronco en los clones (pide --clones)")
    ap.add_argument("--sin-etiquetas", action="store_true", help="no consulta las etiquetas en GitHub")
    a = ap.parse_args()
    if a.copiar and not a.clones:
        ap.error("--copiar necesita --clones")

    conf = json.loads((AQUI / "proyectos.json").read_text(encoding="utf-8"))
    rutas = sorted(p.relative_to(TRONCO).as_posix() for p in TRONCO.rglob("*")
                   if p.is_file() and "__pycache__" not in p.parts)
    if f"Versión del método: {conf['version']}" not in (TRONCO / "METODO-NUBE.md").read_text(encoding="utf-8"):
        print("AVISO: la versión de proyectos.json no es la de tronco/METODO-NUBE.md")
        return 1

    salida = 0
    print(f"Tronco común, versión {conf['version']}: {len(rutas)} archivos\n")
    for nombre, p in conf["proyectos"].items():
        try:
            fuente = Local(a.clones / p["repo"]) if a.clones else Remoto(conf["owner"], p["repo"])
            if a.copiar:
                for ruta in rutas:
                    destino = a.clones / p["repo"] / ruta
                    destino.parent.mkdir(parents=True, exist_ok=True)
                    destino.write_bytes(esperado(ruta, p["excepciones"]))
            fallas = revisar(fuente, p, conf, rutas)
            if not a.sin_etiquetas:
                fallas += revisar_etiquetas(conf["owner"], p["repo"], conf["etiquetas"])
        except NoSePudo as e:
            print(f"NO SE PUDO  {nombre}: {e}")
            salida = 2
            continue
        print(f"{'DISTINTO' if fallas else 'IGUAL   '}    {nombre} ({p['repo']})")
        for f in fallas:
            print(f"              - {f}")
        for ruta, ex in p["excepciones"].items():
            print(f"              excepción declarada: {ruta}. {ex['motivo']}")
        if fallas and salida == 0:
            salida = 1
    return salida


if __name__ == "__main__":
    sys.exit(main())
