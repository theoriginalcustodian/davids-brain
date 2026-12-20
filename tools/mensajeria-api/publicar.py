#!/usr/bin/env python3
"""Publica en davids-brain (main) SOLO la ficha de trazabilidad de una conversacion cerrada.
Nunca publica registros/ ni transcripciones. Hace git pull --rebase antes de cada commit.

Uso: python3 publicar.py <ruta-ficha.md> [...]
"""
import fcntl, os, re, shutil, subprocess, sys

BASE = os.path.dirname(os.path.abspath(__file__))
REPO = os.environ.get("MENSAJERIA_REPO", os.path.join(BASE, "repo-davids-brain"))
RAMA = "main"
LOCK = os.path.join(BASE, ".publicar.lock")
PROYECTOS = {"vxl", "copiloto-emprendedor", "documed", "alquimistas-del-exito"}
SECRETO = re.compile(r"(gho_|ghp_|github_pat_|sk-[A-Za-z0-9]{10,}|AIza[0-9A-Za-z_\-]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY|xox[baprs]-)")

def git(*args, check=True):
    p = subprocess.run(["git", "-C", REPO] + list(args), capture_output=True, text=True, timeout=120)
    if check and p.returncode != 0:
        raise RuntimeError("git " + " ".join(args) + ": " + (p.stderr or p.stdout).strip()[-500:])
    return p

def destino_rel(nombre, texto):
    m = re.match(r"(\d{4}-\d{2})-\d{2}-\d{4}-(claude|gemini)-[0-9a-f]{8}\.md$", nombre)
    if not m:
        raise ValueError("nombre de ficha inesperado: " + nombre)
    mes = m.group(1)
    pm = re.search(r"^project:\s*(\S+)\s*$", texto, re.M)
    proyecto = pm.group(1) if pm else "general"
    if proyecto in PROYECTOS:
        return f"projects/{proyecto}/conversaciones/{mes}/{nombre}"
    return f"conversaciones/{mes}/{nombre}"

def publicar(ruta_ficha):
    nombre = os.path.basename(ruta_ficha)
    texto = open(ruta_ficha, encoding="utf-8").read()
    if "type: traza-conversacion" not in texto:
        raise ValueError("el archivo no es una ficha de trazabilidad")
    if SECRETO.search(texto):
        raise ValueError("la ficha parece contener un secreto; no se publica")
    rel = destino_rel(nombre, texto)
    sesion = re.search(r"^sesion:\s*(\S+)", texto, re.M).group(1)
    with open(LOCK, "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        git("checkout", "-q", RAMA)
        if git("status", "--porcelain").stdout.strip():
            raise RuntimeError("el clon local tiene cambios sin commit; no se publica")
        ultimo = None
        for intento in range(3):
            git("pull", "-q", "--rebase", "origin", RAMA)
            dst = os.path.join(REPO, rel)
            if os.path.exists(dst):
                viejo = open(dst, encoding="utf-8").read()
                if ("sesion: " + sesion) not in viejo:
                    raise RuntimeError("ya existe otro archivo en " + rel + "; no se pisa")
                if viejo == texto:
                    sha = git("log", "-1", "--format=%h", "--", rel).stdout.strip()
                    return {"estado": "sin cambios", "ruta": rel, "commit": sha}
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copyfile(ruta_ficha, dst)
            git("add", "--", rel)
            if not git("diff", "--cached", "--name-only").stdout.strip():
                return {"estado": "sin cambios", "ruta": rel}
            git("commit", "-q", "-m", f"traza(conversaciones): ficha {nombre} (mensajería API)")
            p = git("push", "-q", "origin", "HEAD:" + RAMA, check=False)
            if p.returncode == 0:
                sha = git("rev-parse", "--short", "HEAD").stdout.strip()
                remoto = git("ls-remote", "origin", "refs/heads/" + RAMA).stdout.split()[0][:len(sha)]
                return {"estado": "publicada", "ruta": rel, "commit": sha, "remoto": remoto,
                        "url": "https://github.com/theoriginalcustodian/davids-brain/blob/main/" + rel}
            ultimo = (p.stderr or p.stdout).strip()[-500:]
            git("pull", "-q", "--rebase", "origin", RAMA, check=False)
        raise RuntimeError("push rechazado tras 3 intentos: " + str(ultimo))

if __name__ == "__main__":
    import json
    for r in sys.argv[1:]:
        print(json.dumps(publicar(r), ensure_ascii=False))
