import sys
sys.path.insert(0,r"/tmp/aud197")
sys.path.insert(0,'.'); sys.path.insert(0,'scripts')
import vistas_previas as vp, vista_ia
from shows import ej
cfg = vp.cargar_config()
real = vista_ia.planta_cliente
for leak in ("1 kg", "2 m", "1 A", "3 mm²", "1/2", "U1.2", "50 %", "2 t", "1 W", "1 Hz"):
    vista_ia.planta_cliente = lambda s, i="es", leak=leak: (real(s, i)[0].replace("</svg>", f'<text x="5" y="30">{leak}</text></svg>'), [])
    try: vp.png("planos_de_montaje", ej, cfg, {}); r = "PASA"
    except vp.FugaError: r = "bloquea"
    print(f"{leak:8} {r}")
vista_ia.planta_cliente = real
