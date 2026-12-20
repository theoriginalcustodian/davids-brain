import sys, json, copy
sys.path.insert(0,r"/tmp/aud197")
sys.path.insert(0,'.'); sys.path.insert(0,'scripts'); sys.path.insert(0,'tests')
import vistas_previas as vp
from shows import ej
cfg = vp.cargar_config()
print({f["gdtf_fixture"] for f in ej["fixtures"]}, {f.get("gdtf_manufacturer") for f in ej["fixtures"]})
def estado(spec, fuentes=None):
    out = {}
    for e in vp.CONTENIDO:
        try: vp.png(e, spec, cfg, fuentes); out[e]="ok"
        except vp.FugaError as x: out[e]="FUGA: "+str(x).split(": ",1)[1][:40]
        except vp.SinFuente as x: out[e]="omitido"
        except Exception as x: out[e]="EXC "+type(x).__name__+" "+str(x)[:60]
    return out
for modelo in ("PAR 64", "Source Four 750", "Wash 7 FX", "Spot 575", "Quad 8", "Beam 230", "Bar 12", "PAR 56 16"):
    s = copy.deepcopy(ej)
    for f in s["fixtures"]: 
        if f["type"]=="moving_head_wash": f["gdtf_fixture"]=modelo
    r = estado(s)
    print(modelo, {k:v for k,v in r.items() if v not in ("ok","omitido")})
