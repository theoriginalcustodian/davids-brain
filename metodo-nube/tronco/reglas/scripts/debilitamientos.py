# -*- coding: utf-8 -*-
"""Busca en un cambio lo que hace pasar las pruebas debilitándolas. Se corre antes de mergear.

  python3 debilitamientos.py --repo DIR --base SHA --head SHA

Mira lo agregado desde la base común, menos la documentación:
  - excepciones tragadas, aunque ocupen varias líneas (Python por árbol de sintaxis; JS y TS por texto);
  - pruebas salteadas o marcadas como pendientes, y avisos de tipos o del linter silenciados;
  - pruebas borradas: el archivo entero, o una prueba con nombre que ya no está en ningún archivo del cambio.

Salida 0 = nada; 1 = hay candidatos; 2 = no se pudo revisar. Un candidato se mira: puede ser un falso positivo.
Límite declarado: no detecta una comparación aflojada ni una prueba vaciada. Eso lo mira quien audita.
"""
from __future__ import annotations

import argparse
import ast
import re
import subprocess
import sys

DOC = (".md", ".rst")
JS = (".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".mts", ".cts", ".vue", ".svelte")
RX_PRUEBA = re.compile(r"(^|/)(tests?|__tests__|e2e)/|(^|/)test_[^/]*$|_test\.[^/]+$|\.(test|spec)\.[^/]+$")
RX_LINEA = re.compile(r"skip|xfail|\.only\(|\.todo\(|\bx(?:it|test|describe)\(|type: ignore|noqa|ts-ignore|ts-nocheck"
                      r"|ts-expect-error|eslint-disable|as unknown as|: any\b|\bas any\b|\bAny\b|suppress\(")
_VACIO = r"\{(?:\s|//[^\n]*|/\*.*?\*/)*\}"
RX_CATCH = re.compile(r"\bcatch\s*(?:\([^)]*\)\s*)?" + _VACIO
                      + r"|\.catch\(\s*(?:\([^)]*\)|\w+)\s*=>\s*" + _VACIO + r"\s*\)", re.S)
RX_NOMBRE = re.compile(r"^\s*(?:async\s+)?def\s+(test_\w+)|\b(?:it|test)(?:\.\w+)*\(\s*(['\"`])(.+?)\2")


class NoSePudo(Exception):
    pass


def git(repo: str, *args: str) -> str:
    r = subprocess.run(["git", "-C", repo, "-c", "core.quotePath=false", *args], capture_output=True)
    if r.returncode:
        raise NoSePudo(f"git {' '.join(args)}: {r.stderr.decode('utf-8', 'replace').strip()}")
    return r.stdout.decode("utf-8", "replace")


def excepciones_tragadas(ruta: str, fuente: str) -> list[tuple[int, int]]:
    """[(primera línea, última línea)] de cada captura que no hace nada."""
    if ruta.endswith(JS):
        return [(fuente.count("\n", 0, m.start()) + 1, fuente.count("\n", 0, m.end()) + 1)
                for m in RX_CATCH.finditer(fuente)]
    if not ruta.endswith(".py"):
        return []
    try:
        arbol = ast.parse(fuente)
    except (SyntaxError, ValueError) as e:
        raise NoSePudo(f"{ruta} no se puede analizar: {e}") from e
    return [(n.lineno, n.end_lineno or n.lineno) for n in ast.walk(arbol) if isinstance(n, ast.ExceptHandler)
            and all(isinstance(c, ast.Pass) or (isinstance(c, ast.Expr) and isinstance(c.value, ast.Constant))
                    for c in n.body)]


def nombres(linea: str) -> list[str]:
    return [m.group(1) or m.group(3) for m in RX_NOMBRE.finditer(linea)]


def revisar(repo: str, base: str, head: str) -> list[str]:
    desde = git(repo, "merge-base", base, head).strip()
    crudo = [p for p in git(repo, "diff", "--name-status", "--no-renames", "-z", desde, head).split("\0") if p]
    hallazgos, borradas, puestas = [], [], set()
    for estado, ruta in zip(crudo[::2], crudo[1::2]):
        if ruta.endswith(DOC):
            continue
        agregadas, n = {}, 0
        for linea in git(repo, "diff", "--no-renames", "--unified=0", desde, head, "--", f":(literal){ruta}").split("\n"):
            m = re.match(r"@@ -\S+ \+(\d+)", linea)
            if m:
                n = int(m.group(1))
            elif n and linea.startswith("+"):
                agregadas[n] = linea[1:]
                puestas.update(nombres(linea[1:]))
                n += 1
            elif linea.startswith("-") and RX_PRUEBA.search(ruta):
                borradas += [(ruta, x) for x in nombres(linea[1:])]
        if estado == "D":
            if RX_PRUEBA.search(ruta):
                hallazgos.append(f"{ruta}: archivo de pruebas borrado o movido")
            continue
        hallazgos += [f"{ruta}:{i}: {t.strip()[:120]}" for i, t in agregadas.items() if RX_LINEA.search(t)]
        if ruta.endswith(JS + (".py",)):
            hallazgos += [f"{ruta}:{a}: excepción tragada"
                          for a, b in excepciones_tragadas(ruta, git(repo, "show", f"{head}:{ruta}"))
                          if any(i in agregadas for i in range(a, b + 1))]
    return hallazgos + [f"{ruta}: prueba borrada «{x}»" for ruta, x in borradas if x not in puestas]


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--repo", default=".")
    p.add_argument("--base", required=True)
    p.add_argument("--head", required=True)
    a = p.parse_args()
    try:
        hallazgos = revisar(a.repo, a.base, a.head)
    except NoSePudo as e:
        print(f"NO SE PUDO REVISAR · {e}")
        return 2
    for h in hallazgos:
        print("MIRAR ·", h)
    print(f"{len(hallazgos)} candidato(s) · {a.head}")
    return 1 if hallazgos else 0


if __name__ == "__main__":
    sys.exit(main())
