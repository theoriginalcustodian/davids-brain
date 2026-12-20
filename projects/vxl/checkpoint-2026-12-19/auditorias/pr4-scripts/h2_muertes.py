import os
import asyncio, sys, uuid, tempfile, json
from pathlib import Path
R = os.environ["VXL_PLATAFORMA"]
sys.path[:0] = [R, R + "/.motor", R + "/tests/flujos"]
from flujos.actividades import Actividades, PasoIn
from flujos.almacen import AlmacenMemoria
from flujos.ejecutores import EjecutorEnHilo
from flujos.motor import MotorSimulado, CorteDeProceso
from ayudas import RESERVAS

METODOS = ["salida","limites","entrada_guardada","guardar_entrada","reservar_gasto","registrar_costo","liberar_reserva","guardar_salida","registrar_error","guardar_direcciones","expediente","talle","brief","fotos"]

async def escenario(k, modo):
    caso = str(uuid.uuid4()); al = AlmacenMemoria(); al.sembrar(caso); await al.guardar_talle(caso, "S")
    motor = MotorSimulado(); motor.liberar.set()
    tmp = Path(tempfile.mkdtemp())
    act = Actividades(al, motor, tmp, ejecutor=EjecutorEnHilo(motor), reservas=RESERVAS)
    cuenta = {"n": 0, "armado": False}
    for m in METODOS:
        orig = getattr(al, m)
        def hacer(orig=orig, m=m):
            async def w(*a, **kw):
                if cuenta["armado"]:
                    cuenta["n"] += 1
                    if cuenta["n"] == k:
                        raise RuntimeError(f"muerte en {m}#{k}")
                return await orig(*a, **kw)
            return w
        setattr(al, m, hacer())
    if modo == "motor_corta_despues_de_pagar":
        motor.cortar_despues_de_pagar("direcciones")
    cuenta["armado"] = True
    r1 = None
    try:
        await act.direcciones(PasoIn(caso, intento=1))
        r1 = "ok"
    except BaseException as e:
        r1 = f"{type(e).__name__}:{str(e)[:40]}"
    cuenta["armado"] = False
    try:
        await act.direcciones(PasoIn(caso, intento=2)); r2 = "ok"
    except BaseException as e:
        r2 = f"{type(e).__name__}:{getattr(e,'type','')}"
    pagadas = sorted(p.name for p in (tmp/caso/".resultados").glob("direcciones.*.c*.json")) if (tmp/caso/".resultados").exists() else []
    costos = sorted(c["clave"] for c in await al.costos(caso))
    return r1, r2, len(pagadas), len(costos), dict(al.reservas), cuenta["n"]

async def main():
    # primero, cuántas llamadas hace un recorrido limpio
    for modo in ("normal", "motor_corta_despues_de_pagar"):
        print("== modo", modo)
        k = 1
        while True:
            r1, r2, pag, cos, abiertas, n = await escenario(k, modo)
            if n < k and modo == "normal":
                break
            flag = []
            if r2 != "ok": flag.append("INTENTO2_FALLA")
            if pag != cos: flag.append(f"COBRO_SIN_REGISTRAR(pagos={pag},costos={cos})")
            if pag > 2: flag.append("PAGO_DE_MAS")
            if abiertas: flag.append(f"RESERVAS_ABIERTAS={len(abiertas)}")
            print(f"k={k:2d} i1={r1[:48]:48s} i2={r2:6s} pagos={pag} costos={cos} abiertas={len(abiertas)} {' '.join(flag)}")
            k += 1
            if k > 40: break
asyncio.run(main())
