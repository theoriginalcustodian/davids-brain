---
description: Meta-skill invocable POR EL AGENTE (no por el humano) antes de presentar cualquier propuesta arquitectónica al operador. Aplica las 5 preguntas del Paso 4.5 del framework Ingeniería No Lineal a la propuesta del propio agente, produciendo Plan v1 (pragmático) + Plan v2 (no-lineal) + recomendación.
argument-hint: "<descripción-breve-de-la-propuesta>"
allowed-tools: Read, Grep
---

# /framework-self-check — Meta-validación del agente

Meta-validación de las propuestas arquitectónicas del propio agente antes de presentarlas al operador.

---

## Cuándo invocar este skill (triggers)

Invocar `/framework-self-check` antes de presentar una propuesta que cambie la arquitectura o un contrato compartido:

1. Crear un ADR o cambiar la decisión de uno existente.
2. Crear una skill o cambiar lo que hace.
3. Agregar una función a una biblioteca compartida.
4. Proponer una decisión estructural: dependencia nueva, cambio de contrato, patrón nuevo, migración o cambio de infraestructura.

Decir «recomiendo X» sobre un detalle táctico no lo activa.

**NO invocar para:**
- Cambios triviales (rename, typo fix, formato)
- Issues del backlog, si el proyecto tiene su propio flujo con Paso 4.5
- Commits de docs puros sin decisión estructural (actualizar KANBAN, logs, memoria)
- Respuestas conversacionales no arquitectónicas (explicar, resumir, analizar)

---

## Los 5 pasos obligatorios

### Paso 0 — Identificar la propuesta

Formular en **1 línea** qué voy a proponer al operador. Si no puedo formular en 1 línea, la propuesta es demasiado vaga — expandir.

Ejemplos:
- "Crear biblioteca `lib/guardrails_shared.js` con 2 funciones validadas empíricamente"
- "Migrar labels del YAML de `layer-*` a `capa-*` porque no existen en el repo"
- "Agregar al skill `/checkpoint` un paso de verificación ejecutable antes de guardar"

### Paso 1 — Aplicar las 5 preguntas del framework

**Pregunta 1 (A-1) — ¿Esta propuesta se replicará en N casos futuros similares?**

Señales SÍ:
- El problema aparece en 2+ agentes/componentes del sistema
- Hay cadenas IF/switch sobre valores discretos que podrían ser tabla
- La lógica es "para cada X, hacer Y según tipo" — candidato a Adaptador Universal
- Existen hermanos en backlog con misma estructura pero valor diferente

Si SÍ → **reformular como tabla declarativa / biblioteca compartida / config externa**.

**Pregunta 2 (V-EXT) — ¿Toca API externa cuya spec no verifiqué oficialmente?**

Señales SÍ:
- La propuesta diseña payload para servicio externo (Zep, Supabase, AFIP, Claude API, OpenAI, GitHub API)
- Asumo que un endpoint acepta cierto formato sin haber leído sus docs
- Copio estructura de otro archivo interno sin cruzar con spec oficial

Si SÍ → **validar spec oficial ANTES de presentar**. Leer docs (MCP docs-search o fetch manual).

**Pregunta 3 (Manifiesto) — ¿Introduce hardcoding de valores, IDs o umbrales?**

Señales SÍ:
- URLs, tokens, IDs, credenciales hardcodeados
- `setTimeout(..., N)` con N constante
- Lógica "si X entonces hardcodear Y"
- Valores que pueden cambiar (umbrales, límites, formatos de fecha, versiones)

Si SÍ → **externalizar a configuración** (`sistema_config`, `.env`, tabla de parámetros, biblioteca).

**Pregunta 4 (V-INT) — ¿Asume arquitectura interna que existe?**

Señales SÍ:
- La propuesta menciona primitivas concurrentes (retry-loop, cache, mutex, queue) sin verificar
- Describe comportamiento runtime específico sin verificar que ese componente existe
- Depende de "callers/consumidores" sin listar cuáles son
- El plan asume estructura de código sin haberla leído

Si SÍ → **explorar el código/AST ANTES de proponer**. `grep`, `n8n_get_workflow`, leer el JSON local.

**Pregunta 5 (V-RES) — ¿Depende de IDs/recursos externos cuya fuente de verdad es infraestructura live?**

Señales SÍ:
- La propuesta hardcodea workflow ID, credential ID, project ID, graph ID
- Asume que una tabla/columna/endpoint existe con nombre específico
- Referencia un recurso externo sin validar contra live
- Extrae IDs de snapshots/backups locales

Si SÍ → **validar contra MCP live antes de hardcodear**. Nunca extraer IDs de snapshots.

### Paso 2 — Diagnóstico y bifurcación

**Si TODAS las 5 respuestas son NO** → proceder a presentar la propuesta directamente al operador. Documentar en el mensaje: "framework-self-check: 5 preguntas NO, propuesta pragmática aprobada".

**Si 1+ respuestas son SÍ** → formular Plan v1 + Plan v2 + recomendación antes de presentar.

### Paso 3 — Formular Plan v1 / Plan v2

**Plan v1 (lineal/pragmático):** la propuesta original. Lo que hubiera dicho sin self-check. Declarar explícitamente por qué es lineal.

**Plan v2 (no-lineal):** reformular aplicando el patrón del framework que correspondía:
- Si respondió SÍ a P1 → tabla declarativa / biblioteca compartida
- Si respondió SÍ a P2 → validar spec primero, luego diseñar payload
- Si respondió SÍ a P3 → externalizar a configuración
- Si respondió SÍ a P4 → explorar código primero, luego proponer
- Si respondió SÍ a P5 → validar contra live primero

**Recomendación:** cuál de los dos y por qué. Honesto sobre trade-offs:
- Plan v1 tiene trade-off de no escalar / tener deuda futura
- Plan v2 tiene trade-off de mayor costo upfront / complejidad inicial

### Paso 4 — Presentar al operador (formato estándar)

```markdown
🔬 **Framework self-check activado** — [descripción de propuesta en 1 línea]

**Preguntas del framework aplicadas a mi propuesta:**
- A-1 (replicable): [SÍ/NO] — [razón breve]
- V-EXT (API externa): [SÍ/NO] — [razón breve]
- Hardcoding: [SÍ/NO] — [razón breve]
- V-INT (arquitectura asumida): [SÍ/NO] — [razón breve]
- V-RES (recursos externos): [SÍ/NO] — [razón breve]

**Plan v1 (pragmático):**
[propuesta original]

**Plan v2 (no-lineal):**
[propuesta reformulada aplicando el patrón X]

**Trade-off:**
- v1: [pro] / [contra]
- v2: [pro] / [contra]

**Mi recomendación:** Plan v[X] porque [razón estructural desde framework].

¿Qué preferís?
```

**Si 0 preguntas SÍ** → formato simplificado:

```markdown
🔬 Framework self-check: 5 preguntas NO. Propongo directo:

[propuesta sin bifurcación]
```

---

## Cómo usarlo bien

Corré el chequeo antes de escribir la propuesta: hecho después, solo justifica lo ya decidido. Contestá cada pregunta con su motivo, porque cinco «NO» sin razón no filtran nada. Mostrale siempre el resultado al operador, también cuando las cinco dan NO («framework-self-check: NO × 5»), para que quede registro. En cambios triviales no lo uses: gasta tokens sin cambiar ninguna decisión.
