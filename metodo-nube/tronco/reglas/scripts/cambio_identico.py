# -*- coding: utf-8 -*-
"""Dice si el cambio que aprobó una auditoría sigue igual después de unir `main` a la rama.

  python3 cambio_identico.py --repo DIR --aprobado MAIN..SHA --head SHA

Antes, `git fetch origin`. Los sha van completos. MAIN es el sha de `main` que la rama aprobada ya tenía unido: lo anota
el auditor y no se recalcula después, porque parte de la rama puede haber entrado a `main` por otro PR. Compara el cambio
MAIN..SHA con el de head contra --base (`origin/main`), y exige que, desde el aprobado, sólo se haya unido `main`.
Salida 0 = IGUAL; 1 = DISTINTO; 2 = no se pudo comparar. Con 1 o 2 se audita de nuevo.
GARANTIZA, con 0: el diff es byte a byte el auditado, sobre los mismos archivos de partida (contenido y modo).
NO GARANTIZA que funcione con lo que trajo `main` (p. ej. el cambio usa una función que `main` modificó en otro
archivo): lo cubre la suite, que se repite, y lo que la suite no prueba queda sin cubrir.
Límites: si `main` tocó un archivo del cambio, unido o todavía sin unir, da DISTINTO aunque sea en otra línea, a
propósito; un rebase también. No mira qué tuvo por dentro un merge intermedio que otro deshizo. Y sólo vale si la
auditoría cubrió todo MAIN..SHA, en una o más vueltas.
"""
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys

RX_SHA = re.compile(r"[0-9a-f]{40}|[0-9a-f]{64}")
# Sin las variables GIT_* de quien llama ni los injertos locales, que cambian qué repo o qué historia se lee.
ENTORNO = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")} | {"GIT_GRAFT_FILE": os.devnull}


class NoSePudo(Exception):
    """Ni igual ni distinto."""


def git(repo: str, *args: str) -> bytes:
    r = subprocess.run(["git", "--no-replace-objects", "-C", repo, *args], capture_output=True, env=ENTORNO)
    if r.returncode:
        raise NoSePudo(f"git {' '.join(args)} salió con {r.returncode}. {r.stderr.decode('utf-8', 'replace').strip()}")
    return r.stdout


def commit(repo: str, nombre: str) -> str:
    return git(repo, "rev-parse", "--verify", "--end-of-options", f"{nombre}^{{commit}}").decode().strip()


def cambio(repo: str, desde: str, hasta: str) -> dict[bytes, tuple[bytes, ...]]:
    """ruta -> (modo viejo, modo nuevo, blob viejo, blob nuevo, estado)"""
    campos = git(repo, "diff-tree", "-r", "--raw", "--no-abbrev", "--ignore-submodules=none", "-z", desde, hasta).split(b"\0")
    return {ruta: tuple(meta.lstrip(b":").split()) for meta, ruta in zip(campos[::2], campos[1::2])}


def nombre(ruta: bytes) -> str:
    texto = ruta.decode("utf-8", "surrogateescape")
    return texto if texto.isprintable() else repr(texto)


def motivo(antes: tuple | None, ahora: tuple | None) -> str:
    if ahora is None:
        return "ya no está en el cambio"
    if antes is None:
        return "no estaba en el cambio aprobado"
    lados = ((1, "cambió el resultado"), (0, "main lo tocó"))  # (modo, blob) nuevo en 1 y 3; viejo en 0 y 2
    return " y ".join(texto for i, texto in lados if (antes[i], antes[i + 2]) != (ahora[i], ahora[i + 2])) or "cambió el estado"


def comparar(repo: str, aprobado: str, head: str, base: str) -> tuple[int, list[str]]:
    if git(repo, "rev-parse", "--is-shallow-repository").strip() != b"false":
        raise NoSePudo("el clon es superficial: correr `git fetch --unshallow`")
    main_aprobado, _, aprobado = aprobado.partition("..")
    for sha in (main_aprobado, aprobado, head):
        if not RX_SHA.fullmatch(sha) or commit(repo, sha) != sha:
            raise NoSePudo(f"«{sha}» no es el sha completo de un commit")
    punta = commit(repo, base)
    partidas, cambios = [], []
    for contra, sha in ((main_aprobado, aprobado), (punta, head)):
        comunes = git(repo, "merge-base", "--all", contra, sha).decode().split()
        if len(comunes) != 1:
            raise NoSePudo(f"{sha} tiene {len(comunes)} bases comunes con {contra}")
        partidas.append(comunes[0])
        cambios.append(cambio(repo, comunes[0], sha))
        if not cambios[-1]:
            raise NoSePudo(f"{sha} no tiene cambios contra {contra}: ¿los sha están invertidos o ya se mergeó?")
    if partidas[0] != main_aprobado:
        raise NoSePudo(f"{main_aprobado} no estaba unido en el aprobado: va el que anotó el auditor, sin recalcularlo")
    antes, ahora = cambios
    motivos = [f"{nombre(r)}: {motivo(antes.get(r), ahora.get(r))}" for r in sorted(antes.keys() | ahora.keys())
               if antes.get(r) != ahora.get(r)]
    motivos += [f"{nombre(r)}: main lo tocó después de lo que unió head"
                for r in sorted(ahora.keys() & cambio(repo, partidas[1], punta).keys())]
    if git(repo, "rev-list", "--max-count=1", aprobado, f"^{head}"):
        motivos.append("head no contiene el sha aprobado: hubo un rebase o es otra rama")
    motivos += [f"commit posterior a la auditoría: {c}" for c in
                git(repo, "rev-list", "--no-merges", head, f"^{aprobado}", f"^{punta}").decode().split()]
    if motivos:
        return 1, [f"DISTINTO · {m}" for m in motivos] + [f"Se audita de nuevo · aprobado {aprobado} · head {head}"]
    trajo = sorted(cambio(repo, *partidas))
    lineas = [f"IGUAL · aprobado {aprobado} · head {head} · partida nueva {partidas[1]}",
              f"El cambio tiene {len(antes)} archivo(s). main trajo {len(trajo)} entre las dos partidas."]
    lineas += [f"  {nombre(r)}" for r in trajo[:20]] + ([f"  y {len(trajo) - 20} más"] if len(trajo) > 20 else [])
    lineas.append(f"No garantiza que funcione con lo que trajo main: eso lo cubre la suite, que se repite sobre {head}")
    if partidas[1] != punta:
        lineas.append(f"AVISO: {base} siguió avanzando y head no tiene su punta {punta}")
    return 0, lineas


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for opcion in ("--repo", "--aprobado", "--head"):
        p.add_argument(opcion, required=True)
    p.add_argument("--base", default="refs/remotes/origin/main")
    a = p.parse_args()
    sys.stdout.reconfigure(errors="backslashreplace")
    try:
        codigo, lineas = comparar(a.repo, a.aprobado, a.head, a.base)
    except Exception as e:
        codigo, lineas = 2, [f"NO SE PUDO COMPARAR · {e or type(e).__name__}", "Se audita de nuevo."]
    print("\n".join(lineas))
    return codigo


if __name__ == "__main__":
    salida = 2
    try:
        salida = main()
    finally:  # un error inesperado, al imprimir incluido, nunca sale con 0 ni con 1
        sys.exit(salida)
