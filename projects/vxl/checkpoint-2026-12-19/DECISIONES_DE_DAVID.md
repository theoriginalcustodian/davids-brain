# Lo que solo puede decidir David

Foto del 2026-12-19, 21:55. **Ninguna frena el arranque.** Ningún agente ni bot las contesta por David.

## Para ahora

| # | Decisión | Recomendación | Qué espera |
|---|---|---|---|
| 1 | Tope de gasto en la clave de OpenRouter, que hoy no tiene | US$ 20, el tope del sprint | nada |
| 2 | Cómo se corre el asistente del chat en las pruebas reales, si la nube no puede llamar a Anthropic | Correrlas en el servidor, que ya tiene la clave. La otra opción, pasar el asistente por OpenRouter, cambia la configuración aprobada | las 3 fichas con modelos reales |

## Para cuando llegue

| # | Decisión | Cuándo |
|---|---|---|
| 3 | OK para integrar #203: es rigging | cuando cierre su auditoría, empezando por el caso 232 |
| 4 | Una sesión corta en la PC para instalar la llave limitada del despliegue | antes de desplegar |
| 5 | Servidor propio, dominio, email y abogado | después del MVP |
| 6 | Windows o Linux con Wine para fabricar los archivos de grandMA3 (#181) | al abrir ese sprint |
| 7 | Abrir a los primeros clientes | al final |

## Acciones de David

- Revisar que el entorno `vxl-lighting` tenga la variable `VXL_CLAVES=/opt/vxl/claves.txt`.
- Opcional: bajar los GDTF de las Mini-B y decir si falta algún archivo que haya editado a mano.

## Resueltas al cierre

Contestadas por David en tarjeta, el 2026-12-19 a las 21:58:

- **Quién mergea los PR de los sprints de VXL: Claude**, la sesión coordinadora, como dice `PROTOCOL.md` §4.4. Es posterior a «los prs los mergea grok», de las 20:12 del mismo día. Grok puede mergear los PR no críticos que no son de un sprint.
- **El OK previo a Grok cubre solo lo no crítico.** Rigging, seguridad, producción, consolas, dinero y clientes esperan la respuesta directa de David.

Las decisiones **ya tomadas** están en [README §8](README.md#8-decisiones-de-david-que-ya-están-tomadas) y no se vuelven a preguntar.
