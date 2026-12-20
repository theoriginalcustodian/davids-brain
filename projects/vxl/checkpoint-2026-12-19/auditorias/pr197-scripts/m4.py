import sys, json, copy
sys.path.insert(0,r"/tmp/aud197")
sys.path.insert(0,'.'); sys.path.insert(0,'scripts')
import vistas_previas as vp, rigspec
from shows import *
cfg = vp.cargar_config(); cfg_en = vp.cargar_config(idioma="en")
DIEZ = set(vp.CONTENIDO)
fuentes = vp.fuentes_de("brief/diseno_iluminacion.md")
def variante(nombre, mut):
    s = copy.deepcopy(ej); mut(s); return nombre, s
def sin(*ks): 
    def f(s):
        for k in ks: s.pop(k, None)
    return f
def m_show(s):    # "M": 1 truss con motores y una parte de las luces
    keep = s["truss"][0]["id"]
    s["truss"] = [t for t in s["truss"] if t["id"] == keep]; s["frames"] = []
    s["fixtures"] = [f for f in s["fixtures"] if f.get("truss_id") == keep]
    s["rig_points"] = [p for p in s["rig_points"] if p["id"] in s["truss"][0].get("rig_points", [])]
    ids = {p.get("hoist_id") for p in s["rig_points"]}; s["hoists"] = [h for h in s["hoists"] if h["id"] in ids]
    s.pop("motion_controllers", None)
shows = [("ejemplo", ej), ("S", show_s()), ("minimo", minimo()), variante("M (1 truss del ejemplo)", m_show),
         variante("ejemplo sin cabling", sin("cabling")), variante("ejemplo sin logistics", sin("logistics")), variante("ejemplo sin cabling ni logistics", sin("cabling","logistics"))]
for nombre, s in shows:
    err = rigspec.schema_errors(s)
    for idioma, c_ in (("es", cfg), ("en", cfg_en)):
        for f_nombre, f in (("sin doc", {}), ("con doc", fuentes)):
            try:
                im, om = vp.generar_con_omitidos(s, c_, f)
                hechos, omit = set(im), {o["entregable"] for o in om}
                ok = not (hechos & omit) and (hechos | omit) == DIEZ and len(om) == len(omit)
                print(f"{nombre:26} {idioma} {f_nombre:7} partición={'OK' if ok else 'ROTA'} schema={'ok' if not err else err[:1]} omitidos={[(o['entregable'], o['motivo']) for o in om]}")
            except BaseException as e:
                print(f"{nombre:26} {idioma} {f_nombre:7} EXC {type(e).__name__}: {str(e)[:110]}")
