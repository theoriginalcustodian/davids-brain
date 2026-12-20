import sys, json
sys.path.insert(0,r"/tmp/aud197")
sys.path.insert(0,'.'); sys.path.insert(0,'scripts')
import vistas_previas as vp, vista_ia, rigspec
from shows import *
cfg = vp.cargar_config()
for nombre, s in (("ejemplo", ej), ("S", show_s()), ("minimo", minimo())):
    svg, _ = vista_ia.render(s, rigspec.load_json(vista_ia.CONFIG))
    print(nombre, "MVR textos:", vp._textos_del_svg(svg))
    print(nombre, "tags distintos en svg:", sorted(set(__import__('re').findall(r"<([a-zA-Z]+)", svg))))
    svg2, tx = vista_ia.planta_cliente(s, "es")
    print(nombre, "planta textos:", tx)
    print(nombre, "planta tags:", sorted(set(__import__('re').findall(r"<([a-zA-Z]+)", svg2))), "textos del svg == textos:", vp._textos_del_svg(svg2)==[" ".join(t.split()) for t in tx])
