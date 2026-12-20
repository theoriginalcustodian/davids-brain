import sys, json, copy, tempfile, traceback, time
from pathlib import Path
sys.path.insert(0,'.'); sys.path.insert(0,'scripts')
from agentes import recortar
from contratos import ErrorAgente
from pruebas_mvp.simulados import entrada_recortar
import rigspec
OUT = Path(r"/tmp/aud197/m1_runs"); OUT.mkdir(exist_ok=True)
ej = json.load(open('specs/rig_spec.json',encoding='utf-8'))
def correr(nombre, spec_bytes):
    d = Path(tempfile.mkdtemp(dir=OUT))
    p = d/"spec.json"; p.write_bytes(spec_bytes)
    t=time.time()
    try:
        s = recortar(entrada_recortar(d, p), d)
        r = "OK %d vistas, omitidos=%s" % (len(s["vistas_previas"]), [(o["entregable"],o["motivo"]) for o in s["omitidos"]])
    except ErrorAgente as e:
        r = "ErrorAgente %s: %s" % (e.codigo, e.mensaje[:110])
    except BaseException as e:
        r = "!!! CRUDA %s: %s" % (type(e).__name__, str(e)[:100])
    print(f"{nombre:34} {time.time()-t:5.1f}s {r}", flush=True)
J = lambda o: json.dumps(o).encode()
correr("vacío (0 bytes)", b"")
correr("null", b"null")
correr("lista", b"[]")
correr("{}", b"{}")
correr("no utf8", b"\xff\xfe\x00")
correr("json roto", b"{")
m = copy.deepcopy(ej); m["fixtures"]=[]
correr("fixtures=[]", J(m))
m = copy.deepcopy(ej); m.pop("fixtures")
correr("sin fixtures", J(m))
m = copy.deepcopy(ej); m.pop("venue")
correr("sin venue", J(m))
m = copy.deepcopy(ej); m["venue"].pop("stage",None); m["venue"].pop("audience_area",None)
correr("venue sin stage/audience", J(m))
m = copy.deepcopy(ej); m["hoists"]=[]; m["rig_points"]=[]
correr("sin hoists ni rig_points", J(m))
m = copy.deepcopy(ej); m["truss"]=[]; m["frames"]=[]
correr("sin truss ni frames", J(m))
m = copy.deepcopy(ej); m["truss"]=[]; m["frames"]=[]; m["hoists"]=[]; m["rig_points"]=[]
correr("sin estructuras ni puntos", J(m))
# mínimo: 1 luz sin estructuras
m = copy.deepcopy(ej)
m["fixtures"]=m["fixtures"][:1]; m["truss"]=[]; m["frames"]=[]; m["hoists"]=[]; m["rig_points"]=[]
for k in ("cabling","logistics"): m.pop(k,None)
m["fixtures"][0].pop("truss_id",None)
correr("minimo 1 luz sin estructuras", J(m))
m = copy.deepcopy(ej); m["fixtures"][0].pop("position")
correr("luz sin position", J(m))
m = copy.deepcopy(ej); m["fixtures"][0]["position"]={"x":"a"}
correr("position x='a'", J(m))
m = copy.deepcopy(ej); m["venue"]["dimensions"]={"width":0,"depth":0,"height":10}
correr("venue dims 0", J(m))
m = copy.deepcopy(ej); m["venue"]["dimensions"]={"width":-5,"depth":-5,"height":10}
correr("venue dims negativas", J(m))
