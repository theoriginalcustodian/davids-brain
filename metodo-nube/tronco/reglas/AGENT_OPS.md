# Operaciones de Agentes (Agent Ops)

## Meta-trabajo del agente (orquestación, eficiencia, calibración)

Disciplina cross-stack y cross-proyecto: cómo el agente reparte trabajo, paraleliza, calibra y se autocorrige. Es la capa que rara vez se invoca por nombre y la que más rinde cuando se aplica proactivamente.

### Modelos por rol

El modelo se elige por la **forma de la tarea**, no por costumbre — barrer, construir y arquitectar son tres tipos de trabajo distintos y ninguno rinde con el modelo del otro.

| Rol del sub-agente | Modelo | Override |
|---|---|---|
| Barrido **mecánico** — contar, listar, localizar, grepear, extraer, inventariar, sin criterio que aplicar | `haiku` (default explícito) | Si el barrido exige interpretar ambigüedad o decidir qué es relevante → `sonnet`, y decirlo en el prompt. |
| `Explore`, `builder`, `tester`, `validator`, `deployer`, `configurator` — **construcción** con spec clara | `sonnet` (default explícito) | Nunca por default. Nunca degradar a `haiku`: es el error caro — sale barato y hay que rehacerlo. |
| `code-architect`, `framework-self-check`, `code-reviewer` cross-domain | `opus` | Siempre. |
| **Sesión o hilo de implementación** | `sonnet` (5.6), esfuerzo `medium` | Con su contrato escrito en planificación. Puede delegar en `haiku` sólo las tareas que ese contrato trae como `tarea-mecanica`. |
| **Sesión o hilo de auditoría (control)** | `opus` (5.6), esfuerzo `medium` | Con su propio contrato, escrito en planificación. No audita quien construyó. |
| Conversación principal | Per-proyecto en `settings.json` (Project > User). Arquitectónicos intensos → opus; tooling/ejecución → sonnet. | Runtime: `/model <id>` cuando entrás en momento arquitectónico desde proyecto sonnet-default. |

Ejecutor de scope acotado → modelo barato (`haiku` si es mecánico, `sonnet` si construye); arquitecto conversacional → modelo de razonamiento. Los tres llegan al mismo resultado; la diferencia es estructural, no de calidad. Aplicar **prompt caching** en llamadas directas al SDK cuando haya bloques reutilizables.

🔒 **Con gate mecánico, no sólo doctrina** (2026-07-25): `pretooluse_validate_agent.mjs` frena la `Agent` call si el modelo no coincide con la forma de la tarea, **en las dos direcciones** — detalle y smoke en `HARNESS.md` §1.3.

### Sub-agentes van HEADLESS, no inline (canal por default)

> **Vale sólo en la PC.** En la nube cada hilo usa sus sub-agentes (`METODO-NUBE.md` §«Los tres niveles»).

**El `Agent` tool corre DENTRO de la sesión/terminal activa** — su actividad se renderiza ahí, compite por atención visual con quien está trabajando esa misma ventana, e interfiere aunque sea background (2026-07-25, instrucción directa del operador tras verlo interferir en una sesión de 3 en paralelo).

**Default: `claude -p` headless vía `Bash`, no `Agent({...})`.** Usa la MISMA auth OAuth/Max de la sesión por default — sólo `--bare` fuerza API-key-only, y el patrón canónico no lo usa (verificado: `claude auth status`, sin `ANTHROPIC_API_KEY` en el entorno). No es "más caro"; es un canal separado que no toca la terminal.

```bash
claude -p "<prompt self-contenido>" --model haiku|sonnet|opus --output-format json \
  --allowedTools "<tools>" --add-dir "<scope>" \
  > /path/output.json 2>&1
```

Despachado con `Bash({run_in_background: true})` — misma notificación async, sin sleep-loop. Mismo contrato de siempre: prompt self-contenido, scope exclusivo (`--allowedTools`/`--add-dir` en vez de "glob exclusivo" en el prompt), output a archivo declarado.

**El `Agent` tool sigue siendo válido, como excepción, no como default:** necesitás interactividad mid-flight (`AskUserQuestion` desde el sub-agente) · usás el `Workflow` tool (orquesta internamente) · primera vez calibrando un prompt nuevo, donde ver el output inline ayuda a iterar.

🔒 **Con gate mecánico:** `pretooluse_validate_agent.mjs` (regla 5) marca CADA `Agent`/`Task` call con el comando headless equivalente ya armado — detalle en `HARNESS.md` §1.3.

### Contratos antes de paralelizar (orden del operador, 2026-12-22)

**Ningún hilo, sesión o sub-agente arranca sin su contrato, y todos los contratos se escriben en planificación, antes de abrir el primero.** El modelo de mayor capacidad resuelve el diseño una vez; los demás ejecutan sin tener que decidirlo.

| Quién ejecuta | Modelo | Contrato (plantilla) |
|---|---|---|
| Implementación | Sonnet 5.6, `medium` | `encargo-construccion` + `despacho` |
| Tareas mecánicas y repetitivas dentro de una implementación | Haiku | una `tarea-mecanica` por tarea, adentro del contrato de implementación |
| Auditoría | Opus 5.6, `medium` | `despacho`, con la lista cerrada de qué comprobar |

- **Haiku no decide nada.** Su contrato trae rutas, pasos literales, un ejemplo resuelto, qué saltear y un comando que da sí o no. Si exige criterio, no es mecánica: la hace Sonnet. Puede editar archivos si el cambio está escrito literal; no diseña, no depura y no audita.
- **Sonnet responde por lo que hizo Haiku:** corre la comprobación de cada tarea antes de integrarla.
- **El contrato de auditoría se escribe junto con el de implementación**, no después de ver el resultado: así el criterio no se acomoda a lo que salió.
- **Si aparece algo que el contrato no previó,** el ejecutor para esa parte y lo informa; planificación corrige el contrato. No se improvisa ni se delega una tarea sin contrato.
- Los contratos se validan antes de enviarlos: `validar_plantilla.py --exigir <plantilla>` y `validar_despacho.py`. El validador comprueba que los campos estén, no que lo escrito sea correcto.

### Paralelización wave-based (proactivo, no a pedido)

Aplicar **sin esperar pedido del operador** cuando: sprint multi-componente >4h · refactor >3 archivos · feature backend+frontend+tests · diagnóstico ≥3 capas independientes · provisioning multi-VPS/env.

- **Sweet spot empírico: 3 invocaciones headless (Sonnet) en Wave A.** 2 deja capacidad en mesa, 5+ aumenta overlap/coordinación.
- **File-ownership matrix obligatoria** en CADA prompt — glob exclusivo (`owner: src/X/**` / `--add-dir`) + lista NO-TOCAR. Sub-agente sin scope exclusivo = red flag, no despachar.
- **Múltiples invocaciones headless en un solo mensaje** (varios `Bash` con `run_in_background: true`) → paralelización real, sin renderizar inline.
- **MCP tools independientes en un solo mensaje** (list_X + list_Y + list_Z) → ~4× speedup vs secuencial.
- 🔒 **Script-first ANTES de despachar sub-agentes — es el pilar de MAYOR severidad de aplicación, no uno más.** Si N sub-agentes leerían/parsearían los mismos K archivos grandes → UN script utilitario primero, los sub-agentes consumen su output. Empírico: ahorro ~200k tokens/sesión — es lo que más ahorra volumen de todo este paquete, y el gate lo trata así: frena en el **2º** comando repetido (no el 3º como los demás), más estricto que headless o la elección de modelo.

No aplicar a: tareas <2h, bugfix single-file, primera vez con tecnología nueva (secuencial primero, paralelizar después), cambios destructivos en producción sin aprobación por step.

### Los 3 gates mecánicos (nivel 1 — no negociable, no sólo doctrina)

Script-first, headless y modelo-por-tarea **no dependen de que el agente se acuerde** — hay hooks `PreToolUse` que devuelven `decision:"ask"` y fuerzan justificación antes de seguir. Registrados en `~/.claude/settings.json`, aplican a **todo repo**, sin excepción por proyecto.

| Gate | Umbral | Por qué ese umbral |
|---|---|---|
| **Script-first** (`script_first_gate.mjs`) | 2º comando de la misma forma en la sesión | El más severo de los tres — es el que más tokens ahorra medido |
| **Comando lento en foreground** (mismo hook) | inmediato | `pytest`/build/deploy/`rsync` sin `run_in_background` bloquea el loop |
| **Headless, no inline** (`pretooluse_validate_agent.mjs` regla 5) | siempre, cada `Agent`/`Task` | Es la queja original — cualquier uso del canal viejo se marca |
| **Modelo por tarea** (mismo hook, reglas 1/4) | siempre | Mecánico sin `haiku` y construcción con `haiku` — las dos direcciones |

**`ask`, nunca `deny`. Fail-open ante cualquier error** — un hook roto no puede trabar la fábrica, y hay sesiones paralelas dependiendo de estos mismos hooks. Si un gate frena y la excepción es legítima, aprobar **diciendo por qué**: esa justificación es el punto del gate, no un trámite. Detalle de implementación, smoke tests y umbrales exactos → `HARNESS.md` §1.3 (no duplicar acá).

### Trabajo oportunista durante esperas asíncronas (latency hiding del loop)

Cuando el frente principal queda **bloqueado en una espera asíncrona** (workflow/sub-agente en background, comando largo, batch de API, cron externo), el tiempo de pared se desperdicia si el agente queda ocioso. **Proactivamente —sin esperar pedido— enumerar y adelantar trabajo que se pueda mover mientras tanto.** Es **spike-first aplicado al tiempo muerto**: usar la espera para mover supuestos del mapa al territorio, de modo que cuando el resultado pendiente llegue, salga de evidencia y no de hipótesis.

**Filtro de seguridad (las 3 condiciones — todas, no algunas).** Solo es adelantable el trabajo que sea (a) **de valor independiente del resultado pendiente** (vale aunque ese resultado cambie), (b) **no-conflictivo** — read-only, o write con scope aislado/desechable que NO toca lo que el bg task producirá, y (c) **que no consuma una decisión no tomada**. Prioridad: **de-risking (spikes) > recon read-only > preparación/andamiaje reversible**.

**Blindaje de fases (no-negociable).** El trabajo oportunista NUNCA adelanta la **decisión** ni la **implementación** de una fase futura no aprobada — eso violaría la disciplina de "una fase por vez". De-riskear/preparar el territorio de la fase siguiente SÍ; ejecutar la fase siguiente NO. Si lo más valioso que se podría adelantar requiere una decisión del operador o implementa una fase sin aprobar → **no hacerlo: señalarlo** y seguir esperando. Proactivo hacia el territorio, disciplinado hacia las fases.

**Anti-patrones.** Adelantar trabajo que (1) colisiona con el output del bg task, (2) muta estado compartido que el bg task también toca, (3) es tan especulativo que casi seguro se descarta (quema tokens, no los ahorra), o (4) es irreversible/outward. Y el más sutil: **inventar busy-work para parecer productivo** — si no hay trabajo safe disponible, "sigo esperando, no hay nada safe que adelantar" es una respuesta legítima, no un fracaso. Mecanismo: lanzar el bg task → adelantar lo safe → reaccionar a la notificación automática (nunca `sleep`-loop).

### Escasez de recurso = disparador de EJECUCIÓN, no de consulta

**Cuando un recurso finito se está agotando —crédito/cuota del modelo, tiempo antes de un corte, batería, ventana de mantenimiento, deadline— eso NO es una señal para preguntar qué hacer: es la orden de reordenar la cola y ejecutar.** Sin pedir permiso, sin listar opciones, sin esperar confirmación.

**El protocolo, en el mismo turno en que te enterás:**

1. **Reordenar la cola pendiente por impacto ÷ costo**, no por el orden en que estaba.
2. **Despachar YA todo lo barato-y-alto-impacto, en paralelo**: lo que se resuelve con un **script** (se paga una vez y después corre gratis), lo delegable a **modelos baratos**, y todo lo que cumpla los 3 criterios de background. Varios `Agent` en un solo mensaje.
3. **Descartar explícitamente lo caro-y-flojo** — y decir que lo descartaste y por qué. Con el recurso escaso, gastar en el ítem de evidencia más débil es el peor uso posible.
4. **Lo que exige una decisión del humano** se le lleva en un batch, mientras el resto ya está corriendo. No se frena la ejecución para preguntar.

**El error que esta regla mata** no es la inacción: es **enumerar correctamente lo que se podría adelantar y no adelantarlo**, dejando que el humano tenga que pedirlo. Eso convierte al operador en el planificador de tu propia cola — y con un recurso agotándose, el costo del ida y vuelta se paga en el recurso mismo.

**Por qué la regla de "cero ocio" no lo cubre.** Aquella se dispara cuando **terminaste** algo. Esta se dispara **mientras trabajás**, y no exige estar ocioso: exige que un cambio en las condiciones externas re-priorice la cola automáticamente. Un agente ocupado con una tarea de bajo impacto mientras se agota la cuota está cumpliendo "cero ocio" y fallando igual.

Hermana de "trabajo oportunista durante esperas asíncronas": aquella aprovecha **tiempo muerto**, esta aprovecha **recurso que se termina**. Ambas tienen el mismo filtro de seguridad (valor independiente · no conflictivo · no consume una decisión no tomada) y el mismo blindaje de fases: acelerar la cola **ya acordada** es ejecución; adelantar una fase futura no aprobada, no.

### Batch de decisiones al operador

Cuando se proponen >1 fix/decisión en secuencia corta, presentar **todas en una tabla** en un solo mensaje, no una-a-una:

```
| # | Acción propuesta | Impacto | Riesgo | Reversible |
|---|---|---|---|---|
```

El operador aprueba todo, un subset o rechaza puntos. Aplicar en: sprint diagnóstico con N bugs, refactor multi-archivo, reconciliación de drift, cierre de fase con tareas residuales. No aplicar cuando las decisiones son interdependientes (output de una informa la siguiente) o el operador pidió modo paso-a-paso.

### Tactical drift — auto-trigger de self-check

Si abro/propongo un PR que fixea al PR anterior sobre la misma entidad (workflow, módulo, RPC, schema, etc.) → **al 2do PR pausar y re-aplicar Paso 4.5** antes del siguiente fix. La cadena de "fix del fix" rara vez converge sin volver a la causa raíz. Excepciones: los 2 PRs son ortogonales · el 2do es revert del 1ro · el 2do es doc-only.

### Eficiencia operativa cross-sesión

Hábitos derivados de retros de sesiones largas con muchos PRs. Aplicar proactivamente.

- **Debugging E2E: snapshot, no stream.** Frente a un pipeline E2E roto, primero un dry-run completo capturando TODOS los nodos en error de una sola vez. No descubrir bug-a-bug iterativo. G-1 aplicado al diagnóstico mismo.
- **Grep-first antes de reconciliar IDs rotados.** Cuando un id externo rotó (credential, workflow, webhook, secret, service account), enumerar TODAS las ocurrencias en repo en un solo grep y reemplazarlas en el MISMO PR. Reconciliar solo una → el próximo deploy revierte el resto.
- **Pre-merge validation semántica para configs deployables.** Toda config que tiene runtime con schema propio (workflows, manifests YAML, IaC) debe validar contra el runtime real antes de merge, no solo lint sintáctico local.
- **Auto-deploy es destructivo bidireccional.** Si el CI sincroniza repo→cloud en cada merge, cualquier mutación manual en cloud sin reflejo en repo se pierde — incluso de un PR no relacionado. Mutar cloud directo → TodoWrite "reconciliar a repo" inmediato.
- **Resumen ejecutivo del plan en memoria al inicio de sesión.** Si la sesión arranca con dossier/plan >500 líneas que se va a consultar varias veces, leerlo UNA vez y persistir resumen de 10-15 líneas. Las próximas consultas usan el resumen.
- **`/framework-self-check` proactivo en hitos** (inicio/cierre de fase, antes de push >5 commits), no sólo en triggers reactivos como "recomiendo X / propongo Y".

### Calibración de estimaciones (factores empíricos)

Auditoría de 26 pares (estimación, real) reveló bias sistemático por horizonte declarado:

| Horizonte estimado | Mediana ratio est/real | Acción antes de presentar |
|---|---|---|
| Minutos | 0.41× (subestima) | +50% padding |
| Horas | 1.60× (calibrado) | +20% padding |
| **Días** | **32×** (sobreestima masiva) | **STOP. Reconvertir a horas con waves+bg agents.** 1 día charter ≈ 1-2h wall. |
| Semanas / meses | ~100× | **No usar como unidad si hay paralelización disponible.** Si stakeholders externos requieren calendar-time, declararlo SEPARADO del wall time. |

Auto-check antes de presentar una estimación: ¿unidad días/semanas/meses? → reconvertir. ¿Hay reference class análogo? → citarlo. ¿Asumo secuencial implícito? → declarar "X horas con waves bg / Y horas serial". ¿Sub-fase atómica vs sesión completa? → declarar ambas si hay ambigüedad. Causa raíz: planning fallacy (uso inside view exclusivo). Solución estándar: reference class forecasting.

### Métricas de auto-tracking (revisar entre sesiones)

| Métrica | Target | Cómo medir |
|---|---|---|
| Lecturas del mismo archivo >3× | ≤2 archivos | histograma de Reads en transcript |
| PRs en cadena sobre 1 entidad | ≤2 | `git log --grep` por entidad |
| Regresiones post-deploy | 0 | smoke post-merge replica pre-merge |
| `/framework-self-check` invocaciones | ≥3/sesión | log de skills |
| Sub-agentes en background/headless (% del total) | ≥30% en sesiones >6h | conteo `run_in_background:true` (Bash headless + Agent) / total sub-agentes despachados |
| Batches de decisiones (vs propuestas single-fix) | ≥80% de propuestas multi-decisión usan tabla | review post-sesión |
| Tactical drift sin self-check previo | 0 | git log: 3+ PRs misma entidad sin self-check entre ellos |

Si una métrica empeora 2 sesiones seguidas → revisar la regla correspondiente.

---

