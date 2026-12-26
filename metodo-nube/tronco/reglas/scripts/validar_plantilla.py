# -*- coding: utf-8 -*-
"""Valida que un documento traiga completos los bloques de plantilla que declara.

Las plantillas viven en un directorio (por defecto ~/.claude/references/plantillas-patrones, o el de la
variable PLANTILLAS_PATRONES_DIR). Los campos obligatorios de cada plantilla se DERIVAN del archivo de la
plantilla: son las líneas `- **Campo:** ...` que hay entre `<!-- plantilla: NOMBRE -->` y
`<!-- fin plantilla -->`. No hay lista de campos escrita a mano en este script.

Un documento declara un bloque con `<!-- plantilla: NOMBRE -->`; el bloque termina en `<!-- fin plantilla -->`,
en la marca siguiente o al final del archivo.

Falla (salida 1) si: falta un campo, un campo está vacío o con un marcador de pendiente, un campo conserva el
texto de la plantilla, o falta un bloque exigido (`--exigir`, o `--exigir-si-conteo` cuando el documento trae
un conteo de errores). Salida 2: error de uso. No llama a ningún modelo.

Límite declarado: comprueba que el campo esté y no esté vacío; no juzga si lo escrito es correcto.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

MARCA = re.compile(r"<!--\s*plantilla:\s*([a-z0-9-]+)\s*-->")
FIN = re.compile(r"<!--\s*fin plantilla\s*-->")
CAMPO = re.compile(r"^\s*[-*]\s*\*\*(.+?):\*\*\s*(.*)$")
PENDIENTE = {"pendiente", "todo", "tbd", "?", "n/a", "na", "-", "…", "...", "xxx"}
CONTEO_DEFECTO = r"\b\d+\s+(?:de\s+\d+\s+)?(?:errores|error|fallos|fallas|defectos)\b"


def dir_plantillas(arg: str | None) -> Path:
    d = Path(arg or os.environ.get("PLANTILLAS_PATRONES_DIR")
             or Path.home() / ".claude" / "references" / "plantillas-patrones")
    if not d.is_dir():
        sys.exit(f"uso: no existe el directorio de plantillas {d}")
    return d


def bloques(texto: str) -> list[tuple[str, int, dict[str, str]]]:
    """[(nombre, línea de la marca, {campo: valor})] de cada bloque declarado en el texto."""
    salida: list[tuple[str, int, dict[str, str]]] = []
    actual: dict[str, str] | None = None
    ultimo: str | None = None
    for n, linea in enumerate(texto.splitlines(), 1):
        m = MARCA.search(linea)
        if m:
            actual, ultimo = {}, None
            salida.append((m.group(1), n, actual))
            continue
        if actual is None:
            continue
        if FIN.search(linea):
            actual, ultimo = None, None
            continue
        c = CAMPO.match(linea)
        if c:
            ultimo = c.group(1).strip()
            actual[ultimo] = c.group(2).strip()
        elif ultimo and linea.strip() and not linea.lstrip().startswith("#"):
            actual[ultimo] = (actual[ultimo] + "\n" + linea.strip()).strip()
        elif actual and linea.lstrip().startswith("|"):  # tabla separada de su campo por un renglón en blanco
            campo = next(reversed(actual))
            actual[campo] = (actual[campo] + "\n" + linea.strip()).strip()
        elif not linea.strip():
            ultimo = None
    return salida


def cargar_plantilla(d: Path, nombre: str) -> dict[str, str]:
    f = d / f"{nombre}.md"
    if not f.is_file():
        sys.exit(f"uso: no existe la plantilla «{nombre}» en {d}")
    propios = [b for b in bloques(f.read_text(encoding="utf-8")) if b[0] == nombre]
    if len(propios) != 1 or not propios[0][2]:
        sys.exit(f"uso: la plantilla {f} debe declarar un bloque «{nombre}» con campos")
    return propios[0][2]


def vacio(valor: str) -> bool:
    v = valor.strip().strip(".").lower()
    return len(v) < 3 or v in PENDIENTE or bool(re.fullmatch(r"<[^>]*>", valor.strip()))


def validar(ruta: Path, d: Path, exigir: list[str], exigir_si_conteo: list[str], patron: str) -> list[str]:
    texto = ruta.read_text(encoding="utf-8")
    fallas: list[str] = []
    encontrados = bloques(texto)
    for nombre, linea, campos in encontrados:
        modelo = cargar_plantilla(d, nombre)
        for campo, texto_modelo in modelo.items():
            if campo not in campos:
                fallas.append(f"{ruta}:{linea} [{nombre}] falta el campo «{campo}»")
            elif vacio(campos[campo]):
                fallas.append(f"{ruta}:{linea} [{nombre}] el campo «{campo}» está vacío o pendiente")
            elif campos[campo] == texto_modelo:
                fallas.append(f"{ruta}:{linea} [{nombre}] el campo «{campo}» conserva el texto de la plantilla")
    presentes = {b[0] for b in encontrados}
    for nombre in exigir:
        cargar_plantilla(d, nombre)
        if nombre not in presentes:
            fallas.append(f"{ruta} falta un bloque «{nombre}», que es obligatorio para este documento")
    hallado = re.search(patron, texto, re.IGNORECASE)
    if hallado:
        for nombre in exigir_si_conteo:
            cargar_plantilla(d, nombre)
            if nombre not in presentes:
                n = texto.count("\n", 0, hallado.start()) + 1
                fallas.append(f"{ruta}:{n} trae un conteo («{hallado.group(0)}») y no trae un bloque «{nombre}»")
    return fallas


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("archivos", nargs="+", type=Path)
    p.add_argument("--plantillas", help="directorio de plantillas")
    p.add_argument("--exigir", action="append", default=[], metavar="NOMBRE",
                   help="el documento debe traer al menos un bloque de esta plantilla (repetible)")
    p.add_argument("--exigir-si-conteo", action="append", default=[], metavar="NOMBRE",
                   help="exigir el bloque sólo si el documento trae un conteo de errores (repetible)")
    p.add_argument("--patron-conteo", default=CONTEO_DEFECTO, help="expresión regular que detecta un conteo")
    p.add_argument("--json", action="store_true", help="salida en JSON")
    a = p.parse_args()
    d = dir_plantillas(a.plantillas)
    fallas: list[str] = []
    for ruta in a.archivos:
        if not ruta.is_file():
            sys.exit(f"uso: no existe {ruta}")
        fallas += validar(ruta, d, a.exigir, a.exigir_si_conteo, a.patron_conteo)
    if a.json:
        print(json.dumps({"ok": not fallas, "fallas": fallas, "archivos": [str(x) for x in a.archivos]},
                         ensure_ascii=False))
    else:
        for f in fallas:
            print("FALTA ·", f)
        print(f"{'RECHAZADO' if fallas else 'ok'} · {len(a.archivos)} archivo(s) · {len(fallas)} falla(s)")
    return 1 if fallas else 0


if __name__ == "__main__":
    sys.exit(main())
