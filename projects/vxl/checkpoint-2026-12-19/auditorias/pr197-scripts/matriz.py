"""Matriz de fugas: agrega una línea con la fuga al TEXTO real de la hoja y mira si `fugas` la frena. Uso: matriz.py <raiz>"""
import sys, json, copy, re
raiz = sys.argv[1]
sys.path.insert(0, raiz); sys.path.insert(0, raiz + "/scripts")
import vistas_previas as vp, rigspec
spec = json.load(open(raiz + "/specs/rig_spec.json", encoding="utf-8"))
try: cfg = vp.cargar_config(idioma="es")
except TypeError: cfg = vp.cargar_config()
fuentes = vp.fuentes_de(raiz + "/brief/diseno_iluminacion.md")
f0 = spec["fixtures"][0]; tr = spec["truss"][0]; rp = spec["rig_points"][0]; ht = spec["hoist_types"][0]
tt = spec["truss_types"][0]
print("claves:", {k: f0.get(k) for k in ("id","group","universe","dmx_address","weight_kg","gdtf_fixture")}, tr["id"], tr.get("length_m"), rp["id"], [k for k in rp][:12], [k for k in ht][:12], [k for k in tt][:14], file=sys.stderr)
cap = rp.get("capacity_kg") or rp.get("wll_kg") or ht.get("wll_kg") or ht.get("capacity_kg") or 1000
secc = tt.get("section_m") or tt.get("section") or 0.387
leaks = {
 "kg fixture": f"{f0['weight_kg']} kg", "kg capacidad": f"{cap} kg", "t": "1,25 t", "WLL": f"WLL {cap}", "porcentaje": "80 %", "carga sola": f"{cap}",
 "m largo truss": f"{str(tr['length_m']).replace('.',',')} m", "m altura": "Altura 8,8 m", "m ancho venue": f"{spec['venue']['dimensions']['width']} m",
 "seccion mm2": "2,5 mm²", "seccion truss": f"{secc}".replace(".", ","), "tipo truss": tt["id"],
 "dmx U/A": f"{f0['universe']}/{f0.get('dmx_address') or 101}", "dmx U.A": f"U{f0['universe']}.{f0.get('dmx_address') or 101}", "dmx dir sola": f"{f0.get('dmx_address') or 101}",
 "dmx 'Universo N · A'": f"Universo {f0['universe']} · {f0.get('dmx_address') or 101}",
 "id luz": f0["id"], "id truss": tr["id"], "id punto": rp["id"], "id grupo": f0["group"],
 "modelo (gdtf)": f0["gdtf_fixture"], "email": "ana.perez@example.com", "telefono": "+54 11 5555-1234", "cliente": str(spec["project"].get("client", "ACME Producciones SA")),
}
paginas = {}
for e in vp.CONTENIDO:
    try:
        c = vp.contenido(e, spec, cfg, fuentes); paginas[e] = (c, vp.documento(c, cfg)[0].get_text())
    except vp.SinFuente: pass
res = {}
for e, (c, txt) in paginas.items():
    base = vp.fugas(e, txt, spec, cfg, fuentes)
    assert base == [], (e, base)
    for k, leak in leaks.items():
        for donde, t2 in (("celda", txt + "\n" + leak), ("nota", txt + "\n" + leak + "\n")):
            pass
        h = vp.fugas(e, txt.rstrip("\n") + "\n" + leak + "\n", spec, cfg, fuentes)
        res[(e, k)] = bool(h)
tabla = {}
print("PASAN (NO frenadas):")
for k in leaks:
    pasan = [e for e in paginas if not res[(e, k)]]
    print(f"  {k:24} {','.join(pasan) if pasan else '-'}")
json.dump({f"{e}|{k}": v for (e, k), v in res.items()}, open(raiz + "/../matriz_" + raiz.rstrip("/").split("/")[-1] + ".json", "w"))
