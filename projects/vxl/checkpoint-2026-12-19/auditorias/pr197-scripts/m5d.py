import sys, time
raiz = sys.argv[1]
sys.path.insert(0, raiz); sys.path.insert(0, raiz + "/scripts"); sys.path.insert(0, r"/tmp/aud197")
import json, tempfile
from pathlib import Path
src = open(r"/tmp/aud197/m5b.py", encoding="utf-8").read().split("fallas = []")[0]
src = src.replace("sys.path.insert(0,'.'); sys.path.insert(0,'scripts')", "").replace("from shows import *", "ej = json.load(open(raiz + '/specs/rig_spec.json', encoding='utf-8'))")
src = src.replace("cfg = vp.cargar_config()", "cfg = vp.cargar_config()")
exec(src)
from agentes import recortar
from contratos import ErrorAgente
from pruebas_mvp.simulados import entrada_recortar
OUT = Path(r"/tmp/aud197/m1_runs")
for nf, lg, nt in ((3, 120, 1), (3, 120, 3), (2, 180, 1), (4, 120, 1), (6, 120, 1)):
    d = Path(tempfile.mkdtemp(dir=OUT))
    md = doc(nf, lg, nt)["diseno_md"].encode("utf-8")
    try:
        s = recortar(entrada_recortar(d, Path(raiz) / "specs/rig_spec.json", internos={"diseno/diseno_iluminacion.md": md}), d)
        print(raiz[-4:], (nf, lg, nt), "OK", len(s["vistas_previas"]), "vistas", [o["entregable"] for o in s.get("omitidos", [])])
    except ErrorAgente as e: print(raiz[-4:], (nf, lg, nt), "ErrorAgente", e.codigo, e.mensaje[:100])
