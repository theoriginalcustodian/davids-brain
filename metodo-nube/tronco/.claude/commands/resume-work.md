---
name: resume-work
description: Retoma trabajo desde el último checkpoint guardado en memory/checkpoints/ del proyecto activo. Triggers - "/resume-work", "retomá el trabajo", "seguí donde quedamos", "continuá desde el checkpoint", "qué estábamos haciendo", "donde quedó X". También invocar AUTOMÁTICAMENTE al inicio de sesión cuando detecto un checkpoint <48h en el proyecto activo. Lee el pattern canónico de ~/.claude/pattern_checkpoint_resume.md.
---

# /resume-work — Retomar trabajo desde último checkpoint

> **En la nube:** los checkpoints van en la carpeta que dice `PROYECTO.md` §11. El protocolo está en
> `reglas/references/checkpoint-protocol.md` y `reglas/pattern_checkpoint_resume.md`. El registro entre sesiones de la PC
> (`breadcrumbs`) no existe: ese paso se saltea. Lo que pida `gh pr` o `gh issue` se hace con `gh api` (`BUZON.md`).
>
> **Primero el sprint, después el checkpoint:** se empieza por el issue de retomada y el último archivo de `sprints/`
> (`METODO-NUBE.md` §«Cierre de sprint»). El checkpoint sólo suma lo de una sesión que quedó a medias.

## Protocolo de ejecución

### Paso 1 — Cargar pattern canónico

`Read C:\Users\Admin\.claude\pattern_checkpoint_resume.md` (anti-patterns, estructura esperada).

### Paso 2 — Detectar proyecto activo + path checkpoints

- cwd actual → `<project_root>`
- Path checkpoints: `<project_root>/memory/checkpoints/`
- Si NO existe ese directorio → fallback `~/.claude/checkpoints/global/`
- Si TAMPOCO existe → reportar al operador: "no encontré checkpoints en el proyecto activo, ¿arrancamos desde cero o querés buscar en otro path?"

### Paso 2.5 — Leer breadcrumbs cross-sesión recientes ANTES de elegir checkpoint

`Read C:\Users\Admin\.claude\pattern_breadcrumb_log.md` para el formato del log.

Leer las últimas entries (filtro 6h, max 100) del breadcrumb log cross-sesión:

```bash
LOG="$HOME/.claude/coordination/<slug>/breadcrumbs.jsonl"
[ -f "$LOG" ] && tail -100 "$LOG" | jq -c "select(.timestamp >= \"$(date -u -d '6 hours ago' +%Y-%m-%dT%H:%M:%SZ)\")"
```

Si hay entries de OTRAS sesiones (`session_id` ≠ el tuyo, si lo conocés) → reportar al operador ANTES de seleccionar checkpoint:

```
🍞 Mientras estuviste pausado, otras sesiones reportaron:

| Timestamp | Session | Event | Branch | Summary |
|---|---|---|---|---|
| 14:30 | xyz789 | audit | feat/other-feature | 0 alertas |
| 16:45 | xyz789 | checkpoint | feat/other-feature | Wave A complete, pausa |
| 17:50 | mno456 | resume | feat/other-feature | Retomó checkpoint Wave A |

⚠️ Considerar: cambios cross-sesión pueden haber modificado el contexto del checkpoint que vas a retomar (V-RES extra obligatorio si edad >6h Y hay entries cross-sesión).
```

Si log vacío o solo entries propias → seguir normal sin reportar.

### Paso 3 — Descubrir checkpoints disponibles

```bash
ls -t <checkpoints_path>/checkpoint_*.md 2>/dev/null
```

Ordenar por timestamp del filename (lexicográfico equivale a cronológico por convention `YYYY-MM-DD_HHMM`).

### Paso 4 — Seleccionar checkpoint a retomar

- **Default**: el más reciente.
- **Si el operador menciona un scope específico** ("retomá el de DT-22"): grep por scope en filenames + tomar el más reciente que matchee.
- **Si hay multiple recents con scopes distintos**: presentar tabla al operador para elegir.

### Paso 5 — Leer + parsear el checkpoint

`Read` el archivo completo. Validar:
- ¿Tiene frontmatter válido?
- ¿Tiene todas las sections obligatorias?
- ¿Edad del checkpoint (now - timestamp)?

Si el checkpoint tiene **>48h de antigüedad**: aplicar **V-RES obligatorio** antes de proceder (paso 6).

### Paso 6 — V-RES si checkpoint >48h

Validar empíricamente que el estado del repo/cloud no cambió desde el checkpoint:
- `git log --oneline -10 <branch>` para ver commits posteriores al checkpoint.
- `git status --short` para ver archivos modificados.
- Si el checkpoint listaba sub-agents bg o cronjobs activos → verificar si todavía están corriendo o ya completaron (`CronList`, ver outputs en `memory/cronjob-results/`).
- Si el checkpoint mencionaba PRs abiertos → verificar status actual con `gh pr view`.

Reportar al operador cualquier divergencia entre checkpoint y realidad ANTES de proceder.

### Paso 7 — Reportar al operador

Tabla resumen breve:

```
📋 Checkpoint detectado: <path>
📅 Fecha: <YYYY-MM-DD HH:MM> (<edad: Xh ago>)
🎯 Scope: <scope>
📊 Progreso al checkpoint: <X%>

✅ Hecho hasta ese punto:
- <bullet 1>
- <bullet 2>

🔄 Estaba en curso:
- <bullet>

⏭️ Próximos pasos según checkpoint:
1. <step 1>
2. <step 2>
3. <step 3>

⚠️ Bloqueos pendientes del operador:
- <bloqueo si aplica>

🔍 V-RES (si checkpoint >48h):
- Git: <commits posteriores>
- Sub-agents bg: <status>
- Cronjobs: <activos>
- Divergencias: <si las hay>
```

### Paso 8 — Arrancar o confirmar según el riesgo

- Si el operador ya pidió seguir y el primer paso es de rutina y reversible: presentar el resumen y arrancar.
- Si la skill se activó sola al inicio de sesión, hay divergencias con el checkpoint o hay varios checkpoints posibles: presentar el resumen y preguntar por dónde seguir.
- Antes de un paso destructivo, irreversible, hacia afuera o sobre estado compartido (borrar, push, merge, deploy, migración, producción, mensajes a terceros): pedir confirmación de esa acción y ese destino.

Con el OK, proceder con el primer paso, recordando el contexto crítico del checkpoint.

Si el operador dice "no, hicimos X después" → integrar esa info + escribir un **nuevo checkpoint** con `parent_checkpoint` apuntando al actual + estado actualizado, ANTES de continuar trabajo.

### Paso 9 — Append breadcrumb `resume` al log cross-sesión

Cuando se retoma el trabajo (con el OK del operador o al arrancar según el Paso 8), appendear UN entry al breadcrumb log con `event_type: "resume"` + `resumed_checkpoint_path` (path absoluto del checkpoint MD retomado) + `summary` 1-line + `next_intent` (primer paso que se va a ejecutar). Ver `~/.claude/pattern_breadcrumb_log.md` §"A. APPEND entry" para comandos canónicos.

Crear `~/.claude/coordination/<slug>/` proactivamente si no existe. Si append falla → warning + continuar (el resume conceptual ya está aprobado).

Esto deja huella para que otras sesiones cross-sesión sepan que retomaste ese checkpoint y qué scope vas a tocar.

## Comportamiento automático (sin /resume-work explícito)

Aplicar **proactivamente** al inicio de sesión cuando:

| Condición | Acción |
|---|---|
| MEMORY.md menciona checkpoints recientes | Invocar /resume-work automático y reportar al operador antes de tomar acción |
| El operador arranca con "hola, ¿en qué estábamos?" | Invocar /resume-work + reportar |
| Sesión arrancó por trigger de cronjob (prompt empieza con "Sos Claude Code retomando una tarea programada...") | Invocar /resume-work si el cronjob lo declara o si detecto checkpoint reciente del scope que el cronjob menciona |
| Operador dice "seguí donde quedamos" / "continuá X" | Invocar /resume-work con scope X si aplica |

## Composición con `/programa-job`

El cronjob programado para "retomar trabajo a hora X" típicamente arranca con un prompt que invoca `/resume-work` como su primer paso. Ver pattern doc sección "Composición con /programa-job".

## Anti-patterns

❌ Retomar trabajo SIN validar V-RES en checkpoints >48h.
❌ Confiar ciegamente en el checkpoint si dice "X funciona" — el repo puede haber cambiado.
❌ Ejecutar sin confirmación un paso destructivo, irreversible, hacia afuera o sobre estado compartido (borrar, push, merge, deploy, migración, producción, mensajes a terceros).
❌ Ignorar el `parent_checkpoint` field — si hay cadena, leer también los anteriores para entender contexto evolutivo.
❌ Re-arrancar fresh si hay checkpoint reciente sin avisar al operador ("encontré checkpoint del 2026-05-21 ¿lo descartamos o retomamos?").
❌ Iniciar el reporte con "Voy a..." o "Déjame leer..." — acción silenciosa + reporte final (regla de estilo del operador).

## Si NO hay checkpoint disponible

Reportar al operador honestamente:

```
🟡 No encontré checkpoints en <project_root>/memory/checkpoints/.
Esto puede ser porque:
- Es la primera sesión con este sistema instalado
- El proyecto activo no tiene auto-memory configurada
- Los checkpoints están en otra ubicación

¿Arrancamos fresh, o querés que busque en otro path?
```

NO inventar un estado. NO asumir que sabés qué estaba pasando.
