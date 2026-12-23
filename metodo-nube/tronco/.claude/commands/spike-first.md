---
name: spike-first
description: Valida supuestos críticos con un spike mínimo y desechable antes de diseñar o implementar. Usar cuando un diseño, una integración, un refactor o una migración depende de algo no verificado contra el sistema real (API externa, schema de DB, comportamiento de una lib o del código actual, performance, salida de un LLM con prompt nuevo), o cuando el operador pide validar o probar antes de codear. NO usar para cambios mecánicos, si los supuestos ya se validaron hace poco, o si el spike cuesta más que la implementación.
---

# /spike-first — Validar supuestos críticos antes de diseñar/implementar

## Overview

Anti-pattern que esta skill ataca: **leer specs/docs → diseñar plan completo → codear N archivos → ejecutar → descubrir que un supuesto crítico era falso → re-trabajo masivo + tactical drift.**

Solución canónica industria: **spike-first** (también conocido como *tracer bullet* — Pragmatic Programmer; *walking skeleton* — Cockburn; *PoC mínimo*). Antes de diseñar la solución full, construir el experimento mínimo desechable que valida el supuesto más riesgoso. Si pasa → seguir diseño; si falla → re-diseñar antes de gastar horas.

Composición INL: **A-2 Constraint-Driven** (supuestos no validados = constraints duros disfrazados) + **G-1 Debugging de Generadores** (el generador "diseño" se valida empíricamente antes de su output) + **V-EXT/V-RES** del Paso 4.5 (extiende validación a riesgo no-arquitectónico).

## Cuándo aplicar (decisión rápida)

| Aplicar SÍ | Aplicar NO |
|---|---|
| Integración con API externa NO validada empíricamente en sesión reciente | Fix trivial / typo / rename |
| Schema/data shape asumido pero NO verificado contra DB real | Edit single-file mecánico (formato, doc) |
| Refactor que asume comportamiento ACTUAL del código sin haberlo confirmado | Spike ya hecho recientemente — reusar resultado |
| Cambio prompt LLM con schema/format nuevo | Comportamiento 100% documentado en CLAUDE.md + validado <1 semana |
| Implementación que depende de capacidad de lib/framework no testeada | Spike sería más caro que la implementación misma (raro — re-evaluar) |
| Wave de sub-agentes donde se asume formato de output que aún no se vio | |
| Migración asumiendo que pattern existente cubre todos los casos | |
| Performance/latencia crítica con stack nuevo | |
| Comportamiento componente legacy que se va a tocar | |

**Test rápido:** ¿Si este supuesto resultara FALSO, cuántas horas de re-trabajo costaría? Si >30 min → spike obligatorio. Si <30 min → spike opcional (riesgo bajo, costo bajo de error).

## Tipos de spike (con tiempo típico)

| Tipo | Pregunta empírica que responde | Tiempo target | Ejemplo |
|---|---|---|---|
| **API contract** | ¿La API responde con el schema/format/error codes que asumo? | 5-15 min | `curl POST /endpoint` con payload real + inspeccionar response |
| **Data shape** | ¿Esta query/tabla devuelve los campos/tipos que asumo? | 5-10 min | `psql SELECT * FROM tabla LIMIT 1` o `mcp__supabase__execute_sql` |
| **Integration** | ¿Estos 2 componentes hablan correctamente end-to-end? | 15-30 min | Trigger 1 evento real → inspeccionar logs/output siguiente componente |
| **Perf** | ¿Esto cumple latencia/throughput target? | 15-60 min | Loop N invocaciones + medir p50/p95 |
| **Capability** | ¿Esta lib/framework soporta el caso de uso específico? | 10-30 min | Mini-app de 30 LOC que ejecuta el caso |
| **Behavior** | ¿El componente actual hace lo que asumo (pre-refactor)? | 5-15 min | Ejercitar componente con input controlado + observar output |
| **Prompt LLM** | ¿El prompt nuevo produce output con el schema/calidad esperada? | 5-15 min | Script `test-prompt-X.mjs` que compara A vs B con dato real |

## Protocolo de ejecución (cuando se invoca esta skill)

### Paso 1 — Identificar supuestos del diseño (silencio interno)

Listar mentalmente qué cosas el diseño/implementación propuesta **asume** sin haber verificado en esta sesión:
- Comportamiento de APIs externas
- Estructura de datos en DB/colas/payloads
- Capacidades de libs/frameworks
- Comportamiento actual de código a refactorizar
- Output esperado de prompts LLM
- Performance/latencia
- Compatibilidad entre versiones

### Paso 2 — Priorizar por riesgo

Para cada supuesto, evaluar: ¿si fuera FALSO, cuánto re-trabajo costaría? Ordenar por costo descendente. El supuesto #1 es el target del spike.

**Regla del 80/20:** muchas veces UN supuesto domina el riesgo total. Spike a ese; el resto se valida en implementación normal.

### Paso 3 — Formular como pregunta empírica respondible

❌ Mal: "espero que la API funcione" — vago, no testable.
✅ Bien: "¿`POST https://api.afip.gob.ar/auth` con `{cert, key, service: 'wsfe', env: 'prod'}` retorna `200 OK` con body `{token, sign, expiration}` en <5s?"

La pregunta debe ser **binaria** (pasa/falla) y **observable** (output verificable).

### Paso 4 — Diseñar spike MÍNIMO desechable

Constraints del spike:
- **Throwaway** — código NO productivo. Si sobrevive más allá del spike → o se descarta o se promueve explícitamente con tests + review.
- **Mínimo** — solo el código necesario para responder la pregunta. NO error handling, NO logging estructurado, NO retry, NO config.
- **Ambiente real** — NUNCA spike contra mocks. Si la API es testing/staging, OK; si solo prod, validar con scope mínimo (1 request).
- **Time-boxed** — set timer mental. Si supera 2× el tiempo target del tipo de spike → abortar + reevaluar (probablemente el supuesto es más complejo de lo proyectado, lo cual ya es un hallazgo valioso).

Formato común: script standalone `/tmp/spike-<topic>.{mjs,py,sh}` o nodo n8n manual o consulta SQL ad-hoc.

### Paso 5 — Ejecutar + observar output crudo

NO interpretar antes de ver. Capturar:
- Exit code / HTTP status / error message literal
- Body de respuesta completo (no truncado)
- Tiempo de ejecución
- Side effects observables (logs, rows insertadas, archivos creados)

### Paso 6 — Decisión

Tres outcomes posibles:

| Outcome | Acción |
|---|---|
| ✅ **Supuesto confirmado** | Documentar resultado breve (1-3 líneas) + continuar con diseño/implementación full |
| ❌ **Supuesto refutado** | STOP. Re-diseño obligatorio. NO codear sobre supuesto falso. Documentar qué se descubrió + iterar pregunta |
| ⚠️ **Resultado ambiguo** | Spike adicional o V-EXT contra fuentes oficiales (docs / Stack Overflow / Google Groups del SDK). NO codear hasta clarificar |

### Paso 7 — Reportar al operador (formato corto)

Tabla concisa ANTES de continuar con implementación:

| Campo | Valor |
|---|---|
| Supuesto testeado | `<frase>` |
| Spike ejecutado | `<comando/script>` |
| Outcome | ✅ confirmado / ❌ refutado / ⚠️ ambiguo |
| Evidencia | `<response body / exit code / row count>` |
| Tiempo gastado | `<min>` |
| Decisión | continuar diseño / re-diseño / spike adicional |

## Anti-patterns prohibidos (red flags — STOP si detectás)

| Red flag | Acción correctiva |
|---|---|
| Diseñar/codear N archivos ANTES de validar supuesto crítico | STOP. Abortar diseño actual. Spike primero. |
| Spike contra mock en vez de ambiente real | Re-ejecutar contra ambiente real (testing OK, mock NO) |
| Spike que se queda en el codebase sin promoción explícita | Eliminar (`/tmp/spike-*` o `git rm`) o promover formal con tests + review |
| N spikes simultáneos sin priorizar por riesgo | Identificar el supuesto #1 por costo de error. Spike a ese primero. |
| "Está obvio que funciona, no spike" | **Ese es el momento de mayor riesgo.** Lo obvio se rompe — siempre. 5 min de spike valida lo obvio. |
| Spike >2× el tiempo target del tipo | Abortar + reportar. El supuesto es más complejo de lo proyectado — re-evaluar arquitectura. |
| Plan completo escrito + recién después recordarse de validar | Orden invertido. Plan se escribe DESPUÉS del spike, no antes. |
| Confiar en memoria de sesión anterior >1 semana sobre comportamiento API/DB | Re-validar con spike fresco. APIs cambian, DBs migran, prompts derivan. |
| Implementar fix sobre bug sin spike de causa raíz (G-1 INL) | Spike de 5 whys + diagnóstico antes del fix |

## Composición con otras skills

| Skill | Relación |
|---|---|
| `superpowers:brainstorming` | Spike ANTES del brainstorm si el brainstorm asume capacidades técnicas no validadas. Si no hay supuestos riesgosos → brainstorm puede ir primero. |
| `superpowers:writing-plans` | **Spike SIEMPRE antes** del plan formal. El plan se construye sobre supuestos validados, no sobre asunciones. |
| `superpowers:test-driven-development` | Distintos pero compatibles: TDD escribe test para guiar implementación; spike valida supuesto PRE-diseño. Spike es throwaway; test TDD queda en el repo. |
| `/framework-self-check` | V-EXT del Paso 4.5 INL = checkpoint spec API. Spike-first ejecuta ese check empíricamente. Compose: `/framework-self-check` antes de propuesta arquitectónica → spike-first antes de implementación. |
| `/ejecutar-con-eficiencia` | Si el sprint tiene supuestos críticos NO validados → `/spike-first` se invoca ANTES de Wave A. Spike pasa → Wave A; falla → re-diseño antes de despachar sub-agentes. |
| `/n8n-preflight` | Compose: spike de API externa (AfipSDK / Supabase) ANTES del preflight checklist del workflow. |

## Ejemplos canónicos de uso

| Frase del operador / contexto | Spike apropiado | Tiempo |
|---|---|---|
| "Implementá integración con AfipSDK para `/sire-ws`" | API contract: `curl POST /sire-ws/auth` con payload real + verificar response schema | 10 min |
| "Refactorizá UTIL-03 para soportar tabla nueva X" | Behavior: invocar UTIL-03 actual con input de tabla X + observar dónde falla exactamente | 10 min |
| "Migrá workflow Y a Temporal activities" | Capability: 1 activity stub que invoca el primer step del workflow Y end-to-end | 30 min |
| "Diseñá feature para parsear payloads CSV cliente Z" | Data shape: leer 1 CSV real cliente Z + dumpear shape/encoding/separator | 5 min |
| "Implementá nuevo prompt AGT-01 para query fiscal" | Prompt LLM: `test-prompt-agt01-v2.mjs` compara prompt actual vs nuevo con 3 queries reales | 10 min |
| "Optimizá performance BOT-01 que tarda 30s" | Perf + Behavior: ejecutar BOT-01 con profiling + identificar nodo bottleneck | 30 min |
| "Construyamos onboarding self-host con n8n privado" | Integration: 1 request end-to-end (UI → API route → n8n privado → response) | 15 min |
| "Refactor masivo TS strict del módulo Cockpit" | Behavior: `tsc --noEmit` antes de tocar nada → output exacto de errores | 5 min |

## Si el operador dice "ya validé X" / "está testeado" / "no hace falta spike"

Confiar — el operador conoce su sistema. Saltarse el spike pero documentarlo brevemente:

```
Spike skipeado por: operador confirmó validación previa <fecha/sesión>.
Supuesto asumido: <frase>.
Riesgo aceptado: si falla, costo estimado <X horas>.
```

**Excepción:** si la implementación va a tocar producción crítica + el "ya validé" es >1 semana viejo → sugerir re-spike de 5 min como safety net. NO insistir si el operador rechaza.

## Frase canónica mental

**"Antes de diseñar la solución, ¿cuál es el supuesto que si fuera falso rompe todo el plan? Eso se valida primero, con el experimento más chico que responda binario sí/no."**

Esta frase se aplica mentalmente antes de TODA implementación no trivial. Si la respuesta es "ninguno, todos validados" → adelante. Si es "este X" → spike a X primero.
