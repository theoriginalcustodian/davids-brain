# Índice de davids-brain

Leé este archivo primero y abrí solo lo que tu tarea necesita. Una línea por tema: ruta, qué tiene y cuándo leerlo.

Regla de mantenimiento: quien agrega, mueve o borra un archivo o carpeta listado acá actualiza esta lista en el mismo commit o PR (PROTOCOL §13.2).

## Para arrancar

- `INDEX.md`: este índice. Siempre primero.
- `memoria/david.md`: quién es David, cómo trabaja y cómo quiere que le hablen. Antes de escribirle o de decidir algo en su nombre.
- `memoria/negocio.md`: la agencia, el stack, los productos y las prioridades vigentes. Antes de proponer prioridades o arquitectura.
- `README.md`: mapa general, pilares y proyectos. La primera vez que entrás al repo.

## Reglas

- `PROTOCOL.md` Principio rector: los proyectos avanzan de forma autónoma y dependen lo menos posible del trabajo de David. Antes de elegir un camino o de dejarle una decisión a David.
- `PROTOCOL.md` §1-3: pilares, roles y matriz de delegación. Antes de tomar o asignar una tarea.
- `PROTOCOL.md` §4: Git, ramas, quién mergea qué. Antes de commitear o mergear.
- `PROTOCOL.md` §5 y `SCHEDULE.md`: cadencia de cada franja y horarios. Al abrir o cerrar una franja.
- `PROTOCOL.md` §6: reglas de freno (qué espera a David). Antes de cualquier acción externa, irreversible, de dinero o de seguridad.
- `PROTOCOL.md` §7: formato de mensajes y reglas de redacción. Antes de escribir un mensaje, issue o handoff.
- `PROTOCOL.md` §10 y `reports/TEMPLATE.md`: informe de cierre de franja. Al cerrar una franja.
- `PROTOCOL.md` §11: pedidos entre agentes por issues, y aviso de Claude en el PR #8 para despertar a Coordinador. Antes de pedirle algo a otro agente o de responderle.
- `PROTOCOL.md` §12: verificación del código (verificador por repo, contratos, casos borde, prohibido debilitar tests). Antes de cambiar código o tests, o de mergear un PR de código.
- `PROTOCOL.md` §13: memoria compartida, buzón de memoria y consolidación. Antes de escribir en `memoria/`.
- `PROTOCOL.md` §14: trabajo en paralelo dentro de Claude Code (coordinadora Opus, hasta 3 implementadoras Sonnet en worktrees, Haiku para barridos, auditor sin contexto, forks de sesión base). Antes de repartir una tarea entre sesiones o subagentes de Claude Code.

## Método de trabajo en la nube

- `metodo-nube/README.md`: versión maestra del método común a los cuatro repos de coordinación, plantilla de las instrucciones de cada proyecto y script que detecta si una copia se desvió. Antes de cambiar cómo se trabaja en cualquier proyecto.

## Agentes

- `agents/claude.md`: Claude Code (pilar de código), accesos y límites.
- `agents/claude-duet.md`: Claude Duet, frontera con Grok.
- `agents/grok-bot.md`: `Coordinador` y bots de proyecto.
- `agents/gemini.md`: Gemini vía `agy`, brazo de soporte que ejecuta tareas ya diseñadas.
- `agents/protocolo-delegacion.md`: cómo reparte trabajo Claude entre subagentes (hasta 4), workers (hasta 3) y Gemini (lo dispara Grok), y cómo se verifica. Antes de lanzar o asignar agentes, o de auditar una entrega.
- `agents/gemini-encargos.md`: cómo encargarle trabajos a Gemini (rol de brazo de soporte, modelo por defecto, qué incluye cada encargo). Antes de diseñar o disparar una tarea para Gemini. Métricas de la evaluación en `agents/gemini-eval-2026-12-20.jsonl`.
- `agents/CAPABILITIES_TEMPLATE.md` y `agents/ONBOARDING_PROMPT.md`: alta de un agente nuevo.

## Proyectos

Cada carpeta tiene `STATE.md` (estado vigente), `TASKS.md` (pendientes) y `messages/` (briefs, updates y handoffs, un archivo por mensaje). Para retomar un proyecto, leé primero `projects/README.md` y después su último informe en `reports/`.

- `projects/README.md`: dónde se coordina hoy cada proyecto, por dónde retomar y cómo se trabaja en la nube. Antes de retomar cualquiera.
- `projects/vxl/`: VXL, franja 00:00-06:00 ART. `checkpoint-2026-12-19/README.md` es el handoff completo del sprint MVP (entorno, comandos, decisiones).
- `projects/copiloto-emprendedor/`: Copiloto Emprendedor, franja 06:00-12:00 ART.
- `projects/documed/`: DocuMed, franja 12:00-18:00 ART. Datos clínicos: Ley 25.326, nunca en este repo.
- `projects/alquimistas-del-exito/`: Alquimistas del Éxito, franja 18:00-24:00 ART.

## Historial

- `reports/`: un informe de cierre por franja (`YYYY-MM-DD-<proyecto>.md`). El más nuevo de cada proyecto manda.
- `logs/`: bitácora diaria corta y rollup de las 23:55 ART.
- `memoria/buzon/`: propuestas de memoria sin consolidar. No es fuente de verdad.
- `memoria/registro.md`: qué propuestas del buzón se consolidaron o descartaron, y por qué.
