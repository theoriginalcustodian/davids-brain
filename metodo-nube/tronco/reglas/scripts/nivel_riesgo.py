# -*- coding: utf-8 -*-
"""Calcula el nivel de riesgo de un cambio a partir de los archivos que toca, para decidir cuánto control lleva.

Niveles (la tabla, los patrones y el control de cada nivel viven en un JSON, no en este script):
  0  documentación o sólo comentarios           → comprobación por código
  1  tests, experimentos, herramientas y otro .md → un auditor, sólo los tests afectados
  2  código o configuración que corre, y prompts  → protocolo completo

El nivel del cambio es el MAYOR de sus archivos. Dos modos:
  --repo DIR --base SHA --head SHA   mira el diff real (desde la base común). En los archivos de las extensiones
                                     declaradas en `solo_comentarios`, si el árbol de sintaxis sin docstrings es
                                     idéntico antes y después, el archivo cuenta como nivel 0.
  --archivos RUTA...                 sólo por ruta, para un cambio que todavía no tiene commits.

Para una re-auditoría, --base es el sha YA AUDITADO: el nivel sale del delta, no del PR entero.

Límites declarados: «sólo comentarios» se comprueba únicamente donde hay analizador (hoy Python); en los demás
lenguajes decide la ruta. Un texto que el código carga en ejecución y no está bajo un patrón de nivel 2 se
clasifica por su extensión: el proyecto lo declara en su --config. No llama a ningún modelo.
Salida 0 siempre que pudo calcular; 2 = error de uso.
"""
from __future__ import annotations

import argparse
import ast
import fnmatch
import json
import os
import subprocess
import sys
from pathlib import Path, PurePosixPath
from typing import NoReturn

CONFIG_DEFECTO = Path.home() / ".claude" / "references" / "plantillas-patrones" / "niveles_riesgo.json"


def salir(motivo: str) -> NoReturn:
    print("uso:", motivo, file=sys.stderr)
    sys.exit(2)


def cargar_config(arg: str | None) -> dict:
    ruta = Path(arg or os.environ.get("NIVELES_RIESGO_CONFIG") or CONFIG_DEFECTO)
    if not ruta.is_file():
        salir(f"no existe la configuración de niveles {ruta}")
    cfg = json.loads(ruta.read_text(encoding="utf-8"))
    for clave in ("por_defecto", "reglas", "controles", "suites_admitidas"):
        if clave not in cfg:
            salir(f"a {ruta} le falta la clave «{clave}»")
    return cfg


def coincide(ruta: str, patron: str) -> bool:
    if patron.startswith("/"):
        return fnmatch.fnmatchcase(ruta, patron[1:])
    return fnmatch.fnmatchcase(ruta, patron) or fnmatch.fnmatchcase(ruta, "*/" + patron)


def nivel_por_ruta(ruta: str, cfg: dict) -> tuple[int, str]:
    for regla in cfg["reglas"]:
        if coincide(ruta, regla["patron"]):
            return int(regla["nivel"]), f"{regla['motivo']} ({regla['patron']})"
    return int(cfg["por_defecto"]), cfg.get("motivo_por_defecto", "sin regla")


def git(repo: Path, *args: str) -> bytes:
    r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True)
    if r.returncode != 0:
        salir(f"git {' '.join(args)} falló: {r.stderr.decode('utf-8', 'replace').strip()}")
    return r.stdout


def contenido(repo: Path, sha: str, ruta: str) -> str | None:
    r = subprocess.run(["git", "-C", str(repo), "show", f"{sha}:{ruta}"], capture_output=True)
    if r.returncode != 0:
        return None
    try:
        return r.stdout.decode("utf-8")
    except UnicodeDecodeError:
        return None


def arbol_sin_docstrings(fuente: str) -> str | None:
    """El árbol de sintaxis como texto, sin docstrings ni posiciones. None si no se puede analizar."""
    try:
        arbol = ast.parse(fuente)
    except (SyntaxError, ValueError):
        return None
    for nodo in ast.walk(arbol):
        if isinstance(nodo, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            cuerpo = nodo.body
            if cuerpo and isinstance(cuerpo[0], ast.Expr) and isinstance(cuerpo[0].value, ast.Constant) \
                    and isinstance(cuerpo[0].value.value, str):
                nodo.body = cuerpo[1:] or [ast.Pass()]
    return ast.dump(arbol)


def solo_comentarios(repo: Path, base: str, head: str, ruta: str) -> bool:
    antes, despues = contenido(repo, base, ruta), contenido(repo, head, ruta)
    if antes is None or despues is None:
        return False
    a, d = arbol_sin_docstrings(antes), arbol_sin_docstrings(despues)
    return a is not None and a == d


def cambios(repo: Path, base: str, head: str) -> tuple[str, list[tuple[str, str]]]:
    comun = subprocess.run(["git", "-C", str(repo), "merge-base", base, head], capture_output=True)
    desde = comun.stdout.decode().strip() if comun.returncode == 0 and comun.stdout.strip() else base
    crudo = git(repo, "diff", "--name-status", "--no-renames", "--no-relative", "-z", desde, head).decode("utf-8", "replace")
    partes = [p for p in crudo.split("\0") if p]
    return desde, [(partes[i], partes[i + 1]) for i in range(0, len(partes) - 1, 2)]


def clasificar(cfg: dict, archivos: list[tuple[str, str]], repo: Path | None = None,
               base: str | None = None, head: str | None = None) -> dict:
    sc = cfg.get("solo_comentarios") or {}
    filas = []
    for estado, ruta in archivos:
        ruta = PurePosixPath(ruta.replace("\\", "/")).as_posix()
        nivel, motivo = nivel_por_ruta(ruta, cfg)
        if repo and estado == "M" and PurePosixPath(ruta).suffix in sc.get("extensiones", []) \
                and int(sc["nivel"]) < nivel and solo_comentarios(repo, base, head, ruta):
            nivel, motivo = int(sc["nivel"]), sc["motivo"]
        filas.append({"ruta": ruta, "estado": estado, "nivel": nivel, "motivo": motivo})
    nivel = max((f["nivel"] for f in filas), default=0)
    return {"nivel": nivel, "control": cfg["controles"][str(nivel)],
            "suites_admitidas": cfg["suites_admitidas"][str(nivel)],
            "base": base, "head": head, "archivos": filas}


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--repo", type=Path, help="directorio del repositorio git")
    p.add_argument("--base", help="sha base (en una re-auditoría, el sha ya auditado)")
    p.add_argument("--head", help="sha del cambio")
    p.add_argument("--archivos", nargs="+", help="rutas, para clasificar sin mirar contenido")
    p.add_argument("--config", help="JSON de niveles del proyecto (por defecto, el general)")
    p.add_argument("--json", action="store_true", help="salida en JSON")
    a = p.parse_args()
    cfg = cargar_config(a.config)
    if a.archivos and not (a.repo or a.base or a.head):
        r = clasificar(cfg, [("?", x) for x in a.archivos])
    elif a.repo and a.base and a.head and not a.archivos:
        if not a.repo.is_dir():
            salir(f"no existe {a.repo}")
        desde, lista = cambios(a.repo, a.base, a.head)
        if not lista:
            salir(f"{a.base}..{a.head} no tiene cambios: ¿los sha están invertidos?")
        r = clasificar(cfg, lista, a.repo, desde, a.head)
    else:
        salir("o bien --repo DIR --base SHA --head SHA, o bien --archivos RUTA...")
    if a.json:
        print(json.dumps(r, ensure_ascii=False))
    else:
        print(f"NIVEL {r['nivel']} · {len(r['archivos'])} archivo(s) · control: {r['control']}")
        for f in sorted(r["archivos"], key=lambda x: (-x["nivel"], x["ruta"])):
            print(f"  {f['nivel']} {f['estado']} {f['ruta']} — {f['motivo']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
