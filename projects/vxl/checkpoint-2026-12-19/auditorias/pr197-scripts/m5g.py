import sys, re
sys.path.insert(0,r"/tmp/aud197")
sys.path.insert(0,'.'); sys.path.insert(0,'scripts')
import vistas_previas as vp
from shows import ej
cfg = vp.cargar_config()
md = open("brief/diseno_iluminacion.md", encoding="utf-8").read().splitlines()
ini = next(i for i, l in enumerate(md) if l.startswith("### 1. T1 Umbral"))
filas_idx = [i for i in range(ini, ini + 14) if md[i].startswith("|")][2:]
pal = next(i for i, l in enumerate(md) if l.startswith("## 3. Paleta"))
pal_filas = [i for i in range(pal, pal + 20) if md[i].startswith("|")][2:][:9]
for n_map in (1, 2, 3, 4, 5, 6):
    for n_pal in (1, 2, 4, 9):
        quitar = set(filas_idx[n_map:]) | set(pal_filas[n_pal:])
        nuevo = [l for i, l in enumerate(md) if i not in quitar]
        try: vp.png("documento_de_diseno", ej, cfg, {"diseno_md": "\n".join(nuevo)}); r = "ok"
        except ValueError as e: r = "VALUEERROR (kill all previews)"
        except vp.FugaError: r = "FUGA"
        print(f"mapa {n_map} filas, paleta {n_pal} temas: {r}")
