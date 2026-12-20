import sys, json, re, copy
sys.path.insert(0,r"/tmp/aud197")
sys.path.insert(0,'.'); sys.path.insert(0,'scripts')
import vistas_previas as vp, vista_ia, rigspec
from shows import ej
cfg = vp.cargar_config()
f0 = ej["fixtures"][0]; tr = ej["truss"][0]; rp = ej["rig_points"][0]
leaks = {
 "kg (22 kg)": "22 kg", "carga 1250 kg": "Carga 1250 kg", "metros 14 m": "Largo 14 m", "metros 12,5 m": "12,5 m", "seccion 0,387": "Sección 0,387", "seccion 2,5 mm²": "2,5 mm²",
 "dir oculta 1/101": "1/101", "dir 'Universo 2 · 45'": "Universo 2 · 45", "dir sola 101": "101", "dir sola 45": "45",
 "id luz": f0["id"], "id truss": tr["id"], "id punto": rp["id"], "id grupo": f0["group"], "modelo": f0["gdtf_fixture"], "tipo luz crudo": "moving_head_beam",
 "email": "ana.perez@example.com", "telefono": "+54 11 5555-1234", "cliente": "ACME Producciones SA", "escala": "40 px/m", "numero suelto 77": "77", "porcentaje": "85 %",
}
formas = {"text": lambda t: f'<text x="10" y="50">{t}</text>',
          "tspan": lambda t: f'<text x="10" y="50"><tspan>{t}</tspan></text>',
          "tspan partido": lambda t: '<text x="10" y="50">' + "".join(f'<tspan>{ch}</tspan>' for ch in t) + '</text>',
          "entidades": lambda t: '<text x="10" y="50">' + "".join(f"&#{ord(ch)};" for ch in t) + '</text>'}
def svg_con(base_svg, forma, leak):
    return base_svg.replace("</svg>", formas[forma](leak) + "</svg>")
real_planta, real_render = vista_ia.planta_cliente, vista_ia.render
resultado = {}
for entregable in ("planos_de_montaje", "mvr"):
    for forma in formas:
        pasan = []
        for k, leak in leaks.items():
            if entregable == "planos_de_montaje":
                vista_ia.planta_cliente = lambda s, i="es", leak=leak, forma=forma: (svg_con(real_planta(s, i)[0], forma, leak), [])
            else:
                def r(s, c, leak=leak, forma=forma):
                    svg, info = real_render(s, c); return svg_con(svg, forma, leak), info
                vista_ia.render = r
            try: vp.png(entregable, ej, cfg, {}); pasan.append(k)
            except vp.FugaError: pass
            finally: vista_ia.planta_cliente, vista_ia.render = real_planta, real_render
        print(f"{entregable:18} {forma:14} NO frenadas: {pasan}")
