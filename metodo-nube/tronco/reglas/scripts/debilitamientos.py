# -*- coding: utf-8 -*-
"""Busca en un cambio lo que hace pasar las pruebas debilitándolas. Se corre antes de mergear.

  python3 debilitamientos.py --repo DIR --base SHA --head SHA

Mira el cambio desde la base común, menos la documentación:
  - excepciones tragadas, aunque ocupen varias líneas (Python por árbol de sintaxis; JS y TS por texto; el resto, sólo
    si entran en una línea);
  - pruebas salteadas o marcadas como pendientes, y avisos de tipos o del linter silenciados;
  - pruebas borradas: el archivo entero, o una prueba con nombre que ya no está en ningún archivo de pruebas del cambio.

Salida 0 = nada; 1 = hay candidatos; 2 = algo no se pudo revisar (los candidatos encontrados se muestran igual).
Un candidato se mira: puede ser un falso positivo.
Límite declarado: no detecta una comparación aflojada, una prueba vaciada ni un error que se traga con `return` o
`continue`, ni una prueba de JS borrada después de un `/*` que abre línea dentro de un texto. Eso lo mira quien audita.
"""
from __future__ import annotations

import argparse
import ast
import re
import subprocess
import sys
from collections import Counter

DOC = (".md", ".rst")
JS = (".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".mts", ".cts", ".vue", ".svelte")
RX_PRUEBA = re.compile(r"test|(^|/)e2e/|\.spec\.", re.I)
RX_LINEA = re.compile(r"skip|xfail|expectedFailure|\.only\(|\.todo\(|\.fixme\(|\.fails\(|\.failing\("
                      r"|\bx(?:it|test|describe)\(|(?<![\w.])f(?:it|describe)\("
                      r"|type: ignore|noqa|nosec|pyright: ?ignore|pylint: ?disable|mypy: ?ignore|suppress\("
                      r"|ts-ignore|ts-nocheck|ts-expect-error|eslint-disable|biome-ignore"
                      r"|as unknown as|: any\b|\bas any\b|<any\b|Any\b")
RX_TRAGADA_EN_LINEA = re.compile(r"except[^:]*:\s*pass\b|catch\s*(?:\([^)]*\)\s*)?\{\s*\}")
_VACIO = r"\{(?:\s|;|//[^\n]*\n|/\*(?:[^*]|\*(?!/))*\*/)*\}"
RX_CATCH = re.compile(r"\bcatch\s*(?:\([^)]*\)\s*)?" + _VACIO
                      + r"|\.catch\(\s*(?:noop|(?:async\s*)?(?:\([^)]*\)(?:\s*:[^={]+)?|\w+)\s*=>\s*(?:"
                      + _VACIO + r"|null|undefined))\s*\)")
RX_DEF = re.compile(r"^[ \t]*(?:async[ \t]+)?def[ \t]+(test_\w+)", re.M)
RX_IT = re.compile(r"\b(?:it|test)(?:\.\w+)*(?:\((?:[^()]|\([^()]*\))*\)|`[^`]*`)?\(\s*(['\"`])(.+?)\1")
RX_COMENTADA = re.compile(r"^[ \t]*(?:/\*.*?\*/|//[^\n]*|\*[^\n]*)", re.M | re.S)


class NoSePudo(Exception):
    pass


def git(repo: str, *args: str) -> str:
    r = subprocess.run(["git", "-C", repo, "-c", "core.quotePath=false", *args], capture_output=True)
    if r.returncode:
        raise NoSePudo(f"git {' '.join(args)}: {r.stderr.decode('utf-8', 'replace').strip()}")
    return r.stdout.decode("utf-8", "surrogateescape")


def excepciones_tragadas(ruta: str, fuente: str) -> list[tuple[int, int]]:
    """[(primera línea, última línea)] de cada captura que no hace nada."""
    if not ruta.lower().endswith(".py"):
        return [(fuente.count("\n", 0, m.start()) + 1, fuente.count("\n", 0, m.end()) + 1)
                for m in RX_CATCH.finditer(fuente)]
    try:
        arbol = ast.parse(fuente.encode("utf-8", "surrogateescape"))
    except (SyntaxError, ValueError) as e:
        raise NoSePudo(f"no se puede analizar: {e}") from e
    return [(n.lineno, n.end_lineno or n.lineno) for n in ast.walk(arbol) if isinstance(n, ast.ExceptHandler)
            and all(isinstance(c, ast.Pass) or (isinstance(c, ast.Expr) and isinstance(c.value, ast.Constant))
                    for c in n.body)]


def pruebas(ruta: str, fuente: str) -> Counter:
    if ruta.lower().endswith(".py"):
        return Counter(RX_DEF.findall(fuente))
    return Counter(m.group(2) for m in RX_IT.finditer(RX_COMENTADA.sub("", fuente)))


def lineas(repo: str, desde: str, head: str, ruta: str) -> tuple[dict[int, str], list[int]]:
    """Las líneas agregadas, por número, y la línea anterior a cada tramo que sólo borra."""
    agregadas, borrados, n = {}, [], 0
    for linea in git(repo, "diff", "--no-renames", "--no-relative", "--text", "--no-color", "--no-ext-diff", "--no-textconv",
                     "--unified=0", "--inter-hunk-context=0", desde, head, "--", f":(top,literal){ruta}").split("\n"):
        m = re.match(r"@@ -\S+ \+(\d+)(,0)?", linea)
        if m:
            n = int(m.group(1))
            if m.group(2):
                borrados.append(n)
        elif n and linea.startswith("+"):
            agregadas[n] = linea[1:]
            n += 1
    return agregadas, borrados


def revisar(repo: str, base: str, head: str) -> tuple[list[str], list[str]]:
    """(candidatos, lo que no se pudo revisar)"""
    desde = git(repo, "merge-base", base, head).strip()
    crudo = [p for p in git(repo, "diff", "--name-status", "--no-renames", "--no-relative", "-z", desde, head).split("\0")
             if p]
    if not crudo:
        raise NoSePudo(f"{base}...{head} no tiene cambios: ¿los sha están invertidos?")
    hallazgos, sin_revisar, quitadas, puestas = [], [], {}, Counter()
    for estado, ruta in zip(crudo[::2], crudo[1::2]):
        baja = ruta.lower()
        if baja.endswith(DOC):
            continue
        es_prueba = bool(RX_PRUEBA.search(ruta))
        if estado == "D":
            if es_prueba:
                hallazgos.append(f"{ruta}: archivo de pruebas borrado o movido")
            continue
        try:
            agregadas, borrados = lineas(repo, desde, head, ruta)
            propios = {i: t.strip()[:120] for i, t in agregadas.items()
                       if RX_LINEA.search(t) or RX_TRAGADA_EN_LINEA.search(t)}
            hallazgos += [f"{ruta}:{i}: {t}" for i, t in propios.items()]
            if not baja.endswith(JS + (".py",)):
                continue
            fuente = git(repo, "show", f"{head}:{ruta}").removeprefix("\ufeff")
            if es_prueba:
                antes = pruebas(ruta, git(repo, "show", f"{desde}:{ruta}")) if estado == "M" else Counter()
                ahora = pruebas(ruta, fuente)
                quitadas[ruta] = antes - ahora
                puestas += ahora - antes
            hallazgos += [f"{ruta}:{a}: excepción tragada" for a, b in excepciones_tragadas(ruta, fuente)
                          if a not in propios and any(a <= i <= b for i in (*agregadas, *borrados))]
        except (NoSePudo, RecursionError, MemoryError) as e:
            sin_revisar.append(f"{ruta}: {e or type(e).__name__}")
    for ruta, nombres in quitadas.items():
        for nombre in nombres.elements():
            if puestas[nombre]:
                puestas[nombre] -= 1
            else:
                hallazgos.append(f"{ruta}: prueba borrada «{nombre}»")
    return hallazgos, sin_revisar


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--repo", default=".")
    p.add_argument("--base", required=True)
    p.add_argument("--head", required=True)
    a = p.parse_args()
    sys.stdout.reconfigure(errors="backslashreplace")
    try:
        hallazgos, sin_revisar = revisar(a.repo, a.base, a.head)
    except NoSePudo as e:
        hallazgos, sin_revisar = [], [str(e)]
    for h in hallazgos:
        print("MIRAR ·", h)
    for s in sin_revisar:
        print("NO SE PUDO REVISAR ·", s)
    print(f"{len(hallazgos)} candidato(s) · {len(sin_revisar)} sin revisar · {a.head}")
    return 2 if sin_revisar else 1 if hallazgos else 0


if __name__ == "__main__":
    sys.exit(main())
