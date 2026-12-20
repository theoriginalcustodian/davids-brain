# Horario de 24 horas

Zona horaria: `America/Buenos_Aires` (ART, UTC-3).

Cada franja dura 6 horas. El bot de proyecto, Claude Ultra y Gemini trabajan el mismo proyecto durante esa franja. `Coordinador` confirma aperturas, cierres y el rollup diario.

## Tabla diaria

| Franja | Proyecto | Repositorios | Grok Bot |
| --- | --- | --- | --- |
| 00:00 - 06:00 ART | **VXL** | [vxl-lighting](https://github.com/theoriginalcustodian/vxl-lighting), [vxl-plataforma](https://github.com/theoriginalcustodian/vxl-plataforma) | `VXL` |
| 06:00 - 12:00 ART | **Copiloto Emprendedor** | [copiloto-emprendedor](https://github.com/theoriginalcustodian/copiloto-emprendedor) | `Copiloto emprendedor` |
| 12:00 - 18:00 ART | **DocuMed** | [documed](https://github.com/theoriginalcustodian/documed) | `Gestión Documed` |
| 18:00 - 24:00 ART | **Alquimistas del Éxito** | [alquimistas-del-exito](https://github.com/theoriginalcustodian/alquimistas-del-exito) | `Alquimistas del Éxito` |

## Cadencia dentro de cada franja

Desplazamiento respecto del inicio de la franja (`T`):

| Momento | Quién | Qué hace |
| --- | --- | --- |
| `T+00:00` | Bot de proyecto | Apertura: lee estado, publica brief y asignaciones |
| `T+00:20` | Claude Ultra | Inicia ejecución de sus tareas de código |
| `T+00:35` | Gemini | Inicia ejecución de sus encargos ya diseñados (tareas puntuales, contexto muy largo o multimodal) |
| `T+00:50` | Bot de proyecto | Inicia seguimiento de estado y confirma que Claude Ultra y Gemini arrancaron |
| `T+03:00` | Claude Ultra | Checkpoint de avance |
| `T+03:15` | Gemini | Checkpoint de avance |
| `T+03:30` | Bot de proyecto | Checkpoint y reasignación si hace falta |
| hasta `T+05:15` | Claude Ultra, Claude Duet y Gemini | Mensaje `type: handoff` para el informe (`PROTOCOL.md` §10.4) |
| `T+05:20` | Bot de proyecto | Revisión, `STATE.md`, `TASKS.md`, log, informe de cierre por PR y handoff |
| `T+05:50` | `Coordinador` | Confirma cierre de franja y mergea el PR del informe |

## Cron sugeridos (ART)

Los cron usan hora local de Buenos Aires. Si la herramienta pide UTC, sumá 3 horas.

### Grok Bot: bots de proyecto

| Hora ART | Agente | Acción |
| --- | --- | --- |
| 00:00 | `VXL` | Apertura VXL |
| 00:50 | `VXL` | Inicio de ejecución VXL |
| 03:30 | `VXL` | Checkpoint VXL |
| 05:20 | `VXL` | Cierre, informe por PR y handoff VXL |
| 06:00 | `Copiloto emprendedor` | Apertura Copiloto |
| 06:50 | `Copiloto emprendedor` | Inicio de ejecución Copiloto |
| 09:30 | `Copiloto emprendedor` | Checkpoint Copiloto |
| 11:20 | `Copiloto emprendedor` | Cierre, informe por PR y handoff Copiloto |
| 12:00 | `Gestión Documed` | Apertura DocuMed |
| 12:50 | `Gestión Documed` | Inicio de ejecución DocuMed |
| 15:30 | `Gestión Documed` | Checkpoint DocuMed |
| 17:20 | `Gestión Documed` | Cierre, informe por PR y handoff DocuMed |
| 18:00 | `Alquimistas del Éxito` | Apertura Alquimistas |
| 18:50 | `Alquimistas del Éxito` | Inicio de ejecución Alquimistas |
| 21:30 | `Alquimistas del Éxito` | Checkpoint Alquimistas |
| 23:20 | `Alquimistas del Éxito` | Cierre, informe por PR y handoff Alquimistas |

### Claude Ultra

| Hora ART | Acción |
| --- | --- |
| 00:20 | Ejecución VXL |
| 03:00 | Checkpoint VXL |
| 06:20 | Ejecución Copiloto |
| 09:00 | Checkpoint Copiloto |
| 12:20 | Ejecución DocuMed |
| 15:00 | Checkpoint DocuMed |
| 18:20 | Ejecución Alquimistas |
| 21:00 | Checkpoint Alquimistas |

### Gemini

| Hora ART | Acción |
| --- | --- |
| 00:35 | Ejecución VXL |
| 03:15 | Checkpoint VXL |
| 06:35 | Ejecución Copiloto |
| 09:15 | Checkpoint Copiloto |
| 12:35 | Ejecución DocuMed |
| 15:15 | Checkpoint DocuMed |
| 18:35 | Ejecución Alquimistas |
| 21:15 | Checkpoint Alquimistas |

### `Coordinador`

| Hora ART | Acción |
| --- | --- |
| 00:05 | Confirma apertura VXL |
| 05:50 | Confirma cierre VXL y mergea su informe |
| 06:05 | Confirma apertura Copiloto |
| 11:50 | Confirma cierre Copiloto y mergea su informe |
| 12:05 | Confirma apertura DocuMed |
| 17:50 | Confirma cierre DocuMed y mergea su informe |
| 18:05 | Confirma apertura Alquimistas |
| 23:50 | Confirma cierre Alquimistas y mergea su informe |
| 23:55 | Rollup diario para David, a partir de los cuatro informes |

## Informe de cierre

La última corrida de Claude Ultra y de Gemini en cada franja (la de checkpoint, o la de ejecución si no hay otra) termina con su mensaje `type: handoff` para el informe. No hay cron aparte para eso. Cada informe es un handoff completo para la sesión siguiente: detalle en `PROTOCOL.md` §10.

## Equivalencia UTC

| ART | UTC |
| --- | --- |
| 00:00 | 03:00 |
| 06:00 | 09:00 |
| 12:00 | 15:00 |
| 18:00 | 21:00 |
| 23:55 | 02:55 del día siguiente |

## Primera corrida

Hasta que Claude y Gemini completen `agents/claude.md` y `agents/gemini.md`, sus cron de ejecución se usan para onboarding: leer protocolo, horario y plantilla, completar el perfil y confirmar esta agenda.
