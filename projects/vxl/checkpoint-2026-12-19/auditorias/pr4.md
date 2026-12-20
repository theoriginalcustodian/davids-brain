**Re-auditoría del delta `461ab26..1d55c30` (nivel 2): aprobar con arreglos.** Se cortó por la detención del 2026-12-19.

Los 9 arreglos pedidos están: 7 cerrados y 2 con una parte abierta (la limpieza y las claves del worker). Prueba en el servidor sobre `1d55c30`, declarada por la sesión B: `probar_remoto.sh --flujo`, 269 pasan, 4 salteados, 0 fallan. La coordinadora no la repitió.

**Antes de mergear**
1. **Alta · la contraseña de la base se puede leer desde el proceso del motor** (razonado, sin ejecutar). `infra/worker.yml` tiene `init: true` y pasa la contraseña en la variable `VXL_PG_WORKER`. Con `init`, el proceso 1 es `tini`, con el mismo usuario y el mismo entorno. El `prctl` protege solo al worker, así que el hijo podría leer `/proc/1/environ`. Arreglo: pasar la conexión por archivo de solo lectura, como las claves. Prueba: dentro del contenedor, el hijo intenta leer `/proc/1/environ` y no encuentra la contraseña.
2. **Media · la limpieza no ve imágenes sueltas** (comprobado en el servidor). En `scripts/probar_remoto.sh --limpiar`, `docker image ls --format '{{.Label …}}'` da error: ese campo existe en `docker ps` y no en `docker image ls`. El error queda tapado por la tubería. Arreglo: pedir los id con `--filter` y leer la etiqueta con `docker image inspect`.
3. **Media · apagado.** `infra/worker.yml` no define `stop_grace_period`: Docker corta a los 10 s y el worker espera 300. Va `stop_grace_period: 310s`, con un test que compare los dos valores.
4. **Baja · mutantes.**
   - 5 de `tests/flujos/mutantes.py` ya no encuentran su texto (líneas 157, 204, 208, 266 y 302): actualizarlos.
   - 7 sobreviven porque su test se saltea sin Postgres: correrlos con base.
   - Nuevos que sobreviven: quitar de `main()` las opciones de arranque, `proteger_proceso` o `instalar_apagado`. Falta un test del armado de `main()`.
   - Falta un test de `conversar` con reintento `.iK` que detecte si se guarda la entrada con los datos privados.

**Anotado, no bloquea:** un `OSError` posterior al lanzamiento del hijo se trataría como «no se pagó nada» (sin comprobar).

**Sin problemas:** datos privados en registros, errores o historial; SQL y permisos (no cambiaron); orden de bloqueos de las reservas.

Scripts: `davids-brain`, `projects/vxl/checkpoint-2026-12-19/auditorias/pr4-scripts/`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
