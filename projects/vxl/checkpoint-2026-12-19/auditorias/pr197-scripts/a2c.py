import sys, json, copy
sys.path.insert(0,r"/tmp/aud197")
sys.path.insert(0,'.'); sys.path.insert(0,'scripts'); sys.path.insert(0,'tests')
import vistas_previas as vp
from shows import ej
from test_vistas_previas import _con_la_luz_de_la_lista, LUCES_DE_LA_LISTA
cfg = vp.cargar_config()
def luz(i): return next(x for x in LUCES_DE_LA_LISTA if x["id"]==i)
s8 = _con_la_luz_de_la_lista(ej, luz("adj-12p-hex-ip"))   # modo "8 CH"
s_sin = _con_la_luz_de_la_lista(ej, luz("chauvet-professional-colorado-1-quad-zoom"))  # modo TOUR sin número
orig = vp.CONTENIDO["capacidades"]
def con(mut):
    def f(spec, cfg_):
        c = orig(spec, cfg_); mut(c); return c
    return f
def intento(nombre, spec, mut):
    vp.CONTENIDO["capacidades"] = con(mut)
    try:
        vp.png("capacidades", spec, cfg, {})
        r = "PASA (no bloquea)"
    except vp.FugaError as e:
        r = "bloquea: " + str(e).split(": ",1)[1]
    finally:
        vp.CONTENIDO["capacidades"] = orig
    print(f"{nombre:62} {r}")
def nota(txt): return lambda c: c["notas"].append(txt)
def celda(txt): return lambda c: c["tablas"][0]["filas"][0].__setitem__(1, txt)
def extra(txt): return lambda c: c.update(nombre=f"{c['nombre']} {txt}")
for etiqueta, spec in (("modo '8 CH'", s8), ("modo TOUR (control)", s_sin)):
    print("==", etiqueta)
    for lbl, m in (("nota '8'", nota("8")), ("nota 'Pan 8'", nota("Pan 8")), ("nota '270'", nota("270")), ("celda modo '8'", celda("8")),
                   ("nombre '8'", extra("8")), ("nota '1/8'", nota("1/8")), ("nota 'U1.8'", nota("U1.8")), ("nota 'DMX 8'", nota("DMX 8")), ("nota '8 kg'", nota("8 kg"))):
        intento(lbl, spec, m)
