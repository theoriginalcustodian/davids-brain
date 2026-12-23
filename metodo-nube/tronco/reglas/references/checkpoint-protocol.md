# /checkpoint — Snapshot del estado actual (referencia completa)

## Protocolo de ejecución

### Paso 1 — Cargar pattern canónico

`Read C:\Users\Admin\.claude\pattern_checkpoint_resume.md` para la estructura actualizada + anti-patterns + composición INL.

### Paso 2 — Determinar scope + project_root

**Scope** (3-6 palabras lowercase-underscore):
- Si el operador lo declara explícito ("/checkpoint pre-corte créditos") → usarlo.
- Si no → derivarlo del trabajo actual (ej. wave activa, branch git, último PR, objetivo declarado).

**Project root**:
- Detectar via cwd actual: si está dentro de `c:/Proyectos/...` o `c:/Users/.../Documents/...` → ese es el root.
- Verificar que existe `<project_root>/memory/`. Si no existe pero el proyecto tiene auto-memory en `~/.claude/projects/<key>/memory/`, usar ese path.
- Fallback si no se identifica proyecto: `~/.claude/checkpoints/global/`.

### Paso 3 — Crear directorio si no existe

```powershell
New-Item -ItemType Directory -Force -Path "<project_root>/memory/checkpoints"
```

### Paso 4 — Construir el checkpoint usando la estructura canónica

Sections obligatorias (no omitir ninguna, aunque sea con "N/A"):

1. **🎯 Objetivo de la sesión / sprint** — 1-3 líneas
2. **✅ Hecho** — items cerrados con links a PR/commit/archivo
3. **🔄 En curso** — items a medio hacer con DETALLE del estado
4. **⏭️ Próximos pasos concretos** — acciones específicas numeradas (no "continuar el trabajo")
5. **⚠️ Bloqueos / decisiones pendientes del operador**
6. **📚 Contexto crítico para retomar** — archivos modificados sin commitear, branch, PRs/issues abiertos, sub-agents bg, cronjobs activos
7. **🧠 Modelo mental / supuestos** — qué asumimos pero no validamos
8. **📊 Estimación de progreso** — % avance + tiempo gastado + tiempo restante

### Paso 5 — Escribir el checkpoint

Path: `<project_root>/memory/checkpoints/checkpoint_<YYYY-MM-DD_HHMM>_<scope>.md`

Frontmatter:
```yaml
---
name: Checkpoint <scope> — <YYYY-MM-DD HH:MM>
description: Snapshot ejecutivo. Estado + próximos pasos + contexto crítico.
type: checkpoint
session_id: <claude_session_id si accesible, sino "unknown">
project_root: <absolute>
parent_checkpoint: <path al anterior si supersede, sino null>
---
```

### Paso 6 — Verificar el checkpoint anti-patterns

Antes de devolverle el control al operador, validar:
- ✅ "Próximos pasos" son acciones concretas (no "continuar")
- ✅ Sub-agents bg / cronjobs activos están listados con IDs
- ✅ Bloqueos del humano están explícitos
- ✅ Tamaño total <500 líneas — si más, dividir
- ✅ Archivos modificados sin commitear listados (correr `git status --short`)

### Paso 7 — Reportar al operador

Resumen ≤6 líneas:

```
✅ Checkpoint guardado: <path>
📋 Scope: <scope>
📊 Progreso: <X%> | <Nh gastado / Mh restante>
⏭️ Próximo paso top: <primer item de próximos pasos>
🚧 Bloqueos: <count> | Sub-agents bg activos: <count> | Cronjobs: <count>
🔄 Para retomar: invocar /resume-work en próxima sesión
```

### Paso 8 — Append breadcrumb `checkpoint` al log cross-sesión

Al final del flujo, appendear UN entry al breadcrumb log con `event_type: "checkpoint"` + `checkpoint_path` (path absoluto del MD recién escrito) + `next_intent` (primer item de "Próximos pasos") + `summary` 1-line. Ver `~/.claude/pattern_breadcrumb_log.md` §"A. APPEND entry" para comandos canónicos.

Crear `~/.claude/coordination/<slug>/` proactivamente si no existe. Si append falla → warning + continuar (el checkpoint MD ya está escrito, eso es lo crítico).

Esto deja huella estructurada para que `/resume-work` de la próxima sesión (propia o de otra) detecte automáticamente que hubo un checkpoint reciente cross-sesión.

## Comportamiento automático (sin /checkpoint explícito)

Aplicar **proactivamente** cuando detecto:

| Trigger | Acción |
|---|---|
| Wave terminada en sprint paralelizado | Auto-checkpoint con scope `wave_<X>_complete` |
| Hito mayor (PR mergeado, decisión INL aprobada) | Auto-checkpoint con scope del hito |
| Operador dice "pausemos" / "voy a parar" | Auto-checkpoint con scope `pause_<motivo>` |
| Operador reporta `/usage` con saldo bajo | Auto-checkpoint con scope `low_credits_<timestamp>` + ofrecer programar /programa-job para retomar |
| Antes de programar /programa-job de continuación | Auto-checkpoint OBLIGATORIO con scope `pre_scheduled_resume` |
| Sub-agente bg que generó output significativo completó | Auto-checkpoint con scope `bg_agent_<id>_complete` |

En todos los casos automáticos: **avisar al operador** que escribí el checkpoint (línea breve), no preguntar permiso. Si el operador prefiere no, lo dice y lo borro.

## Composición con `/framework-self-check`

Si el checkpoint registra una decisión arquitectónica tomada en la sesión (nueva skill, ADR, biblioteca), el checkpoint debe declararla en sección "Hecho" + linkear al ADR. NO es lugar para PROPONER decisiones — esas pasan por `/framework-self-check` ANTES de checkpointear.

## Anti-patterns

❌ Checkpoint con próximos pasos vagos ("continuar trabajo").
❌ Saltar sections del template "porque no aplica" — poner "N/A" explícito.
❌ Olvidar correr `git status` antes del checkpoint (archivos sin commitear es info crítica).
❌ Múltiples checkpoints en 10 min sin progress real entre medio.
❌ Mezclar varios scopes en un checkpoint (ej. wave-A + decisión arquitectónica). Uno por concern.
