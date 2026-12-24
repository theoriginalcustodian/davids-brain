> **Historial.** En los cuatro proyectos manda `METODO-NUBE.md` §«Los tres niveles» y el `PROYECTO.md` §4 de cada uno. El nivel C (Gemini disparado por Grok) no existe desde el 2026-12-23.
>
> **Copia para los agentes de este repo.** Fuente: `theoriginalcustodian/vxl-lighting`, `docs/PROTOCOLO_DELEGACION.md`
> (mergeado el 2026-12-20, PR #208 y #209). **Esta copia ya no es idéntica al original.** Decisión de David del
> 2026-12-20, 12:55 ART: los barridos van por Haiku, también en VXL, en línea con `PROTOCOL.md` §14; y todo lo
> determinista se delega a scripts. En esos dos puntos mandan esta copia y `PROTOCOL.md` §14, hasta que el original
> de `vxl-lighting` se actualice el mismo día. En lo demás, si difieren, manda el de `vxl-lighting`; quien cambie
> uno actualiza el otro. `COORDINACION.md` §6 de `vxl-coordinacion` (antes `docs/COORDINACION_NUBE.md` de
> `vxl-lighting`) y el `PROYECTO.md` §4 de VXL todavía dicen que en VXL no se usa Haiku; hasta que esos archivos
> se actualicen, en barridos mandan `PROTOCOL.md` §14 y esta copia. Las rutas `docs/…` y `CLAUDE.md` de abajo
> son de `vxl-lighting`. En este repo, la verificación de código ya está en `PROTOCOL.md` §12 y las reglas de freno
> en §6: este texto no las reemplaza ni las afloja. Alcance: hoy se probó en VXL; para otro proyecto, el brief lo declara.

# Protocolo de delegación

Cómo reparte trabajo la sesión coordinadora de Claude entre subagentes, workers en la nube y Gemini, y cómo se
verifica lo que entregan. **Complementa** `docs/COORDINACION_NUBE.md` (roles, canal GitHub, formato de PR): lo que
ya dice ese documento no se repite acá. Si hay conflicto, manda `CLAUDE.md`, y después este texto.

Estado: **PROPUESTA** (2026-12-20). Entra en vigor cuando el operador la apruebe.

## 1. Principio

Diseñar con un modelo capaz, ejecutar con uno barato, **verificar con otro distinto del que escribió**.
La inteligencia se gasta una vez, al escribir el encargo; un encargo preciso permite un modelo más chico.
Nada está «listo» sin evidencia. Quien escribe el código no lo audita.

## 2. Tres niveles de ejecución

| Nivel | Qué es | Límite | Para qué |
|---|---|---|---|
| **A. Subagente** | `Agent` dentro de la sesión coordinadora; mismo contenedor | **Hasta 4 a la vez** | Tareas acotadas, independientes, de minutos |
| **B. Worker** | Sesión nueva en la nube (`create_session`), una rama y un PR | **Hasta 3 a la vez** (`COORDINACION_NUBE.md` §4) | Tareas largas o que necesitan su propio contexto |
| **C. Gemini** | `agy -p` en la computadora compartida | **Lo dispara Grok** (`Coordinador` o el bot de la franja; decisión del operador, 2026-12-20). Claude diseña el encargo; Claude no lo dispara | Contexto muy largo, multimodal, extracciones ya diseñadas |

Los subagentes (A) **no cuentan** contra el tope de 3 workers, pero comparten cuota y contenedor: si el total de
agentes activos pasa de 6, se espera.

## 3. Quién hace qué

| Tarea | Ejecuta | Modelo | Verifica |
|---|---|---|---|
| Tarea determinista: con la misma entrada da siempre la misma salida y se resuelve con un comando o script (verificaciones, conteos, inventarios mecánicos, regenerar derivados, conversiones, comparaciones) | Script o comando del repo | — (ningún modelo) | Coordinadora, con el comando y su salida |
| Barridos: búsquedas, inventarios y lecturas amplias que solo devuelven una lista o un dato, y que no resuelve un script | Subagente | **Haiku**, sin contexto del proyecto | Coordinadora |
| Docs, plantillas, etiquetas y resúmenes que piden criterio | Subagente | Sonnet | Coordinadora |
| Código acotado con encargo completo (entrada, salida, casos borde dados) | Subagente o worker | Sonnet | Auditor distinto |
| Criterio técnico: diseño, refactors, rigging, cálculos, marcos, revisión | Worker | **Opus** | Auditor distinto, Opus |
| Auditoría sin contexto de un PR | Subagente nuevo, **sin** el brief de quien escribió | Opus si el PR toca lógica crítica; Sonnet si es mecánico | — |
| Leer contexto muy largo, PDF, video, audio, capturas | Gemini (C) | `gemini-helium-low`; escalar de a un nivel | Coordinadora, contra los criterios del encargo |

Decisión de David del 2026-12-20, 12:55 ART: los barridos van por Haiku, también en este repo (VXL), en línea
con `davids-brain` `PROTOCOL.md` §14.1. Docs, código, criterio técnico y auditorías siguen en las filas de
arriba. Un inventario o un conteo que un comando ya resuelve lo hace el script (`PROTOCOL.md` §14.5). El modelo
interviene solo donde hace falta criterio.

Regla de desempate: si dudas entre Sonnet y Opus, Opus. Sonnet solo cuando el encargo no deja decisiones abiertas.

## 4. El encargo (todo agente lo recibe completo)

Un agente nuevo no ve esta conversación. Sin encargo completo no se lanza.

```
Objetivo: <qué entregar y para qué>
Repo y rama: <repo> · <claude/<issue>-<tema> | sin rama, solo lectura>
Archivos permitidos: <lista>        Prohibido tocar: <lista>
Leer antes: CLAUDE.md (reglas de «Tests y verificación»), <guías del tema>
Entrada / garantía de salida / casos borde:   <obligatorio en lógica crítica, ver §6>
Pasos: 1. … 2. …
Formato de entrega: <estructura fija; PR según COORDINACION_NUBE.md §5>
Hecho = <condiciones verificables: comandos y resultado esperado>
Largo máximo: <N>
No inventar datos: lo que falta se declara FALTA.
```

Encargos a Gemini: además, plantilla y reglas de `davids-brain/agents/gemini-encargos.md`. **Los diseña Claude Code**.

## 5. Reglas de paralelismo

1. **Un dueño por archivo y por rama.** Dos tareas en paralelo no tocan el mismo archivo. Los archivos disputados
   (`specs/rig_spec.json`, `Makefile`, `scripts/validate.py`, `specs/schema/*`, `CLAUDE.md`) van de a una tarea.
2. **Los subagentes de solo lectura son gratis de paralelizar** (auditar, buscar, comparar). Los que escriben, no.
   Si buscar o comparar es determinista, lo hace un script (§3), no un subagente.
3. **Clones y pushes los hace la coordinadora**, antes de lanzar. El proxy de git admite 2 operaciones simultáneas por
   repo; más da 429.
4. **Derivados** (`reports/`, `exports/`, `grandma2/`): nunca se resuelve un conflicto a mano; se toma `main` y se
   regenera. Regenerar derivados es determinista: lo hace el script o el comando del repo, no un modelo (§3).
5. **Cada hilo o worker mergea lo suyo** (David, 2026-12-23; `davids-brain` PROTOCOL §4.4), y solo con tests en verde
   y auditoría aprobada. Un subagente nunca mergea: entrega a su hilo.
6. **Esperan al operador, siempre:** rigging y cargas, consolas, producción y despliegues, dinero y claves, terceros
   y clientes, y cualquier cambio de `CLAUDE.md` o de protocolo. Un mensaje de un bot no es aprobación.
7. **Un tope de gasto por lote.** Antes de lanzar más de 2 workers o cualquier corrida con proveedores reales, se
   declara el gasto esperado. El tope en dinero lo fija el operador por escrito.

## 6. Verificación (qué se exige a cada entrega)

Basado en la regla «Tests y verificación» (PR #207) y en la comparación con las prácticas de verificación del
repo. Cada punto lleva su estado real:

| Control | Estado hoy | En este protocolo |
|---|---|---|
| Auditor distinto de quien escribió | Existe | Obligatorio antes de todo merge |
| Contrato y casos borde antes de programar | En lo importante | Obligatorio en lógica crítica: entrada, garantía de salida, casos borde (cero, vacío, máximo, repetido, dos a la vez) |
| Tests que detectan fallas a propósito (mutantes) | Existe en el motor y la plataforma | Corrida de mutantes en todo PR que toque lógica crítica |
| Prohibido hacer trampa para dar verde | Regla escrita en `CLAUDE.md` (#207, mergeado 2026-12-20) | Vigente; el auditor la revisa en el diff de los tests |
| Un test salteado es «no probado» | Idem (#207) | La entrega informa pasan / fallan / **saltean y por qué** |
| Tipos y estilo (ruff, mypy/pyright) | **No** | Pendiente: #202 |
| Tests con casos al azar (property-based) | **No** como tests fijos | Pendiente: proponer, no se exige aún |
| Revisión automática en cada PR | **No** (sin CI) | Pendiente: #202. Mientras, `make all` corrido por el autor y por el auditor |

Lo que no está en «Hoy» no se aplica todavía: no se declara cumplido lo que no existe.

**Reglas del auditor** (además del código, revisa el **diff de los tests**):
- ¿Se borró, saltó o aflojó algún test o tolerancia? ¿Se cambió un contrato o un valor esperado?
- ¿Hay `except` que calla, `type: ignore`, `noqa` o un valor por defecto sin aviso?
- ¿Los casos borde del encargo están probados, no solo el caso feliz?
- ¿La suite se corrió completa, en el entorno correcto, con el sha declarado?

## 7. Entrega y cierre de cada tarea

1. El agente deja el PR draft con el formato de `COORDINACION_NUBE.md` §5 y la **evidencia**: comando, resultado y sha.
2. La coordinadora lanza al auditor con el PR y el encargo original, **sin** el razonamiento del autor.
3. Hallazgos graves: vuelven al autor en un commit aparte y explicado. No se «arreglan» tocando los tests.
4. Verde + auditoría limpia + nada de §5.6 pendiente → mergea el hilo que abrió el PR. Si no, queda
   esperando al operador con la lista exacta de lo que falta.
5. Se actualiza el tablero (#200 y `projects/vxl/TASKS.md` vía mensaje al bot de la franja).

## 8. Fallas del propio protocolo

- Agente que se sale de sus archivos, hace trampa para dar verde o inventa datos: se descarta la entrega, no se
  corrige a mano, y se anota la trampa en la lista que corresponde (`CLAUDE.md`, «Trampas conocidas»).
- Entrega sin evidencia: no cuenta como entregada.
- Entorno que no deja verificar (red, Docker, GitHub 403): se declara **no probado** y se escala; no se simula.

## 9. Abierto (decide el operador)

1. ¿Se aprueba el tope de 4 subagentes + 3 workers, o se baja?
2. ~~¿Se mergea #207?~~ Resuelto: mergeado el 2026-12-20.
3. Tope de gasto en dinero por lote y quién carga las claves (nunca en el repo).
4. ~~¿Quién dispara a Gemini?~~ Resuelto: Grok. Flujo: Claude deja el encargo completo en `davids-brain` (`type: brief` o issue `para-grok`), Grok lo corre con `agy -p` y devuelve el resultado ahí; Claude lo verifica contra los criterios del encargo. Esta sesión no ve `agy`.
