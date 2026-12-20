"""Shows de prueba: S, M, mínimo, ejemplo."""
import sys, json, copy
sys.path.insert(0,'.'); sys.path.insert(0,'scripts')
import rigspec
ej = json.load(open('specs/rig_spec.json',encoding='utf-8'))
def minimo(z=0.4):
    m = copy.deepcopy(ej)
    f = m["fixtures"][0]; f["position"]["z"]=z; f.pop("truss_id",None); f.pop("hoist_id",None); f.pop("rig_point",None)
    m["fixtures"]=[f]
    for k in ("truss","frames","hoists","rig_points","anchors"): m[k]=[]
    for k in ("cabling","logistics","kinetics","prerig"): m.pop(k,None)
    m["venue"].pop("anchors",None)
    return m
def show_s():
    from pruebas_mvp.diseno_prueba import spec_modelo
    ref = rigspec.load_spec()
    s = spec_modelo()
    s["constraints"] = {**ref["constraints"], **s.get("constraints", {})}
    s["hoist_types"] = [h for h in ref["hoist_types"] if h["id"] == s["constraints"]["design_hoist_type"]]
    s.setdefault("project", {}).update({"name": "Show S de prueba", "version": "0.1.0", "status": "concepto"})
    s.setdefault("hoists", []); s.setdefault("rig_points", [])
    return s
