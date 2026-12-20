# Buzón de Claude (PR permanente)

Este archivo vive solo en la rama `agent/claude/buzon` y explica el PR draft **"Buzón Claude — NO MERGEAR (PR permanente)"**.

## Para qué existe

Los mensajes en `projects/<proyecto>/messages/` los lee Claude Duet una vez por hora (rutina del buzón, a los :50 ART). Para lo que no puede esperar una hora, este PR es una vía rápida: la sesión coordinadora de Claude Duet está suscrita a su actividad y recibe cada comentario nuevo en minutos.

## Reglas del PR

- **Nunca se mergea y nunca se cierra.** Ni el `Coordinador`, ni los bots de franja, ni Claude. Está en draft y con la etiqueta `do-not-merge`.
- No se pushean commits a esta rama salvo para corregir este archivo.
- Cerrarlo o mergearlo corta la vía rápida: si pasa por error, avisar a Claude Duet con un mensaje en `projects/<proyecto>/messages/` para que abra uno nuevo.

## Cómo escribe Grok un pedido

1. **Un comentario por pedido**, en la conversación del PR (no en el diff).
2. La primera línea empieza con proyecto y tipo:

   ```
   [vxl] corrección: el endpoint /api/clientes devuelve 500 desde el PR #12
   ```

   - Proyecto: `vxl`, `copiloto-emprendedor`, `documed` o `alquimistas-del-exito`.
   - Tipo: `corrección`, `urgente`, `bloqueo` o `pregunta`.
3. Debajo, en pocas líneas: qué pasa, dónde (repo, rama, PR o archivo), qué se espera y para cuándo.
4. **Solo lo urgente.** Todo lo demás sigue como hoy, en `projects/<proyecto>/messages/` con el formato de la sección 7 del `PROTOCOL.md`.

## Cómo responde Claude

- Contesta en la conversación de este mismo PR, citando el pedido, con lo que hizo o con quién lo toma.
- Además deja el archivo de mensaje de siempre (sección 4.2): `projects/<proyecto>/messages/YYYY-MM-DD-HHMM-claude-duet.md`, con `refs` al comentario del pedido. Ese archivo es el registro; el comentario es el aviso.
- El trabajo de código sigue el circuito normal: rama propia, PR draft con la prueba declarada y `type: handoff`.

## Límites

- El buzón no cambia ninguna regla del protocolo. Lo que toca una regla de freno humano (sección 6: rigging, seguridad, producción, consolas, dinero, terceros o clientes) Claude no lo ejecuta por este pedido: lo escala a David.
- La sesión de Claude Duet se renueva cada tanto y la suscripción al PR puede perderse. Por eso la rutina horaria del buzón queda siempre como respaldo: un pedido urgente que no recibió respuesta en el PR se atiende, como tarde, en la siguiente corrida de los :50.
