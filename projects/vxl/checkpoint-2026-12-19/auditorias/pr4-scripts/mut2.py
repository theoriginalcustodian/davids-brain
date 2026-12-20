import os
import shutil, subprocess, sys, os, time
from pathlib import Path
SP = Path(os.environ.get("VXL_MUTANTES", "/tmp/vxl-mutantes"))
SRC = Path(os.environ["VXL_PLATAFORMA"])
PRIV = ["tests/flujos/test_privados_memoria.py", "tests/flujos/test_contexto_imagen.py", "tests/flujos/test_pago_y_reserva.py", "tests/flujos/test_caso.py", "-k", "privad or conversar or turno"]
PAGO = ["tests/flujos/test_pago_y_reserva.py", "tests/flujos/test_privados_memoria.py", "tests/flujos/test_reserva_con_subproceso.py"]
WORK = ["tests/flujos/test_worker_arranque.py", "tests/flujos/test_scripts.py"]
M = {
 "N1_ademas_con_entrada_con_privados": ("flujos/actividades.py", "ademas=(clave_, guardada) if efectiva != clave_ else None)", "ademas=(clave_, entrada) if efectiva != clave_ else None)", PRIV + ["tests/flujos/test_timeout.py"]),
 "N2_privados_en_salida_sin_separar": ("flujos/actividades.py", "            salida, propios = await self._separar_privados(salida)", "            _, propios = await self._separar_privados(salida)", PRIV),
 "N3_tope_reintentable": ("flujos/actividades.py", 'error = ErrorAgente("interno", "la llamada llegó al tope de lo apartado", reintentable=False,', 'error = ErrorAgente("interno", "la llamada llegó al tope de lo apartado", reintentable=True,', PAGO),
 "N4_tope_no_libera_reserva": ("flujos/actividades.py", "                registro.warning(json.dumps({\"evento\": \"tope_de_la_llamada\", \"caso_id\": caso_id, \"funcion\": funcion}))\n", "                registro.warning(json.dumps({\"evento\": \"tope_de_la_llamada\", \"caso_id\": caso_id, \"funcion\": funcion}))\n                error.hijo_sin_confirmar = True\n", PAGO),
 "N5_oserror_sin_confirmar": ("flujos/subproceso.py", "            raise ErrorAgente(\"interno\", f\"no se pudo lanzar el proceso de {funcion}\", reintentable=True,\n                              huella=huella_de(funcion, \"no_arranco\")) from None", "            raise _sin_confirmar(ErrorAgente(\"interno\", f\"no se pudo lanzar el proceso de {funcion}\", reintentable=True,\n                              huella=huella_de(funcion, \"no_arranco\"))) from None", PAGO),
 "N6_main_sin_opciones": ("flujos/worker.py", "                              **opciones_de_arranque())", "                              max_concurrent_activities=MAX_ACTIVIDADES)", WORK),
 "N7_main_sin_proteger": ("flujos/worker.py", "    protegido = proteger_proceso()  # lo primero", "    protegido = False  # lo primero", WORK),
 "N8_main_sin_apagado": ("flujos/worker.py", "    instalar_apagado(worker)\n", "", WORK),
 "N9_gracia_rango": ("flujos/worker.py", "if not 0 <= segundos <= 3600:", "if not segundos <= 3600:", WORK),
 "N10_privados_orden_invertido_guardar": ("flujos/almacen.py", "        if campos_privados:\n            self._expedientes[caso_id][\"campos\"].update(copy.deepcopy(campos_privados))\n        self._salidas[(caso_id, clave)] = copy.deepcopy(salida)", "        self._salidas[(caso_id, clave)] = copy.deepcopy(salida)\n        if campos_privados:\n            self._expedientes[caso_id][\"campos\"].update(copy.deepcopy(campos_privados))", PAGO),
 "N11_oserror_amplio": ("flujos/subproceso.py", "        except OSError:  # el hijo ni arrancó", "        except Exception:  # el hijo ni arrancó", PAGO),
 "N12_libera_antes_de_registrar": ("flujos/actividades.py", "        if paga_:  # lo que no se gastó de lo apartado: la llamada ya terminó y sus cobros están registrados. ANTES de guardar la salida: si se cae\n            await self.almacen.liberar_reserva(efectiva)", "        if False:\n            await self.almacen.liberar_reserva(efectiva)", PAGO),
}
name = sys.argv[1]
arch, a, b, tests = M[name]
BASE = SP / f"aud_t3a2_mut_{name}"
if BASE.exists(): shutil.rmtree(BASE, ignore_errors=True)
shutil.copytree(SRC, BASE, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache", ".git"))
p = BASE / arch
t = p.read_text(encoding="utf-8")
assert t.count(a) == 1, (name, t.count(a))
p.write_text(t.replace(a, b), encoding="utf-8")
env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1")
t0 = time.time()
r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-x", *tests], cwd=BASE, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600)
tail = r.stdout.strip().splitlines()[-3:]
print(name, "=> MUERTO" if r.returncode != 0 else "=> SOBREVIVE", f"({time.time()-t0:.0f}s)")
print("\n".join(tail))
shutil.rmtree(BASE, ignore_errors=True)
