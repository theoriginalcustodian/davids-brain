import os
import asyncio, sys, uuid, tempfile, json
from pathlib import Path
sys.path.insert(0, os.environ["VXL_PLATAFORMA"])
sys.path.insert(0, os.environ["VXL_PLATAFORMA"] + "/.motor")
sys.path.insert(0, os.environ["VXL_PLATAFORMA"] + "/tests/flujos")
from flujos.actividades import Actividades, ConversarIn
from flujos.almacen import AlmacenMemoria
from flujos.ejecutores import EjecutorEnHilo
from flujos.motor import MotorSimulado
from ayudas import RESERVAS
import fichas

def campo(v): return {"valor": v, "estado": "recibido", "fuente": "chat", "fecha": "2026-12-19T10:00:00.000000Z"}

async def main():
    caso = str(uuid.uuid4())
    al = AlmacenMemoria(privados={"0.1"})
    al.sembrar(caso)
    al.agregar_mensaje(caso, "m"+"1"*31, "hola")
    motor = MotorSimulado()
    motor.al_conversar_campos("hola", {"0.1": campo("NOMBRE-SECRETO")})
    tmp = Path(tempfile.mkdtemp())
    act = Actividades(al, motor, tmp, ejecutor=EjecutorEnHilo(motor), reservas=RESERVAS)
    orig = al.guardar_salida
    fallos = []
    async def guardar(caso_id, clave, salida):
        if not fallos:
            fallos.append(1); raise RuntimeError("la base se cayo justo al guardar la salida")
        return await orig(caso_id, clave, salida)
    al.guardar_salida = guardar
    e = lambda i: ConversarIn(caso, "m"+"1"*31, 1, "conversando", 1, intento=i)
    try:
        await act.conversar(e(1))
    except Exception as x:
        print("intento1:", type(x).__name__, x)
    try:
        r = await act.conversar(e(2))
        print("intento2 OK:", r)
    except Exception as x:
        print("intento2:", type(x).__name__, getattr(x, "type", None), "non_retryable=", getattr(x, "non_retryable", None))
    print("pagos:", sum(motor.pagos.values()), "costos:", [c["clave"] for c in await al.costos(caso)], "abiertas:", al.reservas)
asyncio.run(main())
