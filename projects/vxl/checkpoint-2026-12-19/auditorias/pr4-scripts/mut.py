import os
import shutil, subprocess, sys, os, time
from pathlib import Path
SRC = Path(os.environ["VXL_PLATAFORMA"])
BASE = Path(os.environ.get("VXL_MUTANTES", "/tmp/vxl-mutantes"))
PAGO = ["tests/flujos/test_pago_y_reserva.py"]
M = {
 "M1_no_registra_sueltos_previos": ("flujos/actividades.py", "        for c in claves[:-1]:\n            await self._registrar_cobros(", "        for c in []:\n            await self._registrar_cobros(", PAGO),
 "M2_privados_invertido": ("flujos/actividades.py", "propios = {k: v for k, v in campos.items() if k in privados}", "propios = {k: v for k, v in campos.items() if k not in privados}", ["tests/flujos/test_contexto_imagen.py", "tests/flujos/test_pago_y_reserva.py", "tests/flujos/test_caso.py", "-k", "privad"]),
 "M3_no_registra_costos_de_la_salida": ("flujos/actividades.py", "        por_clave.update({c[\"clave\"]: c for c in costos})\n", "        pass\n", PAGO),
 "M4_error_nunca_libera": ("flujos/actividades.py", "            if paga_ and not getattr(error, \"hijo_sin_confirmar\", False):", "            if False:", PAGO),
 "M5_reserva_con_clave_base": ("flujos/actividades.py", "reservar_gasto(caso_id, efectiva, self.reservas[funcion])", "reservar_gasto(caso_id, clave_, self.reservas[funcion])", PAGO),
 "M6_primera_entrada_no_gana": ("flujos/almacen.py", "        self._entradas.setdefault((caso_id, clave), copy.deepcopy(entrada))", "        self._entradas[(caso_id, clave)] = copy.deepcopy(entrada)", PAGO),
 "M7_reintenta_no_reintentables": ("flujos/caso.py", "if intento == politica.intentos or _no_reintentable(e) or _cancelada(e):", "if intento == politica.intentos or _cancelada(e):", ["tests/flujos/test_caso.py", "tests/flujos/test_decisiones.py", "tests/flujos/test_politicas.py"]),
 "M8_subproc_ilegible_libera": ("flujos/subproceso.py", "    raise _sin_confirmar(ErrorAgente(\"interno\", f\"el subproceso de {funcion} terminó sin", "    raise (ErrorAgente(\"interno\", f\"el subproceso de {funcion} terminó sin", ["tests/flujos/test_subproceso.py", "tests/flujos/test_pago_y_reserva.py"]),

 "M9_timeout_libera": ("flujos/subproceso.py", "            raise _sin_confirmar(ErrorAgente(\"proveedor\", f\"se acabó el tiempo", "            raise (ErrorAgente(\"proveedor\", f\"se acabó el tiempo", ["tests/flujos/test_subproceso.py", "tests/flujos/test_pago_y_reserva.py", "tests/flujos/test_timeout.py"]),
 "M10_aplica_ya_hecha_sin_entrada": ("flujos/actividades.py", "        previa = await self.almacen.salida(caso_id, clave_)\n        if previa is not None:", "        previa = None\n        if previa is not None:", PAGO),

 "M11_libera_despues_de_guardar": ("flujos/actividades.py", "        if paga_:  # lo que no se gastó de lo apartado: la llamada ya terminó y sus cobros están registrados. ANTES de guardar la salida: si se cae\n            await self.almacen.liberar_reserva(efectiva)  # algo después, el reintento sale por «ya salió bien» y no tendría cómo soltarla\n", "", PAGO),
 "M12_reintento_manual_sin_mirar_saldo": ("flujos/actividades.py", "if reintento > 0 and paga_:", "if False:", PAGO + ["tests/flujos/test_caso.py", "tests/flujos/test_decisiones.py", "-k", "reintent or saldo or tope"]),
 "M13_entorno_con_VXL_PG": ("flujos/subproceso.py", 'ENTORNO_POR_PREFIJO = ("PYTHON", "LC_", "VXL_MOTOR", "VXL_PRUEBA")', 'ENTORNO_POR_PREFIJO = ("PYTHON", "LC_", "VXL_MOTOR", "VXL_PRUEBA", "VXL_PG")', ["tests/flujos/test_worker_arranque.py", "-k", "hijo_no_hereda"]),
}
name = sys.argv[1]
arch, a, b, tests = M[name]
if BASE.exists(): shutil.rmtree(BASE, ignore_errors=True)
shutil.copytree(SRC, BASE, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"))
p = BASE / arch
t = p.read_text(encoding="utf-8")
assert t.count(a) == 1, (name, t.count(a))
p.write_text(t.replace(a, b), encoding="utf-8")
env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1")
t0 = time.time()
r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-x", *tests], cwd=BASE, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=900)
tail = r.stdout.strip().splitlines()[-4:]
print(name, "=> MUERTO" if r.returncode != 0 else "=> SOBREVIVE", f"({time.time()-t0:.0f}s)")
print("\n".join(tail))
