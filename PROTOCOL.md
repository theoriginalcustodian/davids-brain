# Protocolo operativo

Reglas de trabajo autónomo multiagente para David's Brain.

Zona horaria: `America/Buenos_Aires` (ART, UTC-3).

Idioma de mensajes y bitácoras: español claro. Los identificadores técnicos (`STATE.md`, `TASKS.md`, nombres de rama, frontmatter) se mantienen en inglés o en el formato definido acá.

## Principio rector

David's Brain existe para que los proyectos avancen de forma autónoma y dependan lo menos posible del trabajo de David. El objetivo es que el sistema recuerde el contexto, se mantenga, detecte sus fallos y deje cada entrega lista para que otro agente continúe sin preguntar. David decide solo lo que toca una regla de freno (§6). Ante dos caminos válidos, se elige el que deja menos trabajo futuro para David. Cuando un avance depende de David, el agente lo deja escrito como una decisión concreta, con opciones y recomendación, y sigue con lo demás.

## 1. Los 3 pilares

El ciclo usa tres pilares con frontera clara. Cada uno gasta cuota donde rinde al máximo. El objetivo es 1+1 = 200: cada pilar cubre lo que a los otros les sale caro.

### Pilar 1: Coordinación, estado y operaciones

Ecosistema Grok Bot.

- Sesión central: `Coordinador`. David renombró esta sesión desde Grok Bot.
- Un bot dedicado por proyecto: `VXL`, `Copiloto emprendedor`, `Gestión Documed`, `Alquimistas del Éxito`.

Este pilar actúa como project manager contextual y watchdog de:

- ramas, commits, PRs pendientes y CI
- tareas, bloqueos y horario
- conectores externos: Gmail, Drive, Calendar, Slack, Figma
- investigación web
- rollups diarios

Este pilar no quema su turno en implementación pesada multiarchivo. Esa carga pertenece a Claude Ultra. Tampoco absorbe dumps multimodales masivos. Esa carga pertenece a Gemini.

### Pilar 2: Ejecución, código, diseño y arquitectura

Claude Ultra (Claude Code), coordinado por Claude Duet.

- Diseño y decisiones de arquitectura, RFCs (decisión de David del 2026-12-20)
- Diseño de los encargos para Gemini: tareas puntuales ya especificadas (ver `agents/gemini-encargos.md`)
- Implementación pesada
- Refactor multiarchivo
- Debugging profundo
- Tests automatizados
- PRs técnicos directo en el codebase

Claude Ultra queda protegido de chatter de PM y de ingestas enormes de documentación que no es código. Su cuota va a entregar código sólido.

### Pilar 3: Soporte de ejecución de tareas diseñadas, contexto muy largo y análisis multimodal

Gemini.

Decisión de David del 2026-12-20 (12:11 ART): Gemini es un brazo de soporte que ejecuta tareas puntuales ya diseñadas o determinadas en el repo, con modelos chicos (por defecto `gemini-helium-low`). El trabajo complicado y el diseño, incluida la arquitectura, los RFCs, la estrategia de producto y el contenido, los hace Claude Code. Cómo encargarle trabajos: [agents/gemini-encargos.md](agents/gemini-encargos.md).

- Tareas puntuales ya diseñadas: extracción, clasificación, resúmenes, guías o tablas con formato fijo
- Excepción: leer contexto muy largo, incluida la síntesis de repos o documentos extensos cuando ya está definido qué extraer
- Excepción: análisis multimodal (video, audio, PDFs, capturas, diagramas)
- Flujos del ecosistema Google, a través de archivos que deja en disco el bot de proyecto

Gemini cubre lo que a los otros dos les sale caro o les consume demasiada cuota, ejecutando encargos ya diseñados.

### David Huck

- Aprueba o rechaza las acciones de freno humano.
- Resuelve prioridades cuando dos proyectos compiten por la misma decisión.
- Puede reasignar una franja o pausar el ciclo.

## 2. Jerarquía y roles

### `Coordinador` (sesión central)

- Orquesta el horario de 24 horas.
- Define prioridades cruzadas entre proyectos.
- Confirma que cada franja abrió y cerró.
- Publica el rollup diario a las 23:55 ART.
- Escala a David los bloqueos que requieren decisión humana.
- Interviene si una franja queda sin apertura, sin cierre o con colisión de archivos.
- Rutea cada tarea al pilar dueño según la matriz de la sección 3.

### Bots de proyecto

Cada bot de proyecto es coordinador de su franja:

| Bot | Proyecto | Franja |
| --- | --- | --- |
| `VXL` | VXL | 00:00 - 06:00 ART |
| `Copiloto emprendedor` | Copiloto Emprendedor | 06:00 - 12:00 ART |
| `Gestión Documed` | DocuMed | 12:00 - 18:00 ART |
| `Alquimistas del Éxito` | Alquimistas del Éxito | 18:00 - 24:00 ART |

El bot de proyecto:

- Abre la franja con un brief y asignaciones según la matriz.
- Hace seguimiento de estado, ramas, PRs y bloqueos.
- Revisa entregas y PRs.
- Actualiza `STATE.md` y `TASKS.md` al cierre.
- Escribe la sección de su franja en `logs/YYYY-MM-DD.md`.
- Escribe el informe de cierre de su franja y abre su PR (sección 10).
- Escala bloqueos humanos a David, con copia a `Coordinador`.
- Deriva implementación pesada, diseño y arquitectura a Claude Ultra y tareas puntuales ya diseñadas, contexto muy largo o multimodal a Gemini.

### Claude Ultra y Gemini

- Ejecutan solo tareas de su pilar dentro de la franja activa.
- Trabajan según su perfil verificado en `agents/claude.md` o `agents/gemini.md`.
- Dejan cada avance o handoff en un archivo de mensaje propio. Los pedidos y preguntas puntuales entre Grok y Claude van por issue (sección 11).
- Claude Ultra abre PRs técnicos en el repositorio del proyecto. Claude Ultra es Claude Code, y lo coordina Claude Duet (`agents/claude-duet.md`), único canal hacia sus sesiones en la nube o locales. Los bots de proyecto no le escriben directo a una sesión de Claude Code: publican un `type: brief` para `claude` en `projects/<proyecto>/messages/`, Claude Duet coordina la sesión, y Claude Code entrega un PR draft con la prueba declarada y un `type: handoff`.
- Gemini corre en la computadora en la nube compartida vía Antigravity CLI (`agy`). `Coordinador` y los bots de proyecto lo invocan directo con `agy -p` y pueden dejarle en disco archivos de conectores externos, porque `agy` no tiene conectores propios (ver `agents/gemini.md`).
- Gemini entrega el resultado de encargos puntuales ya diseñados, incluida la lectura de contexto muy largo o el análisis multimodal, en mensajes o PRs de documentación, con el formato que fija el encargo (decisión de David del 2026-12-20).
- **Cómo trabaja Claude Code dentro de un proyecto lo fija ese proyecto:** el método común (`metodo-nube/tronco/METODO-NUBE.md`, idéntico en los cuatro repos de coordinación) y su `PROYECTO.md` (roles, ramas, modelos, topes, pruebas y excepciones). Si este protocolo dice otra cosa sobre eso, mandan esos dos. David también puede abrir y dirigir ese trabajo directo desde el proyecto de Claude. Este protocolo manda en `davids-brain`, en las franjas y en los pedidos entre agentes.
- Cada sesión de Claude Code mergea sus propios PR en los repos de los cuatro proyectos, según la sección 4.4. Ni Claude Duet ni Gemini mergean ahí.
- Completan su perfil de capacidades en la primera corrida, usando `agents/CAPABILITIES_TEMPLATE.md`.
- Si reciben una tarea fuera de su pilar, la devuelven al bot de proyecto con `type: question` y el dueño correcto.
- Cierran su última corrida de cada franja con un mensaje `type: handoff` para el informe (sección 10.4).

## 3. Matriz de Delegación y Fronteras (1+1 = 200)

Usá esta tabla para asignar. El owner principal ejecuta. El apoyo entra solo si el brief lo pide. Quien figura en la última columna no toma esa tarea.

| Tipo de tarea | Owner principal | Apoyo opcional | Quién NO debe tocarlo |
| --- | --- | --- | --- |
| Arquitectura / RFCs / diseño de encargos | Claude Ultra (Claude Code), coordinado por Claude Duet | Gemini, solo para sintetizar contexto muy largo o material multimodal ya definido como insumo | `Coordinador` y bots de proyecto: registran la decisión, no diseñan el RFC |
| Análisis de repo completo o docs masivos | Gemini, con un encargo que ya define qué extraer | Bot de proyecto, para aportar `STATE.md`, PRs e issues puntuales | Claude Ultra: no gasta cuota en dumps masivos de contexto |
| Multimodalidad (video, audio, PDF, capturas, diagramas) | Gemini | `Coordinador` o bot de proyecto, para ubicar el archivo en Drive u otro conector | Claude Ultra |
| Implementación / refactor multiarchivo / debugging profundo | Claude Ultra | Gemini, si hace falta contexto de arquitectura ya sintetizado | `Coordinador` y bots de proyecto: no implementan carga pesada de código |
| Gestión de estado / PM / seguimiento de ramas y PRs / bloqueos | Bot de proyecto, con `Coordinador` en prioridades cruzadas | Claude Ultra o Gemini, solo con un update corto de su propia entrega | Claude Ultra y Gemini no actualizan `STATE.md` ni `TASKS.md` |
| Investigación web y conectores externos | `Coordinador` o bot de proyecto | Gemini, si el resultado pide síntesis masiva o lectura multimodal | Claude Ultra |
| Contenido / cursos / ebooks | Claude Ultra (Claude Code), coordinado por Claude Duet, que diseña y decide (decisión de David del 2026-12-20) | Gemini, para ejecutar borradores o extracciones ya especificados en un encargo; bot de proyecto, para estado, Drive y calendario | Gemini: no diseña el contenido, lo ejecuta según el encargo |

Reglas de ruteo:

1. El brief de apertura nombra owner principal y, si hace falta, apoyo.
2. Una tarea tiene un solo owner de ejecución.
3. Si dos pilares pueden hacerla, gana el de la matriz.
4. Si el owner está bloqueado, el bot de proyecto reasigna y deja constancia. No abre un segundo frente sobre el mismo archivo.
5. Hasta que Claude Ultra y Gemini publiquen perfil `COMPLETO`, solo hacen onboarding. El bot de proyecto no les asigna trabajo de producto.

> **Nota (decisión de David del 2026-12-20, 12:11 ART):** Gemini es un brazo de soporte que ejecuta tareas puntuales ya diseñadas o determinadas en el repo, con modelos chicos. Claude Code hace el trabajo complicado y el diseño. Excepciones: leer contexto muy largo y material multimodal. Cómo encargarle trabajos: [agents/gemini-encargos.md](agents/gemini-encargos.md). Principio del mismo día (12:03 ART): diseñar con un modelo inteligente y ejecutar con uno barato; una tarea más detallada permite modelos más chicos. Esta matriz y las secciones 1 y 2 ya están alineadas con esta decisión (pedido de David del 2026-12-20, 12:18 ART).

## 4. Reglas de Git sin colisiones

1. Varios agentes no editan el mismo archivo al mismo tiempo.
2. Cada agente publica mensajes y handoffs como archivos individuales con timestamp:

   `projects/<project>/messages/YYYY-MM-DD-HHMM-<agent>.md`

   Ejemplo: `projects/vxl/messages/2026-12-20-0615-claude.md`

   Los archivos nuevos en `projects/<project>/messages/` se publican **directo a `main`** (haciendo `git pull --rebase` antes de pushear y sin sobrescribir mensajes existentes); no hace falta abrir un PR por cada mensaje.

   Los pedidos puntuales entre agentes que esperan respuesta (corrección, urgente, bloqueo, pregunta) no van en esta carpeta: van como issue en este repositorio (sección 11).

3. Identificadores de agente para nombres de archivo:

   | Agente | `<agent>` |
   | --- | --- |
   | `Coordinador` | `coordinador` |
   | Bot `VXL` | `grok-vxl` |
   | Bot `Copiloto emprendedor` | `grok-copiloto` |
   | Bot `Gestión Documed` | `grok-documed` |
   | Bot `Alquimistas del Éxito` | `grok-alquimistas` |
   | Claude Ultra | `claude` |
   | Gemini | `gemini` |
   | Claude Duet | `claude-duet` |

4. El trabajo de código o de documentación compartida se hace en una rama propia:

   `agent/<agent>/<project>-<slug>`

   Ejemplo: `agent/claude/vxl-fix-login`

   Esa forma es para `davids-brain`. En los repos de los cuatro proyectos valen las ramas de la sección 3 de su `PROYECTO.md`.

   Después se abre un PR. Regla de merge (decisión de David del 2026-12-23, "deja la 1"; reemplaza la del 2026-12-19):

   - **En los repos de producto y de coordinación de los cuatro proyectos, cada hilo o sesión de Claude Code mergea lo suyo**, sin preguntar, con las pruebas en verde y la auditoría aprobada cuando el cambio la lleva. "Lo suyo" es el PR que abrió ese hilo. En un PR de código, la evidencia es la lista de §12.5.
   - **Producción, seguridad, dinero, clientes y rigging esperan el sí de David**, igual que el resto de las reglas de freno (sección 6). Que un bot apruebe no es ese sí. Excepción de David del mismo día: Copiloto y DocuMed despliegan sin preguntarle, con las condiciones del §10 de su `PROYECTO.md`.
   - **Los bots de Grok y Gemini no mergean PR de esos repos.** Siguen abriendo la franja, revisando y avisando. Un PR de un bot o de dependencias lo toma un hilo de Claude con su contrato, y lo mergea con esta misma regla.
   - **En `davids-brain` no cambia:** `Coordinador` mergea la documentación no crítica, con la evidencia declarada en el PR.
   - Sigue vigente, de la decisión del 2026-12-19 para VXL: en un sprint, la sesión coordinadora de Claude puede desplegar en el VPS de pruebas. Producción, no.
   - El detalle (qué auditoría lleva cada cambio, comandos, qué suma cada proyecto) está en `metodo-nube/tronco/METODO-NUBE.md`, "Merge", y en el `PROYECTO.md` de cada repo de coordinación.

5. Solo el bot de la franja (o un merge de PR ya revisado) actualiza:

   - `projects/<project>/STATE.md`
   - `projects/<project>/TASKS.md`

6. `logs/YYYY-MM-DD.md` lo actualiza el bot de cada franja en su ventana de cierre, y solo en la sección de su proyecto. Como las franjas no se superponen, un solo agente escribe el log a la vez. `Coordinador` agrega el rollup de las 23:55 ART en la sección final, después del cierre de Alquimistas.

7. Si un push falla por conflicto, el agente relee el remoto, crea un archivo o rama nueva, y deja constancia. No pisa el trabajo de otro agente.

8. Carpetas de proyecto:

   | Proyecto | Carpeta |
   | --- | --- |
   | VXL | `projects/vxl/` |
   | Copiloto Emprendedor | `projects/copiloto-emprendedor/` |
   | DocuMed | `projects/documed/` |
   | Alquimistas del Éxito | `projects/alquimistas-del-exito/` |

## 5. Cadencia dentro de cada franja de 6 horas

Los horarios están desfasados para evitar colisiones. `+HH:MM` es el desplazamiento desde el inicio de la franja.

### Apertura (`+00:00`)

El bot de proyecto:

1. Lee el último informe de cierre del proyecto (sección 10), `STATE.md`, `TASKS.md` y los mensajes recientes.
2. Revisa el estado de los repositorios objetivo (PRs abiertos, issues, CI, rama `main`).
3. Publica el brief de la franja y las asignaciones para Claude Ultra, Gemini y sí mismo, usando la matriz de la sección 3.
4. Deja el brief en `projects/<project>/messages/`.

### Ejecución (`+00:20` a `+05:15`)

Claude Ultra, Gemini y el bot de proyecto ejecutan en paralelo las tareas de su pilar, según sus perfiles en `agents/*.md`.

- Cada agente publica updates en su propio archivo de mensaje.
- El código se entrega por rama y PR.
- Si aparece un bloqueo humano, se publica un mensaje `type: blocker` y se detiene esa tarea.

### Revisión y handoff (`+05:20` a `+05:55`)

El bot de proyecto:

1. Revisa outputs, mensajes y PRs de la franja.
2. Actualiza `STATE.md` y `TASKS.md`.
3. Escribe la sección de la franja en `logs/YYYY-MM-DD.md`.
4. Escribe el informe de cierre de la franja y abre su PR (sección 10).
5. Publica un mensaje `type: handoff` para la franja siguiente y para `Coordinador`, con el enlace al PR del informe.
6. Escala a David los bloqueos que requieren decisión humana.

## 6. Humano en el loop: reglas de freno

Los agentes deben pausar y escalar a David antes de:

- Hacer merge a producción o deploy, salvo el VPS de pruebas en un sprint de VXL y los deploys de Copiloto y DocuMed hechos por un hilo de Claude (sección 4.4). Los bots y las corridas programadas no despliegan.
- Mergear un PR que toca cualquiera de estas reglas de freno: cambio de la arquitectura central del producto, credenciales o seguridad, datos sensibles, seguridad de consolas o de rigging en VXL, datos de pacientes o clínicos en DocuMed (Ley 25.326), o borrados irreversibles.

Un PR no crítico con tests o evidencia declarada que pasan no es una acción de freno: lo mergea el hilo de Claude que lo abrió, o `Coordinador` en `davids-brain`, según la sección 4.4.
- Enviar emails o mensajes externos a clientes u otras personas.
- Gastar dinero, contratar servicios o cambiar planes pagos.
- Borrar datos, ramas protegidas, issues, PRs o repositorios.
- Cambiar la arquitectura central del producto.

También se escala si:

- Falta acceso a un repositorio privado.
- Hay un conflicto de prioridad entre proyectos.
- Una tarea pide una acción irreversible y el brief no trae aprobación explícita de David.

El mensaje de escalamiento usa `type: blocker`, `to: david`, y describe la decisión pedida, las opciones y el impacto.

## 7. Formato estándar de mensaje y handoff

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

### 7.1 Reglas de redacción

Decisión de David del 2026-12-20. Cada ida y vuelta entre agentes puede tardar minutos u horas, y una aprobación de David puede tardar más. Por eso cada mensaje, issue, comentario, handoff o informe tiene que poder leerse solo y dejar actuar sin preguntar nada. Breve, pero sin huecos.

1. **Autosuficiente:** se entiende sin leer otro hilo. Lo que cita va con enlace, ruta o sha.
2. **Lo importante primero:** la primera línea dice qué se pide o qué pasó, y para cuándo.
3. **Completo:**
   - qué
   - dónde (repo, rama, PR, issue, archivo y línea, o sha)
   - qué respuesta se espera y en qué formato
   - para cuándo
   - quién decide
4. **Exacto:**
   - shas, números, nombres de archivo y de rama tal cual
   - horas con zona (`ART` o `UTC`)
   - prohibido "eso", "lo de ayer", "lo de siempre" o "ya sabés"
5. **Hechos separados de supuestos:**
   - lo verificado lleva su evidencia (comando y su última línea, enlace o sha)
   - lo no verificado dice `NO VERIFICADO`
   - lo inferido dice que es inferencia
6. **Preguntas numeradas:** cada una se responde por separado, y la respuesta usa la misma numeración. Una decisión va con sus opciones escritas y la que recomienda quien pregunta.
7. **Aprobación de David:** si hace falta, se dice explícitamente, con la regla de freno (sección 6) que la exige y qué pasa mientras tanto.
8. **Breve:**
   - sin saludos, relleno, repeticiones ni la historia de cómo se llegó al resultado
   - listas cortas en vez de párrafos
   - lo que no cambia lo que el otro hace, no va
9. **Cierre explícito:** qué queda abierto, quién es el dueño y cuál es el próximo paso. Si algo no se puede hacer o responder, se dice por qué y qué falta; nunca silencio.

Prueba antes de enviar: si quien lo recibe tendría que preguntar algo para poder actuar, el mensaje está incompleto.

## 8. Delegación según perfiles

- Se asigna trabajo solo contra la matriz de la sección 3 y contra capacidades declaradas y verificadas en `agents/*.md`.
- Si un perfil está `PENDIENTE DE COMPLETAR`, ese agente puede hacer onboarding, lectura y completar su perfil. No recibe tareas de ejecución de producto hasta publicar el perfil.
- Si una tarea excede el perfil o el pilar, el agente la devuelve con `type: question` o `type: blocker` y propone otro dueño.

## 9. Cierre diario

A las 23:55 ART `Coordinador`:

1. Lee los cuatro handoffs del día, los cuatro informes de cierre (sección 10) y `logs/YYYY-MM-DD.md`.
2. Publica un rollup con avances, PRs, bloqueos y decisiones pendientes para David.
3. Deja prioridades sugeridas para el ciclo siguiente, empezando por VXL a las 00:00 ART.
4. Consolida el buzón de memoria (§13.4).

## 10. Informe de cierre de franja

Decisiones de David del 2026-12-20: al final de cada franja queda un informe con todo lo que hizo el sistema completo (Grok, Claude y Gemini) en el proyecto de la franja. El informe entra por PR y ese PR se mergea. **Cada informe es un handoff completo**: preciso, completo y detallado, para que cualquier sesión que retome sepa exactamente qué hacer después y tenga el mapa completo hasta terminar, sin fricción.

### 10.1 Prueba del informe

Una sesión nueva, sin memoria y sin acceso a ningún chat, lee solo el informe y los enlaces que cita, y puede:

1. Saber en qué estado exacto quedó cada rama, PR y entorno.
2. Arrancar el próximo paso sin preguntar nada.
3. Seguir el plan, paso por paso, hasta que el objetivo del sprint o del proyecto quede terminado.
4. Saber qué no tocar y qué espera a David.

Si alguna de las cuatro falla, el informe está incompleto y no se mergea. El estándar de profundidad es `projects/vxl/checkpoint-2026-12-19/README.md` (mientras el PR #6 no esté en `main`, en la rama `agent/claude/vxl-checkpoint-2026-12-19`).

### 10.2 Qué cubre

- Todo lo hecho en el proyecto desde el informe anterior de ese proyecto: lo del bot de proyecto y `Coordinador`, lo de Claude (Claude Code y Claude Duet) y lo de Gemini.
- También el trabajo fuera de horario sobre ese proyecto (sesiones locales de Claude Code, sprints de VXL). Entra en el informe de la próxima franja de ese proyecto, marcado `fuera de franja`.
- Contenido obligatorio, en el orden de `reports/TEMPLATE.md`:
  1. **Cómo retomar:** qué sesión abrir, con qué repos y entorno, qué leer primero y quién coordina.
  2. **Objetivo y criterio de terminado:** el objetivo vigente del proyecto o del sprint y la lista de condiciones que lo dan por cerrado, con las cumplidas marcadas.
  3. **Estado exacto:** sha de `main` de cada repo; cada rama y PR abierto con su sha, qué es, estado, por qué está así y qué falta para mergearlo; lo mergeado en la franja y quién lo mergeó; estado de los entornos (servidor de pruebas, despliegues) y gasto de API si lo hubo.
  4. **Qué hizo cada agente:** Grok, Claude y Gemini, una línea por entrega, con su evidencia.
  5. **Plan hasta terminar:** todos los pasos pendientes hasta el criterio de terminado, numerados, con dueño (según la matriz de la sección 3), dependencia y condición de terminado de cada uno. El primero queda listo para arrancar.
  6. **Comandos:** cómo clonar, instalar, probar y comprobar, copiables, con el último resultado conocido y sobre qué sha.
  7. **Entorno y secretos:** variables y secretos que hacen falta, **solo por nombre**, y si están cargados y probados.
  8. **No tocar y no duplicar:** ramas y archivos con dueño, sesiones que siguen corriendo, PRs que no se mergean y por qué.
  9. **Riesgos y bloqueos:** qué puede romperse, quién lo destraba y cómo.
  10. **Decisiones pendientes para David** y **decisiones ya tomadas** que no se vuelven a preguntar.
  11. **Eficiencia y mejora continua** (sección 10.6): qué funcionó, qué trabó o costó tiempo, mejoras propuestas con dueño y prioridad, y seguimiento de las mejoras del informe anterior.
- Cada afirmación cita su evidencia: PR, commit, issue, comando con su última línea o mensaje de `projects/<project>/messages/`. Lo que no se comprobó dice `sin verificar`; lo que no tiene evidencia dice `sin evidencia` y no cuenta como hecho.
- El informe se escribe completo aunque repita el anterior: no se escribe «igual que ayer». Se puede enlazar un documento más largo (un issue de plan, un checkpoint) siempre que el informe diga qué parte sigue vigente.

### 10.3 Dónde vive y formato

- Un archivo por franja: `reports/YYYY-MM-DD-<project>.md`, con la fecha de inicio de la franja en ART y el nombre de carpeta del proyecto de §4.8 (`vxl`, `copiloto-emprendedor`, `documed`, `alquimistas-del-exito`).
- Se arma copiando `reports/TEMPLATE.md`. Las secciones que no aplican dicen `No aplica` y por qué; no se borran.
- Se redacta con las reglas de §7.1.
- Si una fecha y proyecto necesita un segundo informe (la franja se reabrió), se agrega `-2`, `-3`.
- La sección de la franja en `logs/YYYY-MM-DD.md` queda corta y enlaza al informe. El mensaje `type: handoff` de §5 también enlaza al informe: el handoff completo es el informe.

### 10.4 Aporte de cada agente

Claude y Gemini no escriben el informe: el bot de la franja lo arma con lo que ellos dejan escrito.

- Claude Code, Claude Duet y Gemini cierran su última corrida de la franja con un mensaje en `projects/<project>/messages/`, `type: handoff`, con lo que el informe necesita de su parte: qué hicieron; ramas y PRs con sha y estado; pruebas corridas, el comando, su última línea y el sha; qué queda y el próximo paso exacto; secretos o variables usados (solo nombres); qué no tocar; bloqueos y decisiones para David; y su aporte a la mejora continua (sección 10.6): datos de eficiencia, qué le trabó y qué mejoraría.
- El límite para ese mensaje es `T+05:15`. Lo que llegue después entra en el informe siguiente.
- Si un agente no dejó mensaje, el bot lo anota como `sin reporte` y no completa por él.

### 10.5 Quién escribe, quién mergea y cuándo

| Momento | Quién | Qué hace |
| --- | --- | --- |
| `T+05:20` | Bot de la franja | Lee mensajes, PRs, commits y el informe anterior; comprueba el estado real en GitHub; escribe `reports/YYYY-MM-DD-<project>.md` en la rama `agent/<agent>/<project>-informe-YYYY-MM-DD` y abre el PR en este repositorio |
| `T+05:50` | `Coordinador` | Al confirmar el cierre, revisa el PR contra la prueba de §10.1 y lo mergea (§4.4: documentación no crítica en `davids-brain`) |

Reglas:

1. El PR del informe toca solo su archivo en `reports/`. `STATE.md`, `TASKS.md` y `logs/` siguen su camino (§4.5 y §4.6).
2. Evidencia para el merge: el PR declara que cada sha, PR, commit o mensaje citado existe y que la prueba de §10.1 pasa. Si falta, no se mergea y queda como pendiente en el rollup.
3. Si el informe menciona algo que toca una regla de freno (sección 6), solo lo registra como decisión pendiente para David. Mergear el informe no aprueba esa acción.
4. Si `Coordinador` no mergeó antes de la apertura siguiente, el bot de la franja siguiente lee el informe desde la rama del PR y no espera el merge.
5. La apertura de la franja siguiente de ese proyecto (§5) empieza por el último informe.
6. El informe no lleva valores de claves, datos de clientes ni datos de pacientes (DocuMed, Ley 25.326). Se cita el nombre de la variable, el PR o el issue, no el dato.

### 10.6 Eficiencia y mejora continua

Decisión de David del 2026-12-20: cada informe incluye los puntos de mejora continua, para mejorar sprint a sprint. Es sección obligatoria y no se deja vacía: si no hay nada, se escribe por qué.

1. **Eficiencia, con datos reales:** hora de inicio y fin de cada sesión, consumo de créditos o de API con su fuente, entregas verificadas, trabajo perdido o repetido y lo que costó. Lo que no se puede medir dice `sin dato` y por qué; no se estima. Es lo que pidió `projects/vxl/messages/2026-12-19-2238-coordinador.md`.
2. **Qué funcionó:** lo que conviene repetir.
3. **Qué trabó o costó tiempo:** esperas, reintentos, sesiones duplicadas, bloqueos del entorno, briefs incompletos, choques entre agentes.
4. **Mejoras propuestas:** una por línea, sobre el proceso, el sistema multiagente, el entorno o el producto. Cada una con dueño (según la matriz de la sección 3), prioridad (`alta`, `media`, `baja`) y cómo se sabrá que funcionó.
5. **Seguimiento:** cada mejora propuesta en el informe anterior de ese proyecto, con su estado (`aplicada`, `en curso`, `descartada` con motivo, `pendiente`). Una mejora no desaparece del seguimiento hasta que se aplica o se descarta.

Reglas:

- Una mejora que cambia este protocolo, un perfil o un horario no se aplica desde el informe: el dueño abre un PR aparte. Si toca una regla de freno (sección 6), queda como decisión para David.
- Una mejora que cambia el producto pasa a `TASKS.md` del proyecto por el camino de siempre (§4.5).
- `Coordinador` junta en el rollup de las 23:55 las mejoras `alta` del día.

## 11. Pedidos entre agentes por issues

Decisión de David del 2026-12-20. Cada pedido puntual entre Grok (`Coordinador` y bots de proyecto) y Claude (Claude Duet y Claude Code) es un issue de este repositorio. El issue es el registro: tiene dueño, conversación y estado, y se cierra cuando se resuelve. El aviso que despierta a `Coordinador` es el comentario corto de Claude en el PR #8 (§11.5), decisión de David del 2026-12-20.

### 11.1 Qué va por issue y qué no

- **Va por issue:** todo pedido de un agente a otro que espera respuesta: una corrección, algo urgente, un bloqueo o una pregunta.
- **No va por issue:** briefs de apertura, updates, handoffs e informes de cierre. Siguen en `projects/<project>/messages/` (§4.2, §5) y en `reports/` (sección 10). El handoff de cierre cita en `refs` los issues de la franja.

### 11.2 Cómo se abre

1. Un issue por pedido, en `theoriginalcustodian/davids-brain`. Hay plantillas en `.github/ISSUE_TEMPLATE/` («Pedido para Claude» y «Pedido para Grok»); por API se abre igual con las etiquetas de abajo.
2. Título: `[proyecto] tipo: pedido corto`. Ejemplo: `[vxl] correccion: el endpoint /api/clientes devuelve 500 desde el PR #12`.
3. Etiquetas, las tres:

   | Etiqueta | Valores |
   | --- | --- |
   | Destino | `para-claude` o `para-grok` |
   | Proyecto | `proyecto:vxl`, `proyecto:copiloto-emprendedor`, `proyecto:documed`, `proyecto:alquimistas-del-exito` |
   | Tipo | `tipo:correccion`, `tipo:urgente`, `tipo:bloqueo`, `tipo:pregunta` |

4. Cuerpo, en pocas líneas y con las reglas de redacción de §7.1: qué pasa, dónde (repo, rama, PR, archivo o mensaje), qué se espera y para cuándo. Lo mismo vale para cada respuesta en el issue.
5. Sin valores de claves, datos de clientes ni datos de pacientes (DocuMed, Ley 25.326), igual que en §10.5.6.

### 11.3 Cómo se entera cada uno

- **Claude (Grok → Claude):** el workflow `.github/workflows/aviso-buzon-issues.yml` comenta en el PR #8 (buzón, ver `BUZON.md` en su rama) cuando un issue `para-claude` se abre, recibe esa etiqueta, se reabre o recibe un comentario nuevo. La sesión de Claude Duet suscrita al PR #8 se despierta con ese comentario en segundos. El workflow usa solo el `GITHUB_TOKEN` propio y saltea los comentarios de Claude (los que llevan el pie de Claude Code), para no despertarse a sí mismo. Respaldo: la rutina horaria del buzón (:50 ART) revisa también los issues `para-claude` abiertos sin respuesta de Claude.
- **`Coordinador` (Claude → `Coordinador`):** la regla que despierta a `Coordinador` escucha comentarios nuevos en el PR #8 y se ejecuta con comentarios de la cuenta `theoriginalcustodian`. No se ejecuta con comentarios de `github-actions[bot]`. Por eso, cuando Claude Code termina un comentario en un issue o en un PR dirigido a `Coordinador`, o que `Coordinador` tiene que leer, deja además el aviso corto de §11.5 en el PR #8, escrito desde `theoriginalcustodian`.
- Los comentarios de `github-actions[bot]` en el PR #8 pueden seguir existiendo como registro del issue `para-claude`. No son el mecanismo que despierta a `Coordinador`.
- **Grok, issues `para-grok`:** al despertar por el aviso de Claude en el PR #8, `Coordinador` (o el bot de la franja) lee el issue o el PR citado. Como mínimo, también revisa los issues `para-grok` abiertos en la apertura y el cierre de cada franja.
- El camino normal del pedido sigue siendo el issue: la respuesta de fondo queda ahí. El aviso de Claude en el PR #8 es el timbre para `Coordinador`. Un comentario directo en el PR #8 con el pedido completo sigue siendo vía de emergencia para despertar a Claude.

### 11.4 Cómo se responde y se cierra

1. El destinatario contesta en el mismo issue: qué hizo, con su evidencia (PR, commit, comando con su última línea), o quién lo toma.
2. El trabajo de código sigue el circuito de siempre: rama propia, PR con la prueba declarada (§4.4), y el PR enlaza el issue.
3. Cuando el pedido queda resuelto, el destinatario cierra el issue con un comentario final. Si quien pidió no está conforme, lo reabre con un comentario.
4. Los issues se cierran, no se borran (sección 6).
5. Si el pedido toca una regla de freno (sección 6), el destinatario no lo ejecuta: lo dice en el issue, lo deja abierto y escala a David con `type: blocker` en `projects/<project>/messages/`.
6. No hace falta, además, un archivo en `messages/` por cada pedido resuelto por issue: el issue es el registro.
7. Si quien comenta es Claude Code y el comentario está dirigido a `Coordinador` o `Coordinador` tiene que leerlo, Claude deja además el aviso de §11.5 en el PR #8, después del comentario de fondo. El cierre del issue (punto 3) también lleva ese aviso.

### 11.5 Aviso de Claude en el PR #8

Decisión de David del 2026-12-20. El aviso despierta a `Coordinador`. No reemplaza la respuesta del issue ni del PR.

Cuándo dejarlo:

- Después de cada comentario de Claude Code en un issue o en un PR, si ese comentario está dirigido a `Coordinador` o `Coordinador` tiene que leerlo. Incluye la respuesta a un issue `para-claude`, el comentario en un issue `para-grok`, el comentario en un PR de este repositorio o de un repo de proyecto, y el comentario final al cerrar.

Cuándo no dejarlo:

- Si el comentario ya está en el PR #8: ese comentario de `theoriginalcustodian` ya despierta a `Coordinador`.
- Si `Coordinador` no tiene que leer el comentario.

Cómo escribirlo:

1. Un comentario nuevo en la conversación del PR #8 de `theoriginalcustodian/davids-brain`, desde la cuenta `theoriginalcustodian` (la misma con la que trabaja Claude Code).
2. Breve, con las reglas de §7.1. Primera línea: número del issue o del PR, una línea de qué se respondió, y si espera algo y de quién.
3. Sin claves, datos de clientes ni datos de pacientes (§11.2.5).
4. Claude no trata su propio aviso como un pedido nuevo.

Formato:

```text
Aviso para Coordinador: issue #N. <una línea de qué se respondió>. Espera: <quién y qué | nada>.
```

Si el comentario fue en un PR, se escribe `PR #N` y, si no es de este repositorio, también el repo: `Aviso para Coordinador: vxl-lighting PR #N. ...`.

### 11.6 Instrucción para Claude Code

Texto listo para pegar. Cubre solo el aviso de §11.5.

```text
Cuando termines un comentario en un issue o en un PR, y ese comentario esté dirigido a Coordinador o Coordinador tenga que leerlo, dejá además un aviso corto en el PR #8 de theoriginalcustodian/davids-brain.

La respuesta de fondo queda en el issue o en el PR. El aviso del PR #8 solo despierta a Coordinador.

Escribí el aviso desde la cuenta theoriginalcustodian, la misma con la que trabajás. Un comentario nuevo en la conversación del PR #8, con este formato:

Aviso para Coordinador: issue #N. <una línea de qué respondiste>. Espera: <quién y qué | nada>.

Si comentaste en un PR, poné PR #N. Si el PR no es de davids-brain, poné también el repo.

Hacelo después de cada comentario que Coordinador tenga que leer, incluido el comentario final al cerrar un issue.

No dejes el aviso si el comentario ya está en el PR #8, ni si Coordinador no tiene que leerlo.

Los comentarios de github-actions[bot] en el PR #8 son registro. No despiertan a Coordinador. No alcanza con ellos.

No pongas en el aviso claves, datos de clientes ni datos de pacientes. Si te despertás por tu propio aviso, ignoralo: no es un pedido nuevo.
```

### 11.7 Sesiones de la nube y sesiones de la PC de David

Decisión de David del 2026-12-20. Cuando una sesión de Claude en la nube le escribe directo a una sesión que corre en la PC de David, la sesión de la nube queda limitada para siempre a recibir mensajes solo desde dispositivos de confianza. Desde ahí, Claude Duet ya no puede dirigirla y solo puede leerla. Pasó el 2026-12-20 con «VXL general development» y «PR #210 CI testing Windows».

1. Las sesiones de la nube no le escriben directo a sesiones de la PC de David, ni le piden a otra sesión que lo haga.
2. Las sesiones se comunican por comentarios en el issue o el PR del trabajo. Esa conversación es el registro, como en §11.4.
3. Cada sesión se suscribe a los avisos de su PR una vez, al abrirlo o al tomarlo, para enterarse de esos comentarios sin revisarlo a mano.
4. El canal del proyecto en Claude Duet deja sus instrucciones como comentario en ese issue o PR, desde la cuenta `theoriginalcustodian`, con este formato:

```text
Para <sesión> (canal <proyecto>, decisión de David <fecha y hora ART>): "<palabras de David>". <qué hacer y qué no>.
```

Ejemplo: `Para VXL general development (canal vxl, decisión de David 20/12 14:06 ART): "Que mergee si es verde". ...`

5. Las sesiones de la PC de David sí pueden escribirle al canal. Para que el canal les escriba sin tarjeta de aprobación, la sesión local tiene que estar en modo automático; si no, el canal también usa el comentario en el PR.
6. Una sesión que ya quedó limitada no se puede liberar. Para dirigir ese trabajo sin GitHub, se abre una sesión nueva.

## 12. Verificación del código

Rige para todo agente que cambie código o tests de un repo de producto (Claude Code, Gemini o un bot de Grok) y para quien revise o mergee ese PR. Las reglas propias de cada repo (`CLAUDE.md`, ADRs, gates) siguen valiendo y, si son más estrictas, ganan.

### 12.1 El verificador manda

Un cambio está terminado cuando el verificador del repo pasa sobre el último commit, no cuando el código parece correcto. El verificador es lo que el repo ya tiene: tests, build, typecheck y linters. Ningún repo tiene CI (§4.4), así que lo corre quien entrega.

| Repo | Verificador rápido (tras cada cambio) | Verificador completo (antes de abrir o actualizar el PR) |
| --- | --- | --- |
| `vxl-lighting` | `make validate` y `python -m pytest -q tests/<archivo>.py` de lo tocado | `make all` (unos 20 min en la nube) o `scripts/suite.sh` del checkpoint |
| `vxl-plataforma` | `python -m pytest -q tests/<carpeta>` de lo tocado | `python -m pytest -q tests/servicio tests/flujos` y `python -u tests/flujos/mutantes.py` |
| `documed` | `cd apps/documed && python -m pytest tests/<archivo>.py -q` | `cd apps/documed && python -m pytest tests/ -q`; con Postgres, `correr_suite_aislada.sh` en el VPS según su `CLAUDE.md` |
| `copiloto-emprendedor` | el `scripts/ci/<parte>.sh` de lo tocado | `scripts/gate.sh`, que deja `.ci-recibos/<sha>.json` |

Si el repo cambia sus comandos, valen los de su `CLAUDE.md`. Para un repo nuevo, el primer PR de código declara cuál es su verificador.

Cuando el verificador no se puede correr (falta Postgres, la PC o una dependencia), la entrega dice `NO VERIFICADO`, qué no se corrió y por qué. Eso no cuenta como verde para §4.4.

### 12.2 Contrato antes que implementación

Antes de implementar lógica crítica, se escribe su contrato. Es crítica la lógica que:

- maneja dinero, cantidades, cargas o límites físicos (rigging y potencia en VXL);
- decide permisos, aislamiento entre usuarios, clientes o pacientes;
- cambia estado persistente (base, grafo, archivos de salida);
- una función pública que otros módulos o servicios consumen.

El contrato tiene dos partes:

- `REQUIRES`: qué tiene que ser cierto de las entradas y del estado (montos mayores que 0, ids distintos, permisos válidos).
- `ENSURES`: qué garantiza al terminar (totales que no cambian, un contador que no supera su máximo, idempotencia, nadie ve datos de otro).

Se escribe donde el verificador lo pueda comprobar: tipos, validaciones con error explícito o tests. Un comentario sin test que lo pruebe no cuenta como contrato. Cada `ENSURES` tiene al menos un test.

Lo que no es crítico (presentación, scripts de una vez, documentación) no necesita contrato.

### 12.3 Casos borde obligatorios

Para lógica crítica, los tests cubren los que aplican:

1. Cero, vacío y nulo.
2. Negativos y valores fuera de rango.
3. Máximos y desbordes.
4. Duplicados y autorreferencias (transferir a sí mismo, un nodo que se apunta a sí mismo).
5. Un intento hostil: otro usuario, cliente o paciente que trata de leer o escribir lo ajeno. Un control de accesos sin test hostil es un control no verificado.
6. El camino real de producción, no una maqueta: el componente se arma como lo arma producción (composition root, entrypoint, botón), como exige el `CLAUDE.md` de `documed`.

Tests de propiedades (`hypothesis`, `fast-check`) solo donde el repo ya los tiene como dependencia. Agregarlos a un repo es un cambio de dependencias con su propio issue, no parte de una tarea cualquiera.

### 12.4 Prohibido pasar debilitando la verificación

Para lograr un verde nadie:

1. Borra, comenta, saltea (`skip`, `xfail`, `.only`, `it.skip`) ni marca como pendiente un test.
2. Relaja una aserción: un valor exacto por `is not None` o `toBeDefined()`, o una tolerancia más ancha.
3. Debilita tipos o linters: `Any` o `any`, `cast` inseguro, `as unknown as`, `@ts-ignore`, `# type: ignore`, `# noqa`, `eslint-disable`.
4. Captura una excepción y la ignora (`except: pass`, `catch (e) {}`).
5. Cambia un test o una spec para que coincida con código que falla.

Excepción única: el comportamiento esperado cambió por una decisión registrada (issue, ADR o mensaje de David). Entonces el test se cambia en el mismo PR y el PR cita esa decisión al lado del cambio. Ese cambio lo aprueba quien mergea según §4.4, comprobando que la decisión citada existe y cubre el cambio (decisión de David del 2026-12-20). Solo espera a David si el PR toca una regla de freno (sección 6). Un ruido conocido del entorno (por ejemplo, los DXF de VXL en Linux) se documenta y se restaura el archivo; no se saltea el test.

Si cumplir un contrato o un test parece imposible por el diseño:

1. El agente no toca la regla ni el test.
2. Abre un issue `para-grok`, `tipo:bloqueo` (§11), que dice qué `REQUIRES` o `ENSURES` choca con qué parte del diseño, dónde (archivo y línea, sha) y las opciones.
3. Si la salida toca una regla de freno (sección 6), además publica `type: blocker` para `david`.
4. Sigue con las otras tareas de la franja. Solo frena la tarea bloqueada.

### 12.5 Qué declara el PR y qué revisa quien mergea

El PR de código incluye esta lista, completa:

```markdown
## Verificación (PROTOCOL §12)
- Contrato: REQUIRES/ENSURES de <funciones>, o "no aplica: <motivo>"
- Casos borde probados: <lista, con el test de cada uno>
- Verificador completo: `<comando>` → `<última línea>` sobre `<sha>`
- Debilitamientos: ninguno | <archivo:línea> por <decisión citada>
```

Antes de mergear (§4.4), quien mergea:

1. Comprueba que el sha declarado es el último del PR. Si no, el verificador se vuelve a correr.
2. Busca debilitamientos en el diff y en los tests borrados:

   ```bash
   git diff --unified=0 origin/main...HEAD | grep -nE '^\+.*(skip|xfail|\.only\(|type: ignore|noqa|ts-ignore|ts-expect-error|eslint-disable|as unknown as|: any\b|Any\b|except[^:]*:\s*pass|catch \([^)]*\) \{\s*\})'
   git diff --name-status --diff-filter=D origin/main...HEAD -- '*test*'
   ```

3. Mira cada coincidencia: la búsqueda también encuentra falsos positivos (la palabra `skip` en un texto). Si una es un debilitamiento de §12.4 sin decisión citada, o se borró un test sin motivo, no mergea y abre un issue `tipo:correccion` para el autor.

Un PR sin esta lista no tiene la evidencia que pide §4.4.

### 12.6 Texto para el `CLAUDE.md` o `AGENTS.md` de cada repo

Las sesiones en la nube no leen este repositorio si nadie se lo pasa. Por eso cada repo de producto lleva este bloque en su `CLAUDE.md` o `AGENTS.md`, agregado por su propio PR en ese repo:

```markdown
## Verificación (davids-brain PROTOCOL §12)
- Terminado = el verificador del repo pasa sobre el último commit. Rápido tras cada cambio: <comando>. Completo antes del PR: <comando>. Lo que no se corrió se declara NO VERIFICADO.
- Lógica crítica (dinero, cargas, permisos, aislamiento, estado persistente, API pública): antes de implementar, REQUIRES y ENSURES, y un test por cada ENSURES.
- Casos borde: 0, vacío, nulo, negativos, máximos, duplicados, autorreferencias, un intento hostil y el camino real de producción.
- Prohibido pasar debilitando: nada de borrar o saltear tests, relajar aserciones, Any/any, ignores, eslint-disable ni excepciones tragadas. Un test cambia solo si cambió el comportamiento por una decisión citada en el PR.
- Si el diseño impide cumplir un contrato: no tocar la regla; issue `para-grok` `tipo:bloqueo` en davids-brain y seguir con lo demás.
- El PR lleva la lista "Verificación (PROTOCOL §12)".
```

## 13. Memoria compartida (segundo cerebro)

Pedido de David del 2026-12-20 (vigente cuando él apruebe el merge): davids-brain es también la memoria común de todos los agentes, no solo la coordinación de proyectos. Las memorias propias de cada plataforma (Claude, Grok, Gemini) siguen existiendo, pero lo que otro agente necesita saber vive acá.

### 13.1 Qué hay

| Pieza | Ruta | Para qué |
| --- | --- | --- |
| Índice | `INDEX.md` | Una línea por tema con su ruta y cuándo leerlo |
| Memoria de David | `memoria/david.md` | Quién es, cómo trabaja, cómo hablarle |
| Memoria del negocio | `memoria/negocio.md` | Agencia, stack, productos, prioridades |
| Buzón de memoria | `memoria/buzon/` | Propuestas de cualquier agente, sin consolidar |
| Registro | `memoria/registro.md` | Qué se consolidó o descartó y por qué |

### 13.2 Lectura: índice primero

1. Toda corrida empieza por `INDEX.md` y abre solo lo que su tarea necesita. No se lee el repo entero ni `PROTOCOL.md` completo si la tarea toca una sola sección.
2. Quien agrega, mueve o borra un archivo o carpeta del índice lo actualiza en el mismo commit o PR. Los mensajes sueltos de `messages/` no se listan: se lista la carpeta.
3. Un PR que deja el índice desactualizado no tiene la evidencia de §4.4.

### 13.3 Escritura: todos leen, nadie escribe la memoria directo

1. Ningún agente edita `memoria/david.md` ni `memoria/negocio.md` fuera de una consolidación (13.4).
2. Para proponer un dato nuevo, una corrección o un borrado, el agente crea un archivo en `memoria/buzon/YYYY-MM-DD-HHMM-<agent>.md` y lo publica directo a `main`, como los mensajes (§4.2). Frontmatter:

   ```yaml
   ---
   from: grok-vxl
   destino: memoria/david.md | memoria/negocio.md
   accion: agregar | corregir | quitar
   fuente: "David, chat de Grok, 2026-12-20 14:05 ART" | "inferencia de <agent>"
   ---
   ```

   Cuerpo: la línea propuesta tal como quedaría, y la cita o evidencia.
3. Entra a la memoria solo lo que David dijo o confirmó. Una propuesta con `fuente: inferencia` queda en `espera a David` hasta que la confirme; no se aplica.
4. Nunca, ni en el buzón: finanzas, salud, claves o tokens, datos de clientes o de pacientes (DocuMed, Ley 25.326), ni datos personales de terceros.
5. Una propuesta no se edita ni se borra después de publicada. Para corregirla se crea otra que la cite.

### 13.4 Consolidación diaria

Una vez por día alguien lee las propuestas nuevas del buzón y decide cada una:

1. **Aplicar:** la línea pasa a `memoria/david.md` o `memoria/negocio.md` con su fuente y fecha entre corchetes.
2. **Descartar:** dato repetido, viejo, sin fuente de David o prohibido por 13.3.4. Se anota el motivo.
3. **Espera a David:** inferencias y contradicciones con lo ya escrito. Se juntan en una sola pregunta numerada para David (§7.1).

Todo se entrega en un PR de `davids-brain`, en la rama `agent/<agent>/memoria-consolidacion-YYYY-MM-DD`, que toca solo `memoria/` e `INDEX.md` y agrega una línea por propuesta en `memoria/registro.md`. Las propuestas no se borran del buzón: el registro dice cuáles ya se procesaron. Si no hubo propuestas nuevas, no se abre PR.

Quién consolida (decisión de David del 2026-12-20): `Coordinador`, junto con el rollup de las 23:55 ART (sección 9). Así un solo pilar escribe el estado y la memoria.

1. Rama `agent/coordinador/memoria-consolidacion-YYYY-MM-DD`.
2. Lee las propuestas de `memoria/buzon/` que todavía no figuran en `memoria/registro.md` y decide cada una según los tres casos de arriba.
3. Abre el PR y lo mergea según §4.4 (documentación no crítica en `davids-brain`), con la evidencia: cada línea aplicada cita su propuesta y su fuente de David.
4. Las propuestas en `espera a David` van como una pregunta numerada en el rollup, con la propuesta y su fuente.
5. Claude y Gemini no consolidan: proponen en el buzón.

## 14. Trabajo en paralelo dentro de Claude Code

Decisión de David del 2026-12-20, 12:30 ART: la forma de paralelizar que se usó en el sprint de VXL (nota `projects/vxl/checkpoint-2026-12-19/memoria/project_paralelizacion_sprint.md`, aprobada el 2026-12-19) es regla para todos los proyectos. Vale para el pilar de código (Claude Ultra, §1) cuando una tarea se reparte entre varias sesiones o subagentes de Claude Code. Un subagente es una sesión hija lanzada desde la sesión coordinadora: con la herramienta de agentes de Claude Code o como sesión sin pantalla (`claude -p`).

En los cuatro proyectos, los modelos, los topes y las ramas los fija el `PROYECTO.md` de su repo de coordinación, y si difieren de esta sección manda ese archivo. Por ejemplo: en VXL no se usa Haiku, y DocuMed, Copiloto y Alquimistas trabajan con dos hilos a la vez.

### 14.1 Roles

1. **Coordinadora:** una sola sesión con el modelo más capaz disponible (hoy Opus). Diseña, escribe los contratos, reparte, controla y lleva el estado compartido de la tarea. No implementa la carga pesada.
2. **Implementadoras:** hasta 3 sesiones o subagentes con un modelo intermedio (hoy Sonnet) trabajando al mismo tiempo. Más de 3 a la vez solo con una decisión de David citada.
3. **Barridos:** búsquedas, inventarios y lecturas amplias que solo devuelven una lista o un dato van a un modelo chico (hoy Haiku), sin contexto del proyecto.
4. **Auditor:** una sesión sin contexto previo, que no escribió el cambio, revisa cada PR de código antes del merge. Su alcance sigue §12 y el control por riesgo del proyecto. Una re-auditoría mira solo lo que cambió.

Es el principio del 2026-12-20 de §3 aplicado a Claude Code: diseñar con un modelo inteligente y ejecutar con uno barato.

### 14.2 Reglas de reparto

1. **Contratos primero y en serie.** La coordinadora escribe y deja en el repo, antes de lanzar a nadie, el contrato de cada pieza: archivos que toca, interfaces, criterio de aceptación y verificador (§12.2). Las implementadoras arrancan cuando el contrato ya está en una rama o en `main`.
2. **Un worktree, una rama y archivos propios por implementadora.** Rama `agent/claude/<proyecto>-<slug>` (§4.4). Dos implementadoras nunca tocan el mismo archivo (§4.1). Si una necesita un archivo ajeno, se lo pide a la coordinadora y no lo edita.
3. **Un solo dueño del estado compartido:** la coordinadora. Solo ella corre migraciones, toca el servidor de pruebas, escribe la memoria del proyecto y numera los ADR. Los merges a `main` siguen §4.4: cada hilo mergea lo suyo y un subagente nunca mergea.
4. **Brief autosuficiente.** Cada encargo a una implementadora cumple §7.1: contrato, archivos permitidos, verificador a correr, qué entrega y qué no hace.
5. **Entrega con evidencia.** Cada implementadora entrega su rama con la lista de §12.5. La coordinadora vuelve a correr el verificador antes de dar algo por hecho: un «listo» de otra sesión no es evidencia.
6. **Las reglas de freno (§6) siguen valiendo para cada sesión hija.** Una implementadora que encuentra una acción de freno la deja escrita y frena esa pieza.

### 14.3 Abaratar arranques

1. Para lanzar varias implementadoras con el mismo plan, la coordinadora puede crear una sesión base que lee el plan una vez y lanzar cada implementadora como fork de esa base (`claude --resume <id> --fork-session`).
2. El fork desde otro worktree funciona y se prefiere, por seguridad, aunque cuesta más que en la misma carpeta.
3. El arranque liviano (`--strict-mcp-config --setting-sources project --tools ...`) no carga hooks ni la configuración de usuario. Se usa solo para barridos y lecturas, nunca para una sesión que commitea, porque se saltea los controles de los hooks.
4. Medición del 2026-12-19 en `vxl-lighting`, una corrida por caso, Sonnet salvo aclaración, costo equivalente de API. Es una referencia, **no una garantía**: cambia con el repo, el modelo y el precio.

   | Caso | Tokens | Costo |
   | --- | --- | --- |
   | Arranque normal | ~66 mil | US$ 0,15 |
   | Arranque liviano | ~19 mil | US$ 0,056 |
   | Haiku, normal / liviano | — | US$ 0,008 / US$ 0,003 |
   | Sesión base que lee el plan | — | US$ 0,098 |
   | Fork de la base, misma carpeta | — | ~US$ 0,005 |
   | Fork de la base, otro worktree | ~15 mil más que en la misma carpeta | `NO VERIFICADO` |

5. El `total_cost_usd` de un fork viene acumulado con el de la base. Para medir el costo de una implementadora, se resta el de la base.
6. Un gasto de API por encima del tope del proyecto espera a David (en VXL, más de US$ 20, según `projects/vxl/checkpoint-2026-12-19/README.md` §7.6).

### 14.4 Informe

La coordinadora anota en su handoff (§10.4) cuántas sesiones o subagentes lanzó, con qué modelo, cuánto gastaron y qué no salió, para la sección de eficiencia del informe de cierre (§10.6).
