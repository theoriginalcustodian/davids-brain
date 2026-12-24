# /ejecutar-con-eficiencia — Paquete operativo eficiencia multi-agente (referencia completa)

## Overview

Composición de 5 técnicas + anti-patterns para ejecución ultra-eficiente cuando el trabajo NO es trivial. Reduce wall time **50-88%** en sprints comparables y ahorra **~200k tokens/sesión** vs ejecución naive. Validado empíricamente en sprints ARCA (V1 Rothoblaas, Sprint Audit V18.0, Wave Post-Fase 0, Sprint Frontend UX) y en retros sesión >10h.

Composición INL: **A-2 Constraint-Driven** (cada pilar es constraint duro) + **C-2 Offloading Cognitivo** (sub-agentes/scripts hacen el trabajo masivo, parent decide) + **G-1 Debugging de Generadores** (snapshot completo vs iterativo).

Esta skill **NO duplica** los pattern docs existentes — los referencia. Cuando se invoca, leer en paralelo a este protocolo:
- `~/.claude/parallel_sprint_methodology.md` — 14 reglas universales + Wave-Based detallado
- `~/.claude/CLAUDE.md` §"⚡ Paralelización de Sprints" — frases trigger + tools tabla
- `~/.claude/CLAUDE.md` §"🔍 Eficiencia operativa universal" — 9 reglas (snapshot, grep-first, bg agents, batch decisiones, etc.)

## Quick Reference — los 5 pilares + el canal (Pilar 0)

| # | Técnica | Trigger | Acción canónica |
|---|---|---|---|
| 0 | **Headless, no inline** | CUALQUIER sub-agente (reemplaza el canal de 1-5, no compite con ellos) | `Bash` + `claude -p` en vez de `Agent(...)`. 🔒 **con gate** |
| 1 | **Script-first** | N sub-agentes / tool calls parsearían los MISMOS archivos | 1 script utilitario PRIMERO, sub-agentes consumen su output |
| 2 | **Sub-agentes en background** | Tarea cumple LOS 3 criterios (≥3 min + no bloqueante + scoped) | `claude -p` headless en `Bash({run_in_background: true})` + output file declarado |
| 3 | **Paralelización wave** | Sprint cumple "Aplicar SÍ" | 3 invocaciones headless en UN solo mensaje + file-ownership matrix exclusiva |
| 4 | **MCP concurrent** | ≥2 ops MCP independientes | Single message con todas las calls (~4× speedup) |
| 5 | **Modelo por forma de tarea** | barrido mecánico → `haiku` · construcción con spec → `sonnet` · arquitectura → `opus` | 🔒 **con gate**: `pretooluse_validate_agent.mjs` frena las dos direcciones (mecánico sin haiku · construcción con haiku) |

## Pilar 0 — Headless (`claude -p`), no inline (`Agent`)

> **Vale sólo en la PC.** En la nube cada hilo usa sus sub-agentes (`METODO-NUBE.md` §«Los tres niveles»).

> Instrucción directa del operador, 2026-07-25: *«los subagentes toman control de la sesión y
> empiezan a escribir en la terminal esta… para todo lo que sea sub agentes usaremos headless, no
> inline.»* El `Agent` tool corre DENTRO de esta sesión y su actividad se renderiza en la misma
> terminal que el operador mira/usa — interfiere aunque sea background. `claude -p` corre como
> **proceso separado**, headless de verdad.
>
> **No es "más caro" — verificado, no asumido:** `claude auth status` de esta sesión da
> `authMethod: claude.ai, subscriptionType: max`, sin `ANTHROPIC_API_KEY` en el entorno. `claude -p`
> usa **la misma auth OAuth/Max por default** — sólo `--bare` fuerza API-key-only (confirmado en
> `claude --help`: *"OAuth and keychain are never read"* únicamente con `--bare`). El comando de
> abajo no lo usa. Detalle y la corrección de un error previo mío en
> `memoria/subagentes-van-headless-no-inline-en-la-terminal.md`.

**Reemplazo canónico** de todo `Agent({...})`:

```bash
claude -p "<prompt self-contenido, igual que le darías a un Agent>" \
  --model haiku \                            # haiku|sonnet|opus — Pilar 5 decide cuál
  --output-format json \                     # parseable; --json-schema si necesitás schema forzado
  --allowedTools "Read,Grep,Glob" \          # el equivalente headless del glob exclusivo
  --add-dir "<scope>" \
  > /path/al/output.json 2>&1
```

Despachado vía `Bash({..., run_in_background: true})` — misma notificación async que un `Agent` bg,
sin sleep-loop, sin renderizar inline. El resto del contrato NO cambia: prompt self-contenido (no
hereda contexto del parent), scope exclusivo (ahora vía `--allowedTools`/`--add-dir` en vez de
"glob exclusivo" en el prompt), output a archivo declarado.

**Cuándo el `Agent` tool sigue siendo válido** (excepción, no default): necesitás interactividad
mid-flight (`AskUserQuestion` desde el sub-agente) · el `Workflow` tool (que orquesta sub-agentes
internamente) · primera vez calibrando un prompt nuevo, donde ver el output inline ayuda a iterar
rápido antes de fijarlo. Fuera de esos casos, headless es el default — no una opción entre otras.

🔒 **Gate:** `pretooluse_validate_agent.mjs` (regla 5) marca CADA `Agent`/`Task` call con `ask`,
sugiriendo el comando headless equivalente. Es recordatorio forzado, no bloqueo — aprobar con
justificación cuando el caso sea de los tres de arriba.

## Pilar 1 — Script-first (ahorra ~200k tokens/sesión)

Si N sub-agentes (o N tool calls del parent) leerían/parsearían los MISMOS K archivos grandes → escribir UN script utilitario PRIMERO que produzca output consumible. Los sub-agentes consumen el output, NO el contexto crudo.

**Tipos de script frecuentes:**

| Tipo | Cuándo | Output típico |
|---|---|---|
| `extract` | Sacar campos de N JSONs/payloads | CSV / JSON normalizado |
| `parse` | Normalizar logs / outputs heterogéneos | tabla estructurada |
| `validate` | Chequear N migrations / configs contra schema | report `[pass\|fail\|warning]` |
| `generate` | Boilerplate de N entities / files | árbol de archivos generados |
| `audit` | Snapshot estado real de cloud/DB/repo | manifest consumible |

**Anti-pattern:** despachar 3 sub-agentes Sonnet en paralelo que CADA UNO lee los mismos 24k LOC de catálogo. Costo: 72k LOC re-leídos × token = ~200k tokens desperdiciados por sesión. Empírico V1 Rothoblaas validó este ahorro.

**Pasos:**
1. Antes de despachar la wave, identificar archivos grandes compartidos.
2. Escribir script Python/Node en `_scripts_v5_cibernetica/` (o equivalente del proyecto) que produzca output JSON/CSV.
3. Validar script con un dry-run small.
4. Prompts de sub-agentes referencian el output file, NO los archivos crudos.

## Pilar 2 — Sub-agentes en background (target ≥30% en sesiones >6h)

Despachar **headless** (Pilar 0: `Bash` + `claude -p` con `run_in_background: true`, NO `Agent({...})`)
SOLO si la tarea cumple **LOS 3 criterios** (todos deben cumplirse):

1. **Tiempo proyectado > 3 minutos** — research masivo, validation cross-stack, scripts largos, análisis de logs voluminosos. <3 min va foreground (overhead notification > beneficio).
2. **Output NO bloquea decisión inmediata del parent** — parent tiene OTRO frente para avanzar mientras espera. Si el resultado es input crítico de la próxima acción → foreground.
3. **Acción read-only o write-scoped con glob exclusivo** — el sub-agente NO debe poder pisar trabajo concurrente del parent o de otros sub-agentes.

**Patrón canónico "background-wave":**

```
1. Identificar N tareas independientes que cumplen los 3 criterios.
2. Despachar las N en UN solo mensaje con run_in_background:true cada una.
   - Cada sub-agente: glob exclusivo + output file declarado + tools acotados + model:sonnet explícito.
3. Continuar con trabajo del parent (otro frente, otra wave preparatoria, scripts utilitarios).
4. Al recibir notification de cada bg agent → leer su output file.
5. BARRIER explícito: esperar TODAS las notifications antes de wave siguiente.
6. Integrar resultados en wave de coordinación.
```

**Canales de coordinación:**
- **Filesystem como bus** — cada bg agent escribe a path declarado (ej. `/tmp/wave-A-out/agent-X.md` o `memory/sub-agente-X-result.md`).
- **TodoWrite con prefijo `[BG-AGENT-X]`** — tracking visible al operador del estado de cada bg task.
- **`Monitor` tool** — si el bg agent emite eventos custom durante run largo.

**NO usar bg cuando:** sub-agente <3 min · parent NO tiene trabajo independiente (sería sleep disfrazado) · acción afecta estado global compartido (commits, deploys, push) · primera vez usando un tipo de sub-agente (foreground primero para calibrar) · operador necesita validar paso-a-paso.

## Pilar 3 — Paralelización wave (sweet spot empírico: 3 sub-agentes Sonnet)

Múltiples `Agent` calls en **single message** → paralelización automática. **2 sub-agentes es sub-óptimo** (deja tools/tiempo en mesa); **5+ aumenta riesgo de overlap/coordinación**. Validado empíricamente en V1 + V1.5.1 + V1.5.2b Rothoblaas y Wave Post-Fase 0 ARCA.

**File-ownership matrix obligatoria** en CADA prompt de sub-agente:

```
owner: src/feature_A/**
NO-TOCAR: src/feature_B/**, tests/**, docs/**
output_file: /tmp/wave-X-out/agent-A.md
model: sonnet
tools_allowed: [Read, Grep, Glob, Edit, Write]
tools_denied: [Bash, gh, git_push]
```

**Estructura Wave-Based típica:**

```
Pre-prep (en sesión actual)
  → samples, specs, credentials, scripts utilitarios
  
Wave A (setup paralelo — 3 Sonnet)
  → Agent_A: discovery feature_A
  → Agent_B: discovery feature_B
  → Agent_C: discovery feature_C
  
Barrier A — integrar 3 outputs
  
Wave B (impl paralela — 2-3 Sonnet bg)
  → Agent_D: implementar feature_A (run_in_background)
  → Agent_E: implementar feature_B (run_in_background)
  
Barrier B — esperar bg + integrar
  
Wave C (tests E2E)
  
Wave D (cierre paralelo: docs + memoria + snapshot + checkpoint)
```

**Detalle completo:** `~/.claude/parallel_sprint_methodology.md`.

## Pilar 4 — MCP tools concurrent (~4× speedup)

Operaciones MCP independientes (mismo o distintos providers) → **SINGLE message** con todas las calls.

**Ejemplos canónicos:**

| Provider | Ops paralelas en single message |
|---|---|
| Hetzner | `list_servers + list_locations + list_ssh_keys + list_snapshots + list_volumes` |
| Supabase | `list_tables + get_advisors + execute_sql(query_A) + execute_sql(query_B)` |
| n8n | `n8n_get_workflow + n8n_list_executions + n8n_validate_workflow` |
| Multi-provider | Hetzner `list_servers` + Supabase `list_tables` + n8n `n8n_list_workflows` |

**Anti-pattern:** esperar respuesta de op 1 antes de disparar op 2 cuando son independientes → ~4× tiempo perdido + cache MCP no warm.

## Pilar 5 — El modelo se elige por la TAREA: haiku barre, sonnet construye, opus arquitectura

> 🔒 **Los tres niveles están cableados en hooks** (2026-07-24) — ya no dependen de que me acuerde.
> `pretooluse_validate_agent.mjs` frena la `Agent` call (decision `ask`) si el modelo no coincide
> con la forma de la tarea, en las **dos** direcciones. Ver §"Gates mecánicos" al final.

**`model: "haiku"` — trabajo MECÁNICO, sin criterio.** Es el default de todo lo que sea barrer, no
razonar: contar, listar, enumerar, localizar, grepear, inventariar, extraer, verificar-si-existe,
recopilar. Haiku es peor razonando, **no leyendo** — y en estas tareas no hay nada que razonar, así
que pagar Sonnet es tirar plata y tiempo. Regla de bolsillo: *si el resultado se puede verificar sin
opinar, va con haiku.*

**Cuándo NO degradar a haiku, aunque parezca barrido:** cuando el barrido exige **criterio** —
decidir qué es relevante, interpretar ambigüedad, resolver contradicciones entre fuentes. Ahí es
sonnet, y conviene decirlo en el prompt para que el gate no insista.

**Haiku también puede editar, sólo con contrato `tarea-mecanica`** (2026-12-22): cambio repetitivo, escrito literal en planificación, con ejemplo resuelto y comprobación. Ver `AGENT_OPS.md` §«Contratos antes de paralelizar».

**`model: "sonnet"` — construcción con spec clara.** El default de estos `subagent_type` (ahorro
empírico 64% vs Opus, sin degradación):
- `builder` — implementación de specs concretas
- `Explore` — grep + read + reporte estructurado
- `tester` — ejecución pytest + análisis errores
- `validator` — validación schema/configuración
- `deployer` — operaciones SSH/Docker/migrations mecánicas
- `configurator` — generar configs YAML/.env

**Mantener `model: "opus"` (override explícito) solo cuando:**
- `code-architect` (feature-dev) — diseño cross-cutting
- `framework-self-check` — auto-validación INL (5 preguntas Paso 4.5)
- `code-reviewer` cuando la review cruza dominios (security + perf + UX + correctness)
- Sub-agente que necesita conectar memoria + ADRs + código + spec externa simultáneamente

**Override de emergencia:** si Sonnet entrega resultado deficiente con specs claros (poco común) → reinvocar mismo prompt con `model: "opus"` per-call. La regla es default, no obligación.

**⚠️ El error caro es el espejo, no el gasto.** Pagar Sonnet por un conteo cuesta unos centavos de
más. Mandar Haiku a implementar, diseñar, debuggear o auditar **sale barato y hay que rehacerlo** —
más el tiempo de descubrir que estaba mal. El gate frena las dos direcciones justamente por eso: la
asimetría de costo no está en el modelo, está en el retrabajo.

## Gates mecánicos — esto ya NO es un recordatorio

Hasta 2026-07-24 los pilares 1 y 5 vivían sólo como texto inyectado por `efficiency_checklist.mjs`:
enganche **nivel 2 (contextual)**, que protege del olvido pero no de la racionalización. Ahora hay
enganche **nivel 1 (mecánico)** — hooks `PreToolUse` que devuelven `decision: "ask"` y obligan a
justificar antes de seguir:

| Hook | Qué frena | Umbral |
|---|---|---|
| `script_first_gate.mjs` | 3er comando de la **misma forma** en la sesión (normaliza los argumentos: 5 greps sobre la misma carpeta = 1 shape) | 3 · allowlist `git status`/`gh pr`/`ls` |
| `script_first_gate.mjs` | Comando **lento en foreground** (`pytest`, builds, `eas build`, `rsync`, `deploy.sh`, `docker build`, `expo`) sin `run_in_background: true` | inmediato |
| `pretooluse_validate_agent.mjs` | Tarea **mecánica** despachada sin `model: "haiku"` · y su espejo: **construcción** degradada a haiku | inmediato |
| `read_repeat_blocker.mjs` | 3ª lectura del **mismo archivo** >10KB | 3 · allowlist CLAUDE.md/MEMORY.md/README.md |

Los cuatro son **`ask`, nunca `deny`**, y **fail-open** ante cualquier error: hay tres sesiones
paralelas sobre este harness y un hook roto las trabaría a todas. Si un gate te frena y la
excepción es legítima, aprobá **diciendo por qué** — esa justificación es el punto del gate.

## Anti-patterns prohibidos (red flags — STOP si detectás)

| Red flag | Acción correctiva |
|---|---|
| `sleep N; check; sleep N; check` esperando bg agent / long-running cmd | Reemplazar con notification automática o `ScheduleWakeup` |
| Sub-agente sin glob exclusivo / file-ownership matrix en su prompt | Agregar `owner:` + `NO-TOCAR:` antes de despachar |
| Despliegue/deploy sin script idempotente (`scripts/deploy-*.{sh,mjs}`) | Escribir script idempotente PRIMERO (stop+rm+run con nombre fijo) |
| `Agent` sub-agente sin `model` explícito (en los 6 tipos default) | `haiku` si es barrido mecánico, `sonnet` si construye |
| Barrido mecánico (contar / listar / localizar / grepear) despachado con sonnet u opus | Bajar a `model: "haiku"` — no hay nada que razonar |
| Construcción / diseño / debug / auditoría despachado con haiku | Subir a `sonnet`. **Es el error caro**: sale barato y hay que rehacerlo |
| 3er comando de la misma forma en la sesión (N greps sobre el mismo scope) | STOP. UN script que haga las N pasadas de una (Pilar 1) |
| Comando lento (`pytest`, build, deploy, `rsync`) en foreground | `run_in_background: true` + seguir con otro frente |
| ≥2 MCP calls independientes en mensajes separados | Reagrupar en single message |
| N sub-agentes paralelos van a leer los mismos K archivos grandes | STOP. Escribir script utilitario primero (Pilar 1) |
| Sub-agente bg <3 min de trabajo proyectado | Pasar a foreground |
| Sub-agente bg con acceso a `git push` / `gh pr merge` / deploys productivos | Restringir tools del subagent — bg agents NO deben mutar estado global |
| 2 bg agents escribiendo al MISMO archivo | Glob exclusivos. Verificar con `git diff --check` antes de commit |
| Llevar ≥2 PRs encadenados sobre la misma entidad sin self-check entre ellos | Invocar `/framework-self-check` ANTES del 3er PR (threshold tactical drift) |

## Composición con otras skills globales

| Skill | Cuándo invocar dentro del flujo |
|---|---|
| `/framework-self-check` | Proactivo al INICIO Y al CIERRE de cada wave (no esperar trigger arquitectónico) |
| `/checkpoint` | Tras cada wave en sprints multi-componente · antes de pausar · antes de `/programa-job` |
| `/resume-work` | Al inicio de sesión si hay checkpoint reciente (<48h) |
| `/n8n-preflight` | Antes de invocar workflow n8n nuevo o no probado >1 semana dentro de una wave |
| `/programa-job` | Para continuar trabajo en background diferido (cronjob post-créditos) |
| `/audit-claude-md` | Si una wave introduce drift en CLAUDE.md global o de proyecto |

## Protocolo de ejecución (cuando se invoca esta skill)

### Paso 1 — Clasificar la tarea (silencio interno, no enumerar al operador)

Tipo: `trivial | research | impl-single-file | impl-multi-archivo | sprint-multi-componente`. Si NO cumple "Aplicar SÍ" → abortar esta skill y ejecutar directo.

### Paso 2 — Identificar archivos grandes compartidos

¿N sub-agentes leerían los MISMOS K archivos? → **Pilar 1: Script-first**. Escribir script utilitario PRIMERO.

### Paso 3 — Analizar dependency graph real

Listar tareas independientes vs encadenadas. Las independientes van paralelas (Pilar 3). Las encadenadas van secuenciales con barriers explícitos.

### Paso 4 — Identificar candidatos a background (3 criterios)

Para cada sub-agente proyectado, evaluar los 3 criterios del Pilar 2. Marcar bg candidates.

### Paso 5 — Identificar batch MCP calls

¿Hay ≥2 ops MCP independientes en el flujo? → reagrupar a single message (Pilar 4).

### Paso 6 — Asignar models (sonnet vs opus)

Clasificar cada sub-agente por la **forma de su tarea**, no por su `subagent_type`:
**barrer/contar/localizar → `haiku`** · **construir con spec clara → `sonnet`** · **arquitectura /
cross-domain → `opus`** (los 4 casos enumerados). El gate `pretooluse_validate_agent.mjs` frena la
call si no coincide, en las dos direcciones.

### Paso 7 — Construir file-ownership matrix

Para cada sub-agente: `owner:` + `NO-TOCAR:` + `output_file:` + `tools_allowed/denied`. Verificar cero overlaps.

### Paso 8 — Proponer plan al operador (batch table)

Tabla concisa con waves + estimación wall time + ahorro vs secuencial. **Esperar autorización explícita** antes de dispatchar (operador puede preferir secuencial para supervisar paso-a-paso).

### Paso 9 — Despachar Wave A en single message + monitorear

Múltiples `Agent` calls en UN solo mensaje. TodoWrite con `[BG-AGENT-X]` para tracking visible.

### Paso 10 — Barrier + Wave siguiente

Al recibir notifications de TODOS los bg agents → leer output files → integrar → wave siguiente. Si alguno falla silenciosamente (output vacío) → tratar como failure + retry foreground.

### Paso 11 — Wave D (cierre)

Docs + memoria + snapshot + `/checkpoint` proactivo + `/framework-self-check` post-fase.

## Anti-patterns canónicos del operador (NUNCA hacer)

❌ Stream secuencial cuando ≥3 sub-agentes podrían ir paralelos en single message.
❌ `Read` 3+ veces del mismo archivo ≥10KB en una sesión (hook PreToolUse blockea → escribir script-first).
❌ Sub-agente Sonnet sin glob exclusivo (hook PreToolUse blockea decision:"ask").
❌ Commit Conventional con uppercase (hook PreToolUse blockea — `feat:` no `Feat:`).
❌ Workflow n8n con anti-patterns P-1..P-8 sin pre-flight (hook PreToolUse blockea + invocar `/n8n-preflight`).
❌ Migration Supabase sin RLS / con Bug G6 trigger en tabla salida (hook PreToolUse blockea).
❌ Sub-agentes que descubren bugs bug-en-bug iterativo en vez de E2E dry-run snapshot inicial (regla #1 eficiencia operativa universal).
❌ Tactical drift — ≥2 PRs encadenados sobre misma entidad sin `/framework-self-check` entre ellos (threshold reducido 3→2 PRs tras retro 2026-05-12).

## Métricas de adopción (tracking sesión-a-sesión)

| Métrica | Target | Cómo medir |
|---|---|---|
| % sub-agentes bg / total sub-agentes | ≥30% en sesiones >6h | conteo `run_in_background:true` / total Agent calls |
| Lecturas del mismo file >3× | ≤2 archivos por sesión | hook PreToolUse logs |
| Sub-agentes paralelos en sprints | ≥1 batch de 3 Sonnet por sprint multi-componente | conteo Agent calls en single message |
| Batches de decisiones (tabla vs single-fix) | ≥80% de propuestas multi-decisión | manual review post-sesión |
| Tactical drift (PRs encadenados sin self-check) | 0 PRs de "fix del fix" sin self-check previo | git log inspection |
| MCP calls concurrent vs serial | ≥80% de ops MCP independientes en single message | manual review post-sesión |

Si una métrica empeora 2 sesiones seguidas → revisar la regla correspondiente, posible refinement necesario.

## Ejemplos de uso

| Frase del operador | Skill auto-invocada | Acción |
|---|---|---|
| "implementá refactor masivo del módulo X" | ✅ sí | Clasificar multi-archivo → Pilar 1 (script) + Pilar 3 (3 Sonnet) |
| "paralelizá la audit de los 64 workflows cloud" | ✅ sí | Pilar 1 (audit script) + Pilar 3 (3 Sonnet por categoría) |
| "investigá la causa raíz del bug E2E en 3 capas" | ✅ sí | Pilar 1 (snapshot script) + Pilar 3 (3 Sonnet Explore una por capa) |
| "deployá el frontend a los 3 VPS" | ✅ sí | Pilar 1 (script idempotente) + Pilar 2 (bg per VPS) |
| "implementá ultra-eficiente el sprint X" | ✅ sí | Full protocolo waves A→D |
| "corregí el typo en línea 47" | ❌ no | Single-file edit mecánico — Edit directo |
| "explicame qué hace este workflow" | ❌ no | Pregunta conceptual — respuesta directa |
| "spike rápido con esta lib nueva" | ❌ no | Spike primera vez con tech — secuencial para calibrar |

## Si el operador dice "secuencial" / "supervisame" / "paso a paso"

Respetar — NO insistir en paralelización. Ejecutar secuencial con TodoWrite visible. La paralelización es default proactivo, no obligación absoluta. Casos legítimos donde secuencial es preferible: cambios destructivos en producción · primera vez con tech nueva · operador quiere ver cada output antes de avanzar.
