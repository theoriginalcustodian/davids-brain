"""Control de la auditoría: las vistas del show S del #190 y de uno con truss a 6 m, con cada apuntado, antes (código del #190) y
después (T3e). Uso: python control_foco.py <raiz del worktree> <carpeta de salida>"""
import copy, json, sys
raiz, out = sys.argv[1], sys.argv[2]
sys.path.insert(0, raiz); sys.path.insert(0, raiz + "/scripts")
from pathlib import Path
import vista_ia, rigspec
from agentes import apuntados
S = json.load(open("spec_S.json", encoding="utf-8"))
S6 = copy.deepcopy(S)
for t in S6["truss"]:
    for k in ("start", "end"):
        t[k]["z"] = 6.0
for f in S6["fixtures"]:
    f["position"]["z"] = 5.8065
cfg = rigspec.load_json(vista_ia.CONFIG)
Path(out).mkdir(parents=True, exist_ok=True)
res = {}
for nombre, base in (("S", S), ("truss6m", S6)):
    colores = {"ESC_BEAM": "#FFB15A", "ESC_WASH": "#4FD8E8", "PUB_BEAM": "#FFFFFF"}
    for modo in apuntados.APUNTADOS:
        spec = apuntados.construir(base, {"colores": colores, "prendidas": list(colores), "apuntado": modo})
        svg, info = vista_ia.render(spec, cfg, haces=False, publico=True, persona=True, paleta=None)
        Path(out, f"{nombre}_{modo}.png").write_bytes(vista_ia.png(svg))
        res[f"{nombre}/{modo}"] = info.get("foco")
json.dump(res, open(Path(out, "foco.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k, v in res.items():
    print(k, v)
