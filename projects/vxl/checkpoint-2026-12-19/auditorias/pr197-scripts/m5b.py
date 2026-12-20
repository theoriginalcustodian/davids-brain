import sys, json, copy, itertools, time
sys.path.insert(0,r"/tmp/aud197")
sys.path.insert(0,'.'); sys.path.insert(0,'scripts')
import vistas_previas as vp
from shows import *
cfg = vp.cargar_config()
palabras = "oscuridad de sala columna fría luz de cara contraluz suave rampa dimmer acento blanco presentador".split()
def texto(n):
    out=[]; i=0
    while sum(len(w)+1 for w in out) < n: out.append(palabras[i % len(palabras)]); i+=1
    return " ".join(out)
def doc(nfilas, largo, ntemas):
    t = ["## 3. Paleta por tema\n", "| # | Tema | BPM | Colores |", "|---|---|---|---|"]
    t += [f"| {i} | T{i} Tema {i} | 80 | {texto(largo//3)} |" for i in range(1, ntemas+1)]
    t += ["", "## 4. Mapa de cada tema\n", "### 1. T1 Umbral\n", "| Sección | Compás / tiempo | Look | Por qué | Familias |", "|---|---|---|---|---|"]
    t += [f"| Sec{i} | 1-4 | {texto(largo)} | x | WASH A, SPOT B |" for i in range(1, nfilas+1)]
    return {"diseno_md": "\n".join(t)+"\n"}
fallas = []
t0 = time.time()
for nf, lg, nt in itertools.product((1,2,3,4,6,8,10,12,14), (15,40,80,120,180,260,400), (1,3,5,8)):
    try:
        c = vp.contenido("documento_de_diseno", ej, cfg, doc(nf, lg, nt)); vp.documento(c, cfg)
    except ValueError as e: fallas.append((nf, lg, nt, "ValueError", str(e)[:70]))
    except vp.SinFuente as e: fallas.append((nf, lg, nt, "SinFuente", str(e)[:60]))
    except Exception as e: fallas.append((nf, lg, nt, type(e).__name__, str(e)[:70]))
print(f"{9*7*4} combinaciones en {time.time()-t0:.0f}s; fallas: {len(fallas)}")
for f in fallas[:25]: print(f)
