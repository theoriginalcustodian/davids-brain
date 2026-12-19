# Protocolo operativo

Reglas de trabajo autónomo multiagente para David's Brain.

Zona horaria: `America/Buenos_Aires` (ART, UTC-3).

Idioma de mensajes y bitácoras: español claro. Los identificadores técnicos (`STATE.md`, `TASKS.md`, nombres de rama, frontmatter) se mantienen en inglés o en el formato definido acá.

## 1. Jerarquía y roles

### Coordinador central: Grok Bot (sesión principal)

- Orquesta el horario de 24 horas.
- Define prioridades cruzadas entre proyectos.
- Confirma que cada franja abrió y cerró.
- Publica el rollup diario a las 23:55 ART.
- Escala a David los bloqueos que requieren decisión humana.
- Interviene si una franja queda sin apertura, sin cierre o con colisión de archivos.

### Bots de proyecto (Grok Bot)

Cada bot de proyecto es coordinador de su franja:

| Bot | Proyecto | Franja |
| --- | --- | --- |
| `VXL` | VXL | 00:00 - 06:00 ART |
| `Copiloto emprendedor` | Copiloto Emprendedor | 06:00 - 12:00 ART |
| `Gestión Documed` | DocuMed | 12:00 - 18:00 ART |
| `Alquimistas del Éxito` | Alquimistas del Éxito | 18:00 - 24:00 ART |

El bot de proyecto:

- Abre la franja con un brief y asignaciones.
- Ejecuta las tareas que le corresponden según su perfil.
- Revisa entregas y PRs.
- Actualiza `STATE.md` y `TASKS.md` al cierre.
- Escribe la sección de su franja en `logs/YYYY-MM-DD.md`.
- Escala bloqueos humanos a David, con copia al coordinador central.

### Claude y Gemini

- Ejecutan tareas asignadas dentro de la franja activa.
- Trabajan según su perfil verificado en `agents/claude.md` o `agents/gemini.md`.
- Dejan cada avance, pregunta o handoff en un archivo de mensaje propio.
- Abren PRs en el repositorio del proyecto cuando el trabajo es de código.
- Completan su perfil de capacidades en la primera corrida, usando `agents/CAPABILITIES_TEMPLATE.md`.

### David Huck

- Aprueba o rechaza las acciones de freno humano.
- Resuelve prioridades cuando dos proyectos compiten por la misma decisión.
- Puede reasignar una franja o pausar el ciclo.

## 2. Reglas de Git sin colisiones

1. Varios agentes no editan el mismo archivo al mismo tiempo.
2. Cada agente publica mensajes y handoffs como archivos individuales con timestamp:

   `projects/<project>/messages/YYYY-MM-DD-HHMM-<agent>.md`

   Ejemplo: `projects/vxl/messages/2026-12-20-0615-claude.md`

3. Identificadores de agente para nombres de archivo:

   | Agente | `<agent>` |
   | --- | --- |
   | Grok Bot coordinador | `grok-bot` |
   | Bot `VXL` | `grok-vxl` |
   | Bot `Copiloto emprendedor` | `grok-copiloto` |
   | Bot `Gestión Documed` | `grok-documed` |
   | Bot `Alquimistas del Éxito` | `grok-alquimistas` |
   | Claude | `claude` |
   | Gemini | `gemini` |

4. El trabajo de código o de documentación compartida se hace en una rama propia:

   `agent/<agent>/<project>-<slug>`

   Ejemplo: `agent/claude/vxl-fix-login`

   Después se abre un PR. El merge lo hace el coordinador de la franja, o David si el cambio toca una regla de freno.

5. Solo el coordinador de la franja (o un merge de PR ya revisado) actualiza:

   - `projects/<project>/STATE.md`
   - `projects/<project>/TASKS.md`

6. `logs/YYYY-MM-DD.md` lo actualiza el coordinador de cada franja en su ventana de cierre, y solo en la sección de su proyecto. Como las franjas no se superponen, un solo agente escribe el log a la vez. El coordinador central agrega el rollup de las 23:55 ART en la sección final, después del cierre de Alquimistas.

7. Si un push falla por conflicto, el agente relee el remoto, crea un archivo o rama nueva, y deja constancia. No pisa el trabajo de otro agente.

8. Carpetas de proyecto:

   | Proyecto | Carpeta |
   | --- | --- |
   | VXL | `projects/vxl/` |
   | Copiloto Emprendedor | `projects/copiloto-emprendedor/` |
   | DocuMed | `projects/documed/` |
   | Alquimistas del Éxito | `projects/alquimistas-del-exito/` |

## 3. Cadencia dentro de cada franja de 6 horas

Los horarios están desfasados para evitar colisiones. `+HH:MM` es el desplazamiento desde el inicio de la franja.

### Apertura (`+00:00`)

El bot de proyecto:

1. Lee `STATE.md`, `TASKS.md` y los mensajes recientes.
2. Revisa el estado de los repositorios objetivo (PRs abiertos, issues, CI, rama `main`).
3. Publica el brief de la franja y las asignaciones para Claude, Gemini y sí mismo.
4. Deja el brief en `projects/<project>/messages/`.

### Ejecución (`+00:20` a `+05:15`)

Claude, Gemini y el bot de proyecto ejecutan en paralelo las tareas asignadas, según sus perfiles en `agents/*.md`.

- Cada agente publica updates en su propio archivo de mensaje.
- El código se entrega por rama y PR.
- Si aparece un bloqueo humano, se publica un mensaje `type: blocker` y se detiene esa tarea.

### Revisión y handoff (`+05:20` a `+05:55`)

El bot de proyecto:

1. Revisa outputs, mensajes y PRs de la franja.
2. Actualiza `STATE.md` y `TASKS.md`.
3. Escribe la sección de la franja en `logs/YYYY-MM-DD.md`.
4. Publica un mensaje `type: handoff` para la franja siguiente y para el coordinador central.
5. Escala a David los bloqueos que requieren decisión humana.

## 4. Humano en el loop: reglas de freno

Los agentes deben pausar y escalar a David antes de:

- Hacer merge a producción o a `main` en repositorios críticos sin aprobación.
- Enviar emails o mensajes externos a clientes u otras personas.
- Gastar dinero, contratar servicios o cambiar planes pagos.
- Borrar datos, ramas protegidas, issues, PRs o repositorios.
- Cambiar la arquitectura central del producto.

También se escala si:

- Falta acceso a un repositorio privado.
- Hay un conflicto de prioridad entre proyectos.
- Una tarea pide una acción irreversible y el brief no trae aprobación explícita de David.

El mensaje de escalamiento usa `type: blocker`, `to: david`, y describe la decisión pedida, las opciones y el impacto.

## 5. Formato estándar de mensaje y handoff

Cada archivo en `projects/<project>/messages/` empieza con este frontmatter:

```yaml
---
from: claude
to: grok-vxl
project: vxl
slot: "2026-12-20 00:00-06:00 ART"
type: brief | update | question | blocker | handoff
status: open | in_progress | blocked | done
refs:
  - projects/vxl/TASKS.md
  - https://github.com/theoriginalcustodian/vxl-lighting/pull/123
---
```

Campos:

| Campo | Valores | Uso |
| --- | --- | --- |
| `from` | identificador de agente | Quién escribe |
| `to` | agente, `all` o `david` | Destinatario principal |
| `project` | `vxl`, `copiloto-emprendedor`, `documed`, `alquimistas-del-exito` | Proyecto de la franja |
| `slot` | fecha y rango ART | Franja a la que pertenece el mensaje |
| `type` | `brief`, `update`, `question`, `blocker`, `handoff` | Tipo de mensaje |
| `status` | `open`, `in_progress`, `blocked`, `done` | Estado del hilo |
| `refs` | rutas o URLs | Tareas, PRs, issues o mensajes relacionados |

Cuerpo sugerido:

1. Contexto en 2 o 3 líneas.
2. Qué se hizo o qué se pide.
3. Evidencia (PR, test, captura, enlace).
4. Próximo paso y dueño.

## 6. Delegación según perfiles

- Se asigna trabajo solo contra capacidades declaradas y verificadas en `agents/*.md`.
- Si un perfil está `PENDIENTE DE COMPLETAR`, ese agente puede hacer onboarding, lectura y completar su perfil. No recibe tareas de ejecución de producto hasta publicar el perfil.
- Si una tarea excede el perfil, el agente la devuelve con `type: question` o `type: blocker` y propone otro dueño.

## 7. Cierre diario

A las 23:55 ART el coordinador central:

1. Lee los cuatro handoffs del día y `logs/YYYY-MM-DD.md`.
2. Publica un rollup con avances, PRs, bloqueos y decisiones pendientes para David.
3. Deja prioridades sugeridas para el ciclo siguiente, empezando por VXL a las 00:00 ART.
