# Patrón canónico — Checkpoint + Resume en Claude Code (global)

Sistema para sobrevivir cortes de sesión (créditos agotados, crash de Claude/VSCode, PC reboot, end-of-day, handoff entre modelos) **sin perder progreso**. Aplicable a cualquier proyecto Claude Code.

Skills asociadas:
- `/checkpoint` — escribe snapshot del estado actual
- `/resume-work` — lee el snapshot más reciente y retoma trabajo

---

## ⚠️ Hechos verificados empíricamente

1. **NO tengo monitoreo automático de créditos**. `/usage` es slash interactivo del cliente UI, no accesible programáticamente. Comandos `claude usage` y similares no son sub-comandos del CLI.
2. **Las sesiones Claude Code pueden morir en cualquier momento**: créditos agotados, crash, reboot Windows, pérdida de red, end-of-day declarado.
3. **La auto-memory de cada proyecto** (`~/.claude/projects/<proj-key>/memory/`) **sobrevive disco** — persiste a todos los cortes anteriores.
4. **Próxima sesión Claude carga MEMORY.md del proyecto automáticamente al inicio** — eso me da el handle para descubrir checkpoints sin estado conversacional.
5. **Skills user-scope global** (`~/.claude/commands/*.md`) se auto-cargan en cualquier proyecto.

---

## Cuándo escribir checkpoint

✅ **Automático** (sin pedido explícito del operador):
- Tras completar cada **wave** en sprints multi-componente paralelizados.
- Tras cada **hito significativo** en sesiones >2h (PR mergeado, sub-agente bg completado, decisión arquitectónica aprobada).
- Al final de cada hora trabajada cuando hay state acumulado en memoria conversacional.
- Inmediatamente cuando el operador dice `/checkpoint`, "snapshot esto", "guardá el estado", "dejá registro".
- Cuando el operador reporta `/usage` con saldo bajo (umbral sugerido: <20% restante o <2h estimado de uso).

⚠️ **Obligatorio** (NUNCA omitir):
- ANTES de invocar `/programa-job` para "retomar trabajo a hora X" — el cronjob necesita el checkpoint para saber qué retomar.
- ANTES de declarar end-of-session.
- Cuando detecto que la próxima acción consume mucho (>5 sub-agents paralelos, refactor masivo, deploy multi-step).
- Cuando el operador hace cambio significativo de contexto ("paro acá, retomamos en X horas").

❌ **NO escribir** (sobreingeniería):
- Tras cada turn individual.
- Para tareas <30 min wall.
- Cuando ya hay checkpoint de hace <10 min sin cambios significativos desde entonces.

---

## Estructura canónica de un checkpoint

```markdown
---
name: Checkpoint <scope> — <YYYY-MM-DD HH:MM>
description: Snapshot ejecutivo para retomar trabajo. Estado actual + próximos pasos concretos + contexto crítico.
type: checkpoint
session_id: <opcional — dejar "unknown" si no se conoce; el sistema auto-inyecta originSessionId al guardar el archivo>
project_root: <absolute path del proyecto activo>
parent_checkpoint: <path al checkpoint anterior si existe, sino null>
---

# Auto-inyección del sistema (no rellenar manualmente)
# Al escribir el archivo, Claude Code agrega automáticamente:
#   originSessionId: <UUID de la sesión actual, ej. 0134e87c-71f7-4716-a18b-8bac6c9a6f1a>
# Validado empíricamente 2026-05-21. Usable por /resume-work para correlacionar con ~/.claude/sessions/.

# Checkpoint — <scope> — <YYYY-MM-DD HH:MM>

## 🎯 Objetivo de la sesión / sprint
<1-3 líneas describiendo el objetivo global del trabajo>

## ✅ Hecho (qué ya quedó cerrado)
- <item 1 con link a PR/commit/archivo si aplica>
- <item 2>

## 🔄 En curso (qué está a medio hacer)
- <item con detalle del estado: "branch X creada, falta tests"; "PR #N abierto pendiente review"; "wave A 3/5 sub-agents terminados">

## ⏭️ Próximos pasos concretos
1. <acción concreta 1 — qué archivo/comando/decisión>
2. <acción concreta 2>
3. <acción concreta 3>

## ⚠️ Bloqueos / decisiones pendientes del operador
- <bloqueo X que necesita decisión humana>
- <pregunta abierta Y>

## 📚 Contexto crítico para retomar
- Archivos modificados sin commitear: <lista>
- Branch actual: <name>
- PRs/issues abiertos relacionados: <lista>
- Sub-agents en background sin completar: <IDs>
- Cronjobs activos: <IDs + cron + propósito>
- Memorias proyecto-específicas relevantes: <paths>

## 🧠 Modelo mental / supuestos
<frases declarativas sobre el estado mental: "asumimos que X funciona", "todavía no validamos Y", "decidimos posponer Z">

## 📊 Estimación de progreso
- Avance vs objetivo: <X%>
- Tiempo gastado: <Nh wall>
- Tiempo estimado restante: <Mh wall>
```

---

## Path convention

```
<project_root>/memory/checkpoints/checkpoint_<YYYY-MM-DD_HHMM>_<scope>.md
```

**Naming**:
- `<YYYY-MM-DD_HHMM>` ISO local (sortable lexicográficamente).
- `<scope>` = 3-6 palabras lowercase-underscore identificando el trabajo. Ejemplos:
  - `checkpoint_2026-05-20_1430_sprint_testing_e2e.md`
  - `checkpoint_2026-05-21_0915_dt22_rls_fix.md`
  - `checkpoint_2026-05-25_2117_eod_pre_credit_renewal.md`

**Si el proyecto NO tiene carpeta `memory/`** (ej. sesión fuera de proyecto Claude Code reconocido): fallback `~/.claude/checkpoints/global/checkpoint_<...>.md`. Crear el directorio proactivamente con PowerShell `New-Item -ItemType Directory -Force`.

---

## Workflow integrado

```
┌─ Sesión arranca ────────────────────────────────────────┐
│ 1. MEMORY.md se autocarga (incluye pointer a checkpoints)│
│ 2. /resume-work detecta checkpoint reciente (<48h)       │
│ 3. Si existe → presenta resumen + pide confirmación      │
│ 4. Operador OK → retomo desde "Próximos pasos"           │
└───────────────────────────────────────────────────────────┘
                       ↓
┌─ Durante trabajo ────────────────────────────────────────┐
│ • /checkpoint automático tras cada wave                  │
│ • /checkpoint manual cuando operador lo pide             │
└───────────────────────────────────────────────────────────┘
                       ↓
┌─ End-of-session / pre-corte ────────────────────────────┐
│ • /checkpoint final con scope "eod" o "pre_<motivo>"    │
│ • Opcional: /programa-job para retomar a hora X         │
│   (el cronjob arranca con prompt que invoca /resume-work)│
└───────────────────────────────────────────────────────────┘
```

---

## Composición con `/programa-job`

Cuando programes un cronjob para retomar trabajo post-renovación de créditos, el prompt del job debe ser MÍNIMO + invocar `/resume-work`:

```
Sos Claude Code retomando una sesión post-corte de créditos.

OBJETIVO: invocá /resume-work y continuá desde el último checkpoint.

CONSTRAINTS:
- Leer primero el checkpoint más reciente en memory/checkpoints/
- Confirmar próximos pasos con el operador ANTES de mutar nada
- Si han pasado >24h desde el checkpoint, validar empíricamente que el estado del repo/cloud no cambió desde entonces (V-RES)

OUTPUT:
- Reporte ≤8 líneas al REPL: timestamp checkpoint origen, scope, próximos pasos top-3, qué validaciones hiciste, qué necesitás del operador para continuar
```

---

## Anti-patterns

❌ **Checkpoint sin "próximos pasos" concretos**. Un checkpoint que dice "trabajo en progreso" sin acciones específicas es inútil — la próxima sesión no sabe qué hacer.
❌ **Estructura libre**. Usar el template canónico. Las sections facilitan parsing automático por `/resume-work`.
❌ **Hardcodear "todo bien"**. Si hay bloqueos o supuestos no validados, **declararlos explícitamente**. La próxima sesión confiará en lo que diga el checkpoint.
❌ **Múltiples checkpoints contradictorios** sin invocar `/resume-work` entre medio. Cada checkpoint debe declarar `parent_checkpoint` si supersede a otro.
❌ **Olvidar registrar sub-agentes bg / cronjobs activos**. Si la sesión muere y hay state distribuido, la próxima sesión tiene que saberlo para no duplicar trabajo.
❌ **Checkpoint masivo** (>500 líneas). Si el contexto que querés persistir es ese grande, dividir en: checkpoint ejecutivo (≤200 líneas) + archivo aparte con el detalle.
❌ **Olvidar el directorio**: `memory/checkpoints/` debe existir antes de escribir. Crear con `New-Item -ItemType Directory -Force` si no existe.

---

## Refinamientos empíricos (actualizar tras cada uso real)

Reservado para lecciones aprendidas en sesiones reales. Empezar con tabla vacía:

| Fecha | Sesión / scope | Hallazgo | Refinamiento aplicado al pattern |
|---|---|---|---|
| 2026-05-21 07:52 | `sistema_kickoff_resume_canonizado_global` (origin session `0134e87c-71f7-4716-a18b-8bac6c9a6f1a`) | Al escribir checkpoint con `session_id: unknown` en frontmatter manual, **el sistema Claude Code auto-inyectó** un campo adicional `originSessionId: <uuid_real>` con el ID de la sesión activa. Auto-injection ocurre al `Write` del archivo, sin opt-in. | Frontmatter template actualizado: `session_id` ahora marcado como opcional + comentario explicando que `originSessionId` se auto-inyecta. `/resume-work` puede usar `originSessionId` para correlacionar con `~/.claude/sessions/<id>/` si necesita debugging cross-session. |

---

## Composición con framework Ingeniería No Lineal

- **A-1 (Adaptador Universal)**: el patrón cubre múltiples cortes (créditos, crash, reboot, handoff modelos, end-of-day) con un solo mecanismo → cumple A-1.
- **A-3 (Event-Driven)**: cada checkpoint es un evento serializable que puede ser consumido asíncronamente por la próxima sesión.
- **C-3 Exocórtex Uni**: el checkpoint es exocórtex unidireccional — la próxima sesión LEE pero no muta el checkpoint original (mantiene auditoría histórica).
- **G-1 Debugging de Generadores**: si el checkpoint dice "X funciona" y la próxima sesión encuentra que NO, **NO confiar ciegamente** en el checkpoint — validar empíricamente antes de proceder.
- **G-2 Gobernanza Día 0**: arrancar el patrón YA, no esperar a la primera pérdida de trabajo.

---

## Limitaciones conocidas

1. **No reemplaza commits git**. Los checkpoints son estado conversacional + mental + decisiones pendientes. **Todos los cambios de código deben commitearse igual** — el checkpoint solo agrega context que git no captura.
2. **No es backup de archivos**. Si modificás archivos sin commitear y la PC se rompe físicamente, el checkpoint no los salva. Usar git stash o WIP commits para eso.
3. **Confiabilidad depende de disciplina humano + agente**. Si el agente olvida invocar `/checkpoint` automático, el sistema falla silenciosamente. Configurar hooks `Stop` en `settings.json` para forzar `/checkpoint` antes de cerrar sesión es upgrade futuro recomendado.
