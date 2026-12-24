# -*- coding: utf-8 -*-
"""Valida un despacho: que traiga el bloque `despacho` completo y que el control pedido sea el de su nivel.

Reutiliza `validar_plantilla.py` (campos obligatorios, derivados de la plantilla) y `nivel_riesgo.py` (la tabla
de niveles y de suites admitidas, que vive en su JSON). Sobre cada bloque `despacho` comprueba además:

  1. «Nivel de riesgo» empieza con «NIVEL 0», «NIVEL 1» o «NIVEL 2» (la primera línea de nivel_riesgo.py).
  2. «Suite» empieza con una palabra admitida para ese nivel; si pide más (p. ej. `completa` en nivel 0 o 1),
     «Excepción al nivel» tiene que traer un motivo y no `ninguna`.
  3. «Presupuesto» trae un tiempo (minutos u horas).
  4. Con --repo, si «Cambio» trae `<base>..<head>`, recalcula el nivel sobre ese diff y rechaza si no coincide
     con el declarado (si hay varios rangos, cuenta el más alto; uno sin cambios es una falla). Con --repo y sin esos sha también rechaza; sin --repo avisa «NIVEL NO COMPROBADO».

Salida 1 si algo falla, 2 = error de uso. No llama a ningún modelo.
Límite declarado: no juzga si la lista de «Qué comprobar» es la correcta; sólo que el control sea proporcional.
"""
from __future__ import annotations

import argparse
import importlib.util
import re
import sys
from pathlib import Path

NOMBRE = "despacho"
RX_NIVEL = re.compile(r"^\W*(?:nivel\s+)?([0-9])\b", re.IGNORECASE)
RX_PALABRA = re.compile(r"[a-záéíóúñ]+", re.IGNORECASE)
RX_TIEMPO = re.compile(r"\d+(?:[.,]\d+)?\s*(?:min|minutos?|h|horas?)\b", re.IGNORECASE)
RX_CAMBIO = re.compile(r"\b([0-9a-f]{7,40})\.\.([0-9a-f]{7,40})\b")


def cargar(nombre: str):
    ruta = Path(__file__).with_name(f"{nombre}.py")
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    if spec is None or spec.loader is None:
        sys.exit(f"uso: no se puede cargar {ruta}")
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def primera_palabra(valor: str) -> str:
    m = RX_PALABRA.search(valor)
    return m.group(0).lower() if m else ""


def coherencia(ruta: Path, linea: int, campos: dict[str, str], cfg: dict, nr, repo: Path | None) -> list[str]:
    donde = f"{ruta}:{linea} [{NOMBRE}]"
    fallas: list[str] = []
    m = RX_NIVEL.match(campos.get("Nivel de riesgo", ""))
    if not m or m.group(1) not in cfg["controles"]:
        return [f"{donde} «Nivel de riesgo» tiene que empezar con «NIVEL n», con n en {sorted(cfg['controles'])}"]
    nivel = m.group(1)
    suite = primera_palabra(campos.get("Suite", ""))
    todas = sorted({s for lista in cfg["suites_admitidas"].values() for s in lista})
    sin_excepcion = primera_palabra(campos.get("Excepción al nivel", "")) == "ninguna"
    if suite not in todas:
        fallas.append(f"{donde} «Suite» tiene que empezar con una de {todas}")
    elif suite not in cfg["suites_admitidas"][nivel] and sin_excepcion:
        fallas.append(f"{donde} pide suite «{suite}» en un cambio de nivel {nivel} "
                      f"(admite {cfg['suites_admitidas'][nivel]}: {cfg['controles'][nivel]}) "
                      f"y «Excepción al nivel» dice «ninguna»")
    if not RX_TIEMPO.search(campos.get("Presupuesto", "")):
        fallas.append(f"{donde} «Presupuesto» no trae un tiempo en minutos u horas")
    rangos = list(RX_CAMBIO.finditer(campos.get("Cambio", "")))
    if repo and not rangos:
        fallas.append(f"{donde} «Cambio» no trae `<base>..<head>`: con --repo no se puede comprobar el nivel")
    elif repo:
        reales = []
        for r in rangos:
            desde, lista = nr.cambios(repo, r.group(1), r.group(2))
            if lista:
                reales.append(nr.clasificar(cfg, lista, repo, desde, r.group(2))["nivel"])
            else:
                fallas.append(f"{donde} {r.group(0)} no tiene cambios: ¿los sha están invertidos?")
        if reales and str(max(reales)) != nivel:
            fallas.append(f"{donde} declara nivel {nivel} y «Cambio» da nivel {max(reales)}")
    return fallas


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("archivos", nargs="+", type=Path)
    p.add_argument("--repo", type=Path, help="repositorio para recalcular el nivel sobre «Cambio»")
    p.add_argument("--config", help="JSON de niveles del proyecto")
    p.add_argument("--plantillas", help="directorio de plantillas")
    a = p.parse_args()
    vp, nr = cargar("validar_plantilla"), cargar("nivel_riesgo")
    d, cfg = vp.dir_plantillas(a.plantillas), nr.cargar_config(a.config)
    fallas: list[str] = []
    for ruta in a.archivos:
        if not ruta.is_file():
            sys.exit(f"uso: no existe {ruta}")
        propias = vp.validar(ruta, d, [NOMBRE], [], vp.CONTEO_DEFECTO)
        fallas += propias
        if propias:
            continue
        for nombre, linea, campos in vp.bloques(ruta.read_text(encoding="utf-8")):
            if nombre == NOMBRE:
                fallas += coherencia(ruta, linea, campos, cfg, nr, a.repo)
    for f in fallas:
        print("FALTA ·", f)
    print(f"{'RECHAZADO' if fallas else 'ok'} · {len(a.archivos)} archivo(s) · {len(fallas)} falla(s)")
    if not a.repo:
        print("NIVEL NO COMPROBADO · es el declarado; se recalcula sobre el sha final antes de mergear")
    return 1 if fallas else 0


if __name__ == "__main__":
    sys.exit(main())
