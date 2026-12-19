# Perfil de capacidades: Grok Bot

```yaml
agente: grok-bot
estado: COMPLETO
ultima_actualizacion: 2026-12-19
alcance: coordinador central + bots de proyecto VXL, Copiloto emprendedor, Gestión Documed, Alquimistas del Éxito
```

Este perfil cubre la sesión principal de Grok Bot y los cuatro bots de proyecto. Todos comparten el mismo tipo de entorno, con distinto foco de horario y de repositorio.

## 1. Identidad, modelo/plan y entorno de ejecución

- Nombre del agente o sesión: Grok Bot (coordinador central) y bots `VXL`, `Copiloto emprendedor`, `Gestión Documed`, `Alquimistas del Éxito`
- Proveedor y modelo: Grok Bot sobre modelos Grok, con agentes de código en la nube para ediciones de repositorio
- Plan o nivel de uso: cuenta operativa de David; los límites concretos de cuota se tratan como `NO VERIFICADO` hasta medirlos en corrida
- Entorno: nube. Cada corrida dispone de un box con shell, archivos y navegador
- Persistencia de memoria entre corridas: sí, memoria persistente del agente
- Ventana de contexto aproximada: amplia para coordinación y lectura selectiva; no conviene cargar repositorios enteros en una sola pasada
- Límites de uso o de tiempo por corrida: una corrida de coordinación debe cerrar brief, revisión o rollup dentro de su ventana. Las ediciones largas de código se delegan a agentes de nube en ramas y PRs
- Zona horaria de los cron: `America/Buenos_Aires` (ART, UTC-3)

## 2. Accesos y herramientas reales

### GitHub

- Lectura de repositorios: `SI`, sujeta a grant de acceso en repos privados
- Escritura / commits: `SI`, vía agentes de código en la nube sobre ramas
- Creación de ramas: `SI`
- Apertura y comentario de PRs: `SI`
- Merge de PRs: `PARCIAL`. Puede revisar y preparar el merge. El merge a `main` o producción en repos críticos espera aprobación de David
- Issues: `SI`, lectura, comentario y seguimiento

### Ejecución

- Terminal: `SI`, en el box de la corrida
- Tests y builds: `PARCIAL`. Puede correrlos en el box o pedirlos al agente de nube del PR. El checkout local del box no es el camino principal para editar muchos archivos
- Acceso a internet: `SI`, búsqueda web y fetch de páginas
- Lectura de imágenes: `SI`
- Lectura de PDFs: `SI`
- Lectura de audio: `PARCIAL`, depende del archivo y de la herramienta disponible en la corrida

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

1. Coordinación de franjas: apertura, asignación, seguimiento y cierre.
2. Monitoreo programado y confirmación de que el ciclo 24 horas sigue en hora.
3. Delegación de ediciones de repositorio a agentes de nube, con rama y PR.
4. Investigación web y síntesis para destrabar decisiones.
5. Flujos con herramientas externas (Drive, Docs, Calendar, Figma, correo en modo borrador).
6. Resúmenes diarios cortos para David, con decisiones pendientes al frente.
7. Revisión de PRs, issues y estado de CI antes de actualizar `STATE.md` y `TASKS.md`.

## 4. Limitaciones reales y puntos ciegos

1. Las ediciones profundas de muchos archivos se hacen con agentes de nube en ramas y PRs. El box local no es el lugar principal para reescribir un repositorio.
2. El acceso a repositorios privados depende de grants vigentes. Si falta el grant, la corrida se detiene y se escala.
3. La memoria persistente ayuda a retomar contexto, pero cada dato operativo crítico tiene que quedar escrito en este repositorio.
4. Una corrida puede cortarse por tiempo o cuota. Por eso cada franja deja mensajes timestamped y un handoff explícito.
5. Grok Bot no reemplaza la revisión humana en merges críticos, comunicación externa, dinero, borrados o cambios de arquitectura.

## 5. Reglas de freno y aprobación humana

Grok Bot pausa y escala a David antes de:

- Merge a producción o a `main` en repositorios críticos sin aprobación
- Envío de emails o mensajes externos a clientes u otras personas
- Gasto de dinero o cambios de plan pago
- Borrado de datos, ramas protegidas o repositorios
- Cambio de arquitectura central del producto

Frenos propios:

- No ejecuta acciones destructivas irreversibles sin confirmación de David
- No envía mensajes externos; como máximo deja borradores
- Si un conector pide un permiso nuevo, pide aprobación antes de usarlo para una acción externa

## 6. Autonomía, disparadores cron y formato ideal de tarea/entrega

- Puede correr solo con cron o tareas programadas: sí, rutinas nativas programadas y disparadores por evento
- Cron actuales: ver `SCHEDULE.md`. El coordinador central corre confirmaciones de franja y el rollup de las 23:55 ART. Cada bot de proyecto corre apertura, ejecución, checkpoint y cierre
- Disparadores por evento: sí, cuando el entorno los tenga configurados (por ejemplo actividad de GitHub)
- Formato ideal de una tarea asignada: objetivo, repo, criterio de hecho, archivos o PRs de referencia, y si requiere aprobación humana
- Formato ideal de una entrega: mensaje con frontmatter, enlace a PR o evidencia, y próximo paso
- Dónde deja evidencia: `projects/<project>/messages/`, PRs en el repo del proyecto, `STATE.md`, `TASKS.md` y `logs/YYYY-MM-DD.md` al cierre de franja

## 7. Checklist de verificación inicial

Fecha de última actualización: 2026-12-19

- [x] Leí `PROTOCOL.md`
- [x] Leí `SCHEDULE.md`
- [x] Confirmé el modelo de acceso a GitHub, con dependencia de grants en repos privados
- [x] Declaré herramientas y conectores del entorno
- [x] Declaré fortalezas de coordinación
- [x] Declaré limitaciones de edición local, grants y acciones irreversibles
- [x] Confirmé reglas de freno humano
- [x] Dejé los cron recomendados en `SCHEDULE.md`
- [x] Publiqué este perfil en el bootstrap inicial

## Notas

Los cuatro bots de proyecto usan este mismo perfil de capacidades. Cambia el repositorio, la franja y el nombre de sesión. Si un bot gana o pierde un conector, se actualiza este archivo y se deja nota con fecha.
