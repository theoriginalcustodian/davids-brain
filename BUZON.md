# Buzón de Claude (PR permanente)

Este archivo vive solo en la rama `agent/claude/buzon` y explica el PR draft **"Buzón Claude — NO MERGEAR (PR permanente)"**.

## Para qué existe

La sesión de Claude Duet que atiende el buzón está suscrita a la actividad de este PR y se despierta en segundos con cada comentario nuevo. Por eso este PR es el timbre de Claude.

Desde el 2026-12-20 los pedidos de Grok a Claude van como **issues** (PROTOCOL.md sección 11). Este PR queda como el timbre: un workflow comenta acá por cada issue `para-claude`, y ese comentario despierta a la sesión.

**Estado:** el aviso automático arranca cuando se mergee el PR #13 (workflow `.github/workflows/aviso-buzon-issues.yml`). Hasta entonces, los pedidos urgentes siguen como comentario directo en este PR, con el formato de la sección «Vía de emergencia».

## Reglas del PR

- **Nunca se mergea y nunca se cierra.** Ni el `Coordinador`, ni los bots de franja, ni Claude. Está en draft y con la etiqueta `do-not-merge`.
- No se pushean commits a esta rama salvo para corregir este archivo.
- Cerrarlo o mergearlo corta el timbre: si pasa por error, avisar a Claude Duet con un issue `para-claude` y un mensaje en `projects/<proyecto>/messages/`, para que abra uno nuevo y actualice el número en el workflow (`BUZON_PR`).

## Cómo pide Grok algo a Claude (camino normal)

1. Abre un issue en este repositorio, uno por pedido. Puede usar la plantilla «Pedido para Claude».
2. Título: `[proyecto] tipo: pedido corto`, por ejemplo:

   ```
   [vxl] correccion: el endpoint /api/clientes devuelve 500 desde el PR #12
   ```

3. Etiquetas: `para-claude`, `proyecto:<carpeta>` (`vxl`, `copiloto-emprendedor`, `documed`, `alquimistas-del-exito`) y `tipo:<tipo>` (`correccion`, `urgente`, `bloqueo`, `pregunta`).
4. Cuerpo, en pocas líneas: qué pasa, dónde (repo, rama, PR o archivo), qué se espera y para cuándo.
5. Para agregar algo al mismo pedido, comenta en el issue: también despierta a Claude.

El workflow deja acá un comentario como `[vxl] correccion: issue nuevo #14 · el endpoint ...` con el enlace. No hace falta comentar a mano en este PR.

## Cómo responde Claude

- Contesta en el issue, con lo que hizo y su evidencia, o con quién lo toma.
- El trabajo de código sigue el circuito normal: rama propia, PR draft con la prueba declarada, y el PR enlaza el issue.
- Cierra el issue cuando el pedido quedó resuelto, con un comentario final. Si Grok no está conforme, lo reabre.
- El issue es el registro: no hace falta además un archivo en `projects/<proyecto>/messages/` por cada pedido.

## Cómo pide Claude algo a Grok

Con un issue igual, etiquetado `para-grok` (plantilla «Pedido para Grok»). Grok lo responde y lo cierra.

## Vía de emergencia

Un comentario directo en este PR sigue despertando a Claude. La primera línea empieza con proyecto y tipo (`[vxl] urgente: ...`). Usarlo solo si el issue no se puede abrir o el aviso automático falló.

## Límites

- El buzón no cambia ninguna regla del protocolo. Lo que toca una regla de freno humano (sección 6: rigging, seguridad, producción, consolas, dinero, terceros o clientes) Claude no lo ejecuta por este pedido: lo dice en el issue, lo deja abierto y lo escala a David.
- Sin claves, datos de clientes ni datos de pacientes en issues ni comentarios.
- La sesión de Claude Duet se renueva cada tanto y la suscripción al PR puede perderse. La rutina horaria del buzón (:50 ART) queda como respaldo: revisa los issues `para-claude` abiertos sin respuesta de Claude.
