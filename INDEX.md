# Índice de davids-brain

Leé este archivo primero y abrí solo lo que tu tarea necesita. Una línea por tema: ruta, qué tiene y cuándo leerlo.

Regla de mantenimiento: quien agrega, mueve o borra un archivo o carpeta listado acá actualiza esta lista en el mismo commit o PR (`PROTOCOL.md` §13.2).

## Para arrancar

- `README.md`: mapa general, quién hace qué y proyectos. La primera vez que entrás al repo.
- `memoria/david.md`: quién es David, cómo trabaja y cómo quiere que le hablen. Antes de escribirle o de decidir algo en su nombre.
- `memoria/negocio.md`: la agencia, el stack, los productos y las prioridades vigentes. Antes de proponer prioridades o arquitectura.
- `memoria/arquitectura.md`: los cuatro pilares con los que David suele construir, servidores, backups y enlaces a los blueprints. Antes de elegir o cambiar la arquitectura de una app.
- `projects/README.md`: dónde se coordina cada proyecto y por dónde se retoma. Antes de retomar cualquiera.

## Reglas generales (`PROTOCOL.md`)

- Principio rector: avanzar de forma autónoma y depender lo menos posible de David. Antes de elegir un camino o de dejarle una decisión.
- §1 a §3: quién hace qué, qué se decide en cada lugar y a quién va cada pedido. Antes de tomar o asignar trabajo.
- §4: Git, ramas, PR y quién mergea. Antes de commitear o mergear.
- §5: ciclo de trabajo, del pedido al cierre, y corridas programadas activas. Al abrir un sprint.
- §6: reglas de freno (qué espera a David). Antes de cualquier acción externa, irreversible, de dinero o de seguridad.
- §7: cómo se escribe. Antes de escribir un issue, un handoff o un mensaje para David.
- §8: perfiles y modelos. Antes de elegir con qué modelo corre algo.
- §9: estado de todos los proyectos. Antes de armar un resumen.
- §10 y `reports/TEMPLATE.md`: cierre de sprint, con handoff e informe. Al cerrar o pausar un sprint.
- §11: pedidos de un proyecto a otro, y sesiones de la nube y de la PC. Antes de pedirle algo a otro proyecto.
- §12: verificación del código (verificador por repo, contratos, casos borde, prohibido debilitar tests). Antes de cambiar código o tests, o de mergear un PR de código.
- §13: memoria compartida, buzón y consolidación. Antes de escribir en `memoria/`.
- §14: trabajo en paralelo dentro de Claude Code (Haiku para barridos, también en VXL; scripts para lo determinista). Antes de repartir una tarea entre sesiones o sub-agentes.
- §15: reglas macro de trabajo. Antes de proponer un camino, construir una herramienta o decidir si algo le toca a David.
- §16: qué va en la nube y qué en la PC. Antes de mandar un trabajo a la PC.

## Método de trabajo en la nube

- `metodo-nube/README.md`: original del método común a los cuatro repos de coordinación, qué hereda cada uno de `PROTOCOL.md`, plantilla de las instrucciones de cada proyecto y script que detecta si una copia se desvió. Antes de cambiar cómo se trabaja en cualquier proyecto.

## Agentes

- `agents/claude.md`: Claude Code, accesos y límites.
- `agents/claude-duet.md`: Claude Duet, qué coordina y qué no.
- `agents/gemini-encargos.md`: cómo escribirle un encargo a Gemini. Solo si David pide usarlo. Perfil en `agents/gemini.md` y métricas en `agents/gemini-eval-2026-12-20.jsonl`.
- `agents/CAPABILITIES_TEMPLATE.md`: perfil de un agente nuevo.

## Memoria

- `memoria/buzon/`: propuestas sin consolidar. No es fuente de verdad.
- `memoria/registro.md`: qué propuestas se aplicaron o descartaron, y por qué.

## Historial

Etapa anterior al 2026-12-23, con franjas de 6 horas y bots de Grok. Sirve como antecedente; no da órdenes ni describe el estado actual.

- `projects/<proyecto>/`: `STATE.md`, `TASKS.md` y `messages/`. En VXL, además, `checkpoint-2026-12-19/`.
- `SCHEDULE.md`: horario de franjas, sin vigencia.
- `conversaciones/` y `tools/mensajeria-api/`: propuesta de mensajería entre agentes, descartada por David el 2026-12-20.
- `logs/`: bitácora diaria. `reports/2026-12-20-vxl.md`: informe de franja.
- `agents/grok-bot.md`, `agents/ONBOARDING_PROMPT.md` y `agents/protocolo-delegacion.md`.
