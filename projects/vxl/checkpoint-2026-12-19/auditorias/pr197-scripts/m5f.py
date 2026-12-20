import sys, re
sys.path.insert(0,r"/tmp/aud197")
sys.path.insert(0,'.'); sys.path.insert(0,'scripts')
import vistas_previas as vp
from shows import ej
cfg = vp.cargar_config()
md = open("brief/diseno_iluminacion.md", encoding="utf-8").read().splitlines()
# primer mapa: líneas de la tabla de "### 1. T1 Umbral"
ini = next(i for i, l in enumerate(md) if l.startswith("### 1. T1 Umbral"))
filas_idx = [i for i in range(ini, ini + 14) if md[i].startswith("|")][2:]
print("filas del primer tema:", len(filas_idx))
for extra in (0, 2, 4, 6):
    nuevo = md[:filas_idx[-1] + 1] + [md[filas_idx[j % len(filas_idx)]] for j in range(extra)] + md[filas_idx[-1] + 1:]
    fuentes = {"diseno_md": "\n".join(nuevo)}
    try: vp.png("documento_de_diseno", ej, cfg, fuentes); r = "ok"
    except ValueError as e: r = "ValueError: " + str(e)[:60]
    except vp.FugaError as e: r = "FUGA"
    print(f"+{extra} filas ({len(filas_idx)+extra} secciones del primer tema): {r}")
# y las 6 filas originales con el look más largo (x1.5, x2)
for mult in (1.5, 2):
    nuevo = []
    for i, l in enumerate(md):
        if i in filas_idx:
            c = l.split("|"); c[3] = c[3] + (" " + c[3]) * int(mult - 1) + (c[3][: int(len(c[3]) * (mult % 1))] if mult % 1 else ""); l = "|".join(c)
        nuevo.append(l)
    try: vp.png("documento_de_diseno", ej, cfg, {"diseno_md": "\n".join(nuevo)}); r = "ok"
    except ValueError as e: r = "ValueError"
    except vp.FugaError: r = "FUGA"
    print(f"look x{mult}: {r}")
