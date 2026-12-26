# Plantilla: encargo de construcción semi resuelto

Cuándo: al encargar una construcción a una sesión o a un subagente cuyo modelo no es el de mayor capacidad del equipo. Quien encarga (el modelo de mayor capacidad) resuelve el diseño; quien construye implementa. Si un campo no se puede llenar, el diseño no está resuelto: se resuelve antes de encargar. Patrón P-16 del registro.

El campo «Ejecución» va en el bloque `despacho` del mismo contrato. Quien escribe el contrato reparte así su propio trabajo, como punto de partida:

| Parte | Quién | Modelo | Cómo se comprueba |
|---|---|---|---|
| Causa, diseño y criterio de aceptación | El hilo | Opus | Segundo agente, si lleva auditoría completa |
| Prototipo y medidas | Sub-agente | Sonnet | El hilo corre la prueba que lo demuestra |
| Archivos que toca y choques con otros contratos | Script | No lleva | Salida pegada en el contrato |
| Borrador del contrato | Sub-agente | Sonnet | El hilo lo corrige y pasa el validador |

<!-- plantilla: encargo-construccion -->
- **Qué se construye:** una línea.
- **Etapa:** `app usable`, con el criterio del roadmap al que sirve; o `periférico`, con el pedido de David que lo adelanta o el cierre de la app que lo habilita.
- **Qué se buscó antes:** qué hay en el repo (ruta), en librerías mantenidas y en servicios, y por qué no alcanza; y el camino más simple que se descartó, con su motivo.
- **Causa raíz:** si es un arreglo, la causa, la prueba que la muestra y los arreglos anteriores sobre lo mismo; si es provisorio, el issue con urgencia, responsable y sprint del definitivo. Si es algo nuevo, `no aplica: función nueva`.
- **Punto exacto:** ruta:línea en el sha base, con el sha.
- **Firma:** la firma de lo nuevo o de lo que cambia (nombre, parámetros, retorno).
- **Qué no se toca:** archivos, comportamientos o perfiles que tienen que quedar igual, byte a byte si aplica.
- **Tests y resultado esperado:** cada caso con su entrada y su salida esperada.
- **Mutante que tiene que morir:** el cambio mínimo que los tests tienen que detectar.
- **Escala:** los puntos E1 a E6 de `METODO-NUBE.md` §«Orden de trabajo y escala» que le tocan, con la prueba de cada uno; los demás, `no aplica` y el motivo.
- **Aceptación binaria:** la condición que se comprueba con un comando y da sí o no.
- **Decisiones ya tomadas:** lo que el encargo no deja abierto; si algo queda abierto, se nombra y se cierra por escrito antes del código.
<!-- fin plantilla -->
