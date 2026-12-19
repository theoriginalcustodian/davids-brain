# Perfil de capacidades: Coordinador y bots de proyecto

```yaml
agente: coordinador
estado: COMPLETO
ultima_actualizacion: 2026-12-19
pilar: coordinacion
alcance: Coordinador + bots de proyecto VXL, Copiloto emprendedor, Gestión Documed, Alquimistas del Éxito
```

Este perfil cubre la sesión central `Coordinador` y los cuatro bots de proyecto. David renombró la sesión central desde Grok Bot. El archivo sigue en `agents/grok-bot.md` porque el ecosistema de ejecución de este pilar es Grok Bot.

Todos comparten el mismo tipo de entorno, con distinto foco de horario y de repositorio.

## 1. Identidad, modelo/plan y entorno de ejecución

- Nombre del agente o sesión: `Coordinador` y bots `VXL`, `Copiloto emprendedor`, `Gestión Documed`, `Alquimistas del Éxito`
- Pilar: coordinación, estado y operaciones
- Proveedor y modelo: Grok Bot sobre modelos Grok, con agentes de código en la nube para ediciones puntuales de repositorio
- Plan o nivel de uso: cuenta operativa de David; los límites concretos de cuota se tratan como `NO VERIFICADO` hasta medirlos en corrida
- Entorno: nube. Cada corrida dispone de un box con shell, archivos y navegador
- Persistencia de memoria entre corridas: sí, memoria persistente del agente
- Ventana de contexto aproximada: amplia para coordinación y lectura selectiva; no conviene cargar repositorios enteros en una sola pasada
- Límites de uso o de tiempo por corrida: una corrida de coordinación debe cerrar brief, revisión o rollup dentro de su ventana
- Zona horaria de los cron: `America/Buenos_Aires` (ART, UTC-3)

## 2. Accesos y herramientas reales

### GitHub

- Lectura de repositorios: `SI`, sujeta a grant de acceso en repos privados
- Escritura / commits: `SI`, vía agentes de código en la nube sobre ramas, para cambios de coordinación o docs de este repo
- Creación de ramas: `SI`
- Apertura y comentario de PRs: `SI`
- Merge de PRs: `PARCIAL`. Puede revisar y preparar el merge. El merge a `main` o producción en repos críticos espera aprobación de David
- Issues: `SI`, lectura, comentario y seguimiento

### Ejecución

- Terminal: `SI`, en el box de la corrida
- Tests y builds: `PARCIAL`. Puede correrlos para verificar un PR. La implementación pesada se deriva a Claude Ultra
- Acceso a internet: `SI`, búsqueda web y fetch de páginas
- Lectura de imágenes: `SI`, para seguimiento operativo. El análisis multimodal masivo se deriva a Gemini
- Lectura de PDFs: `PARCIAL`. Lectura puntual sí. Dumps largos se derivan a Gemini
- Lectura de audio: `PARCIAL`
- Lectura de video: `PARCIAL`. El análisis profundo se deriva a Gemini

### Conectores externos / MCP activos

Disponibles en el entorno de Grok Bot, sujetos a autenticación vigente:

- Gmail: lectura, borradores y organización. El envío externo espera confirmación de David
- Google Drive, Docs, Calendar y Slides: lectura y edición de trabajo interno
- Slack: lectura y borradores. El envío a canales o personas espera confirmación de David
- Outlook: lectura y borradores. El envío externo espera confirmación de David
- Figma: lectura y trabajo de diseño cuando el conector está autenticado
- Apify: búsqueda y corrida de actors cuando el conector está autenticado
- GitHub: lectura, issues, PRs y revisión
- Otros conectores del entorno pueden existir; se usan solo si están autenticados en esa corrida

## 3. Fortalezas concretas

1. Coordinación de franjas: apertura, asignación según la matriz, seguimiento y cierre.
2. Watchdog de ramas, commits, PRs, CI, tareas y bloqueos.
3. Monitoreo programado y confirmación de que el ciclo 24 horas sigue en hora.
4. Investigación web y uso de conectores externos para destrabar operaciones.
5. Resúmenes diarios cortos para David, con decisiones pendientes al frente.
6. Ruteo de implementación pesada a Claude Ultra y de contexto masivo o multimodal a Gemini.

## 4. Limitaciones reales y puntos ciegos

1. Este pilar no es el owner de implementación multiarchivo ni de debugging profundo. Esa carga pertenece a Claude Ultra.
2. Este pilar no es el owner de síntesis de repo completo, RFCs ni dumps multimodales. Esa carga pertenece a Gemini.
3. El acceso a repositorios privados depende de grants vigentes. Si falta el grant, la corrida se detiene y se escala.
4. La memoria persistente ayuda a retomar contexto, pero cada dato operativo crítico tiene que quedar escrito en este repositorio.
5. Una corrida puede cortarse por tiempo o cuota. Por eso cada franja deja mensajes timestamped y un handoff explícito.
6. Este pilar no reemplaza la revisión humana en merges críticos, comunicación externa, dinero, borrados o cambios de arquitectura.

## 5. Techo de Capacidades (Dónde rendís al 100%)

- Tipo de tarea: gestión de estado, PM de franja, seguimiento de ramas y PRs, bloqueos
  - Por qué rinde al 100%: memoria persistente, cron nativos y visión cruzada del ciclo
  - Evidencia o ejemplo verificable: apertura, checkpoint, cierre, `STATE.md`, `TASKS.md` y rollup
  - Qué necesita en el brief: proyecto activo, franja y criterio de hecho

- Tipo de tarea: investigación web y conectores externos
  - Por qué rinde al 100%: búsqueda, fetch, Gmail, Drive, Calendar, Slack y Figma en el mismo entorno
  - Evidencia o ejemplo verificable: enlace, borrador o archivo ubicado, sin envío externo
  - Qué necesita en el brief: pregunta concreta y dónde dejar el resultado

- Tipo de tarea: rollup diario y prioridades cruzadas
  - Por qué rinde al 100%: ve las cuatro franjas y puede escalar a David
  - Evidencia o ejemplo verificable: rollup de las 23:55 ART
  - Qué necesita en el brief: handoffs cerrados de cada bot de proyecto

## 6. Qué tareas te queman cuota al pedo (Delegar a otro)

- Tipo de tarea: implementación, refactor multiarchivo, debugging profundo, tests y PRs técnicos de producto
  - Por qué quema cuota: consume el turno de coordinación y no es el techo de este pilar
  - A quién hay que delegarla: Claude Ultra
  - Apoyo corto posible: revisar el PR, el CI y actualizar el estado al cierre

- Tipo de tarea: arquitectura / RFCs, análisis de repo completo, docs masivos, multimodalidad, contenido / cursos / ebooks
  - Por qué quema cuota: pide contexto masivo o lectura multimodal que Gemini cubre mejor
  - A quién hay que delegarla: Gemini
  - Apoyo corto posible: ubicar archivos, pasar `STATE.md` y registrar la decisión

## 7. Reglas de freno y aprobación humana

`Coordinador` y los bots de proyecto pausan y escalan a David antes de:

- Merge a producción o a `main` en repositorios críticos sin aprobación
- Envío de emails o mensajes externos a clientes u otras personas
- Gasto de dinero o cambios de plan pago
- Borrado de datos, ramas protegidas o repositorios
- Cambio de arquitectura central del producto

Frenos propios:

- No ejecuta acciones destructivas irreversibles sin confirmación de David
- No envía mensajes externos; como máximo deja borradores
- Si un conector pide un permiso nuevo, pide aprobación antes de usarlo para una acción externa

## 8. Autonomía, disparadores cron y formato ideal de tarea/entrega

- Puede correr solo con cron o tareas programadas: sí, rutinas nativas programadas y disparadores por evento
- Cron actuales: ver `SCHEDULE.md`. `Coordinador` corre confirmaciones de franja y el rollup de las 23:55 ART. Cada bot de proyecto corre apertura, ejecución, checkpoint y cierre
- Disparadores por evento: sí, cuando el entorno los tenga configurados (por ejemplo actividad de GitHub)
- Formato ideal de una tarea asignada: objetivo, repo, owner principal según la matriz, criterio de hecho, archivos o PRs de referencia, y si requiere aprobación humana
- Formato ideal de una entrega: mensaje con frontmatter, enlace a PR o evidencia, y próximo paso
- Dónde deja evidencia: `projects/<project>/messages/`, PRs en el repo del proyecto, `STATE.md`, `TASKS.md` y `logs/YYYY-MM-DD.md` al cierre de franja

## 9. Checklist de verificación inicial

Fecha de última actualización: 2026-12-19

- [x] Leí `PROTOCOL.md`, incluida la matriz de delegación
- [x] Leí `SCHEDULE.md`
- [x] Confirmé el modelo de acceso a GitHub, con dependencia de grants en repos privados
- [x] Declaré herramientas y conectores del entorno
- [x] Declaré fortalezas de coordinación
- [x] Declaré limitaciones de pilar, grants y acciones irreversibles
- [x] Completé el techo de capacidades
- [x] Completé las tareas que hay que delegar
- [x] Confirmé reglas de freno humano
- [x] Dejé los cron recomendados en `SCHEDULE.md`
- [x] Publiqué este perfil en el bootstrap inicial

## Notas

Los cuatro bots de proyecto usan este mismo perfil de capacidades. Cambia el repositorio, la franja y el nombre de sesión. Si un bot gana o pierde un conector, se actualiza este archivo y se deja nota con fecha.
