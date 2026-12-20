# Lo que solo puede decidir David

Foto del 2026-12-19, 21:55. **Ninguna frena el arranque.** Ningún agente ni bot las contesta por David.

## Para ahora

| # | Decisión | Recomendación | Qué espera |
|---|---|---|---|
| 1 | Quién mergea los PR del sprint. David confirmó dos veces que **Claude**, y así está en `PROTOCOL.md` §4.4. El 2026-12-19 a la noche llegó el pedido de que mergee Grok | Dejar a Claude: es quien audita el código. **Hasta que David lo cambie, vale el protocolo** | nada |
| 2 | Tope de gasto en la clave de OpenRouter, que hoy no tiene | US$ 20, el tope del sprint | nada |
| 3 | Cómo se corre el asistente del chat en las pruebas reales, si la nube no puede llamar a Anthropic | Correrlas en el servidor, que ya tiene la clave. La otra opción, pasar el asistente por OpenRouter, cambia la configuración aprobada | las 3 fichas con modelos reales |

## Para cuando llegue

| # | Decisión | Cuándo |
|---|---|---|
| 4 | OK para integrar #203: es rigging | cuando cierre su auditoría, empezando por el caso 232 |
| 5 | Una sesión corta en la PC para instalar la llave limitada del despliegue | antes de desplegar |
| 6 | Servidor propio, dominio, email y abogado | después del MVP |
| 7 | Windows o Linux con Wine para fabricar los archivos de grandMA3 (#181) | al abrir ese sprint |
| 8 | Abrir a los primeros clientes | al final |

## Acciones de David

- Revisar que el entorno `vxl-lighting` tenga la variable `VXL_CLAVES=/opt/vxl/claves.txt`.
- Opcional: bajar los GDTF de las Mini-B y decir si falta algún archivo que haya editado a mano.

Las decisiones **ya tomadas** están en [README §8](README.md#8-decisiones-de-david-que-ya-están-tomadas) y no se vuelven a preguntar.
