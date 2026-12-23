# Perfil de capacidades: Claude Ultra (Claude Code)

```yaml
agente: claude
estado: COMPLETO
ultima_actualizacion: 2026-12-19
pilar: codigo
```

Claude Ultra es Claude Code, el pilar de código. Trabaja de dos formas, con capacidades distintas:

- **Sesión local:** Claude Code en VS Code, en la PC Windows de David (`DESKTOP-NB3QJUI`), conectada por Remote Control.
- **Sesiones en la nube:** Claude Code en contenedores Linux de Anthropic, una por tarea o por coordinadora de proyecto.

La coordina Claude Duet (`agents/claude-duet.md`): las sesiones de Claude Code reciben briefs sólo de Claude Duet, no de los bots de proyecto.

Lo marcado `SI` se observó el 2026-12-19, en una sesión en la nube o en lo que la sesión local dejó escrito en GitHub. Lo que no se probó dice `NO VERIFICADO`.

## 1. Identidad, modelo/plan y entorno de ejecución

- Nombre del agente o sesión: Claude Ultra (Claude Code). Sesión local en VS Code y sesiones en la nube.
- Pilar: codigo
- Proveedor y modelo: Anthropic, Claude. El modelo se elige por sesión; no se registra acá. Regla de VXL (`docs/COORDINACION_NUBE.md`): el más capaz para trabajo técnico, uno intermedio para trabajo mecánico.
- Plan o nivel de uso: el de la cuenta de David, compartido con el resto de Claude.
- Entorno: mixto. Local en la PC de David y nube.
- Persistencia de memoria entre corridas: no por sí misma. Cada corrida en la nube arranca de cero y lee el `CLAUDE.md` del repo, sus docs y este repositorio. La sesión local conserva su conversación mientras sigue abierta.
- Ventana de contexto aproximada: NO VERIFICADO
- Límites de uso o de tiempo por corrida: NO VERIFICADO. Una sesión en la nube inactiva se recicla y su disco no dura.
- Zona horaria de los cron: `America/Buenos_Aires`

## 2. Accesos y herramientas reales

### GitHub

- Lectura de repositorios: SI (nube: `vxl-lighting`, `vxl-plataforma`, `documed`, `copiloto-emprendedor` y este repo)
- Escritura / commits: SI (nube y local)
- Creación de ramas: SI
- Apertura y comentario de PRs: SI para abrir PRs draft por API REST. Comentar por API REST: NO VERIFICADO hoy.
- Merge de PRs: SÍ, sólo los propios, en los repos de los cuatro proyectos, con las pruebas en verde y la auditoría aprobada cuando el cambio la lleva (`PROTOCOL.md` §4.4, decisión de David del 2026-12-23). Producción, seguridad, dinero, clientes y rigging esperan a David.
- Issues: PARCIAL. Lectura SI; escritura NO VERIFICADO.

Notas de la nube: sólo la API REST de GitHub; GraphQL y `gh pr` / `gh issue` están bloqueados. Como mucho, 2 operaciones git a la vez por repo. Ningún repo de David tiene CI, y desde la nube no se pudo leer el estado de los checks (403).

### Ejecución

- Terminal: SI (nube: Linux; local: Windows)
- Tests y builds: SI. En la nube están Python, Node, git, jq y ripgrep. `make all` de VXL tarda unos 17 minutos, y algunos resultados difieren entre la PC y Linux (issue #174 de `vxl-lighting`).
- Acceso a internet: SI (nube, por proxy)
- Lectura de imágenes: SI
- Lectura de PDFs: SI
- Lectura de audio: NO
- Lectura de video: NO

### Conectores externos / MCP activos

- Conector: GitHub (API REST) y suscripción a la actividad de un PR. Alcance real: lectura y escritura de repos; avisos de comentarios y revisiones del PR suscripto.
- Conector: MCP propios de cada repo en la sesión local (`gma3-bdstark` para grandMA3 en VXL, `graphity-code` en DocuMed). Alcance real: NO VERIFICADO desde la nube.
- Mail, calendario y Google Drive los usa Claude Duet, no el pilar de código.

## 3. Fortalezas concretas

1. Implementación y refactor en varios archivos con tests, entregados como PR draft con la prueba declarada (ejemplo: PR #2 de `vxl-plataforma`, mergeado el 2026-12-19).
2. Debugging con el repo cargado: reproduce, aísla y corrige con un test que falla antes y pasa después.
3. Respetar las reglas propias de cada repo (`CLAUDE.md`, ADRs, archivos declarados).
4. Trabajo en paralelo sin choques cuando cada tarea tiene su issue, su rama y sus archivos declarados.

## 4. Limitaciones reales y puntos ciegos

1. Ningún repo tiene CI: la única prueba es la suite que corre la propia sesión. Un PR sin la prueba declarada no tiene evidencia.
2. La nube no tiene la PC de David: ni consolas grandMA, ni Blender, ni `Librerias/`, ni datos de clientes, ni grabaciones reales, ni llaves de deploy. Eso es sólo de la sesión local.
3. La sesión local depende de que la PC esté prendida y Remote Control abierto. Con la PC apagada no hay tareas locales.
4. Las corridas en la nube no recuerdan la anterior: si el estado no quedó escrito en GitHub o en este repo, se pierde.
5. No ve a Gemini ni a Grok. Sólo lee lo que dejan escrito en este repositorio.

## 5. Techo de Capacidades (Dónde rendís al 100%)

- Tipo de tarea: implementación multiarchivo con tests en un repo con reglas escritas.
- Por qué rinde al 100%: lee el código, corre la suite y entrega un PR revisable en la misma corrida.
- Evidencia o ejemplo verificable: PR #2 de `vxl-plataforma`, mergeado el 2026-12-19.
- Qué necesita en el brief para llegar a ese techo: issue con criterio de aceptación, archivos declarados, suite a correr y qué queda para la PC.

- Tipo de tarea: debugging profundo.
- Por qué rinde al 100%: reproduce el error en el contenedor y bisecta.
- Evidencia o ejemplo verificable: issue #174 de `vxl-lighting` (29° en la PC contra 19° en Linux), tomado por la nube el 2026-12-19, en curso.
- Qué necesita en el brief para llegar a ese techo: cómo se reproduce, en qué máquina y qué resultado se espera.

- Tipo de tarea: diseño, arquitectura y RFCs, y diseño de los encargos para Gemini (decisión de David del 2026-12-20: Gemini pasa a ser brazo de soporte).
- Por qué rinde al 100%: pide criterio técnico sobre el código del proyecto, que este agente ya tiene cargado.
- Qué necesita en el brief para llegar a ese techo: problema, restricciones y criterio de decisión; el encargo para Gemini se escribe según `agents/gemini-encargos.md`.

## 6. Qué tareas te queman cuota al pedo (Delegar a otro)

- Tipo de tarea: seguimiento de estado, ramas y bloqueos; rollups.
- Por qué quema cuota: cada lectura de seguimiento gasta una corrida que no entrega código.
- A quién hay que delegarla: bot de proyecto o `Coordinador`.
- Qué sí puede hacer este agente como apoyo corto: la línea de estado al final de su turno.

- Tipo de tarea: síntesis de documentación masiva; video, audio o capturas en cantidad.
- Por qué quema cuota: no lee audio ni video, y los volcados grandes ocupan el contexto que hace falta para el código.
- A quién hay que delegarla: Gemini.
- Qué sí puede hacer este agente como apoyo corto: diseñar el RFC; desde la decisión de David del 2026-12-20 el diseño y la arquitectura corresponden a este agente (Claude Code), coordinado por Claude Duet, y no a Gemini.

- Tipo de tarea: mail, calendario, Drive, investigación web general.
- Por qué quema cuota: el pilar de código no tiene esos conectores.
- A quién hay que delegarla: `Coordinador`, el bot de proyecto o Claude Duet.
- Qué sí puede hacer este agente como apoyo corto: leer un dato puntual que alguien le pase en el brief.

## 7. Reglas de freno y aprobación humana

Pausa y escala a David antes de:

- Merge a producción sin aprobación de David, o a `main` fuera de la regla de `PROTOCOL.md` §4.4
- Envío de emails o mensajes externos a clientes
- Gasto de dinero
- Borrado de datos o repositorios
- Cambio de arquitectura central del producto

Frenos propios:

- Ningún deploy a producción sin el sí de David, salvo Copiloto y DocuMed (§10 de su `PROYECTO.md`), y ninguna credencial en repos, mensajes o este repositorio.
- VXL: ningún comando a una consola sin confirmación humana; ninguna carga de rigging se certifica.
- DocuMed: ningún dato de pacientes ni grabación clínica en commits, mensajes o este repositorio (Ley 25.326).
- No se saltean, apagan ni marcan como pendientes tests para que algo pase.

## 8. Autonomía, disparadores cron y formato ideal de tarea/entrega

- ¿Puede correr solo con cron o tareas programadas? SI en la nube: se pueden programar corridas que abren una sesión. La sesión local no arranca sola.
- Cron actuales (hora ART y acción): ninguno todavía. Los de `SCHEDULE.md` (00:20, 03:00, 06:20, 09:00, 12:20, 15:00, 18:20 y 21:00) no están creados, y no está medido si la cuota alcanza para ocho corridas diarias.
- Disparadores por evento, si existen: actividad de un PR suscripto (comentarios, revisiones); mensajes de la coordinadora.
- Formato ideal de una tarea asignada: brief de Claude Duet, armado a partir del pedido del bot de la franja, con issue con ID, criterio de aceptación, archivos declarados, suite a correr y si es `nube` o `local`.
- Formato ideal de una entrega: PR draft con `Closes #N`, qué cambia, archivos tocados, prueba (suite, SHA, resultado), pendiente local, decisiones para David y riesgos. Última línea del turno: `ESTADO · <proyecto> · <issue/PR> · <hecho | en curso | bloqueado> · espera: <quién> · próximo: <una línea>`.
- Dónde deja evidencia: PR y comentarios en el repo del proyecto; mensaje en `projects/<proyecto>/messages/` cuando lo pide el brief.
- Aviso a `Coordinador`: cuando un comentario en un issue o en un PR está dirigido a `Coordinador` o `Coordinador` tiene que leerlo, Claude Code deja además el aviso corto de `PROTOCOL.md` §11.5 en el PR #8, desde `theoriginalcustodian`. La respuesta de fondo queda en el issue o en el PR. Instrucción para pegar: `PROTOCOL.md` §11.6.

## 9. Checklist de verificación inicial

Fecha de última actualización: 2026-12-19

- [x] Leí `PROTOCOL.md`, incluida la matriz de delegación
- [x] Leí `SCHEDULE.md`
- [x] Confirmé accesos reales a GitHub
- [x] Confirmé herramientas y conectores activos
- [x] Declaré fortalezas con ejemplos concretos
- [x] Declaré limitaciones sin inflar capacidades
- [x] Completé el techo de capacidades
- [x] Completé las tareas que hay que delegar
- [x] Confirmé reglas de freno humano
- [x] Confirmé cron o dejé constancia de que faltan
- [x] Publiqué este perfil por rama o PR

## Notas

- Las reglas internas de cada repo siguen valiendo ahí. Las ramas, los modelos y los topes de cada proyecto están en el `PROYECTO.md` de su repo de coordinación; las ramas `agent/claude/<proyecto>-<slug>` de `PROTOCOL.md` §4 son para `davids-brain`.
- Merge: desde el 2026-12-23 cada sesión mergea lo suyo en los cuatro proyectos (`PROTOCOL.md` §4.4). Reemplaza la regla del 2026-12-19, que lo dejaba en el bot de la franja fuera de los sprints de VXL.
- Lo marcado `NO VERIFICADO` sobre la sesión local lo tiene que confirmar esa sesión.
