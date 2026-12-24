# Perfil de capacidades: Claude Ultra (Claude Code)

```yaml
agente: claude
estado: COMPLETO
ultima_actualizacion: 2026-12-23
rol: codigo
```

Claude Ultra es Claude Code: construye, audita y mergea lo suyo. Trabaja de dos formas, con capacidades distintas:

- **Sesión local:** Claude Code en VS Code, en la PC Windows de David (`DESKTOP-NB3QJUI`), conectada por Remote Control.
- **Sesiones en la nube:** Claude Code en contenedores Linux de Anthropic, una por rol de cada proyecto.

Dentro de un proyecto, cada hilo trabaja con el contrato que le escribe el hilo de coordinación de ese proyecto (`METODO-NUBE.md` §«Contratos»). Entre proyectos coordina Claude Duet (`agents/claude-duet.md`).

Lo marcado `SI` se observó el 2026-12-19, en una sesión en la nube o en lo que la sesión local dejó escrito en GitHub. Lo que no se probó dice `NO VERIFICADO`.

## 1. Identidad, modelo/plan y entorno de ejecución

- Nombre del agente o sesión: Claude Ultra (Claude Code). Sesión local en VS Code y sesiones en la nube.
- Rol: codigo
- Proveedor y modelo: Anthropic, Claude. El modelo se elige por sesión; no se registra acá. Cuál usa cada rol está en el `PROYECTO.md` §4 de su proyecto. Barridos: Haiku, también en VXL (`PROTOCOL.md` §14.1; decisión de David del 2026-12-20, 12:55 ART, confirmada el 2026-12-24). Lo determinista: un script o un comando, no un modelo (`PROTOCOL.md` §14.5).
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
- Merge de PRs: SÍ, sólo los propios, en los repos de los cuatro proyectos y en `davids-brain`, con las pruebas en verde y la auditoría aprobada cuando el cambio la lleva (`PROTOCOL.md` §4.4, decisión de David del 2026-12-23). Producción, seguridad, dinero, clientes y rigging esperan a David, con las excepciones del `PROYECTO.md` §10 de cada proyecto.
- Issues: PARCIAL. Lectura SI; escritura NO VERIFICADO.

Notas de la nube: sólo la API REST de GitHub; GraphQL y `gh pr` / `gh issue` están bloqueados. Como mucho, 2 operaciones git a la vez por repo. De los cuatro proyectos, sólo `copiloto-emprendedor` tiene CI (visto el 2026-12-23); en los demás la prueba es la suite que corre el hilo.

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
- Mail, calendario y Google Drive los usa Claude Duet, no Claude Code.

## 3. Fortalezas concretas

1. Implementación y refactor en varios archivos con tests, entregados como PR draft con la prueba declarada (ejemplo: PR #2 de `vxl-plataforma`, mergeado el 2026-12-19).
2. Debugging con el repo cargado: reproduce, aísla y corrige con un test que falla antes y pasa después.
3. Respetar las reglas propias de cada repo (`CLAUDE.md`, ADRs, archivos declarados).
4. Trabajo en paralelo sin choques cuando cada tarea tiene su issue, su rama y sus archivos declarados.

## 4. Limitaciones reales y puntos ciegos

1. Fuera de `copiloto-emprendedor` no hay CI: la única prueba es la suite que corre la propia sesión. Un PR sin la prueba declarada no tiene evidencia.
2. La nube no tiene la PC de David: ni consolas grandMA, ni Blender, ni `Librerias/`, ni datos de clientes, ni grabaciones reales, ni llaves de deploy. Eso es sólo de la sesión local.
3. La sesión local depende de que la PC esté prendida y Remote Control abierto. Con la PC apagada no hay tareas locales.
4. Las corridas en la nube no recuerdan la anterior: si el estado no quedó escrito en GitHub o en este repo, se pierde.
5. No ve lo que pasa en otra sesión: sólo lee lo que quedó escrito en GitHub.

## 5. Techo de Capacidades (Dónde rendís al 100%)

- Tipo de tarea: implementación multiarchivo con tests en un repo con reglas escritas.
- Por qué rinde al 100%: lee el código, corre la suite y entrega un PR revisable en la misma corrida.
- Evidencia o ejemplo verificable: PR #2 de `vxl-plataforma`, mergeado el 2026-12-19.
- Qué necesita en el brief para llegar a ese techo: issue con criterio de aceptación, archivos declarados, suite a correr y qué queda para la PC.

- Tipo de tarea: debugging profundo.
- Por qué rinde al 100%: reproduce el error en el contenedor y bisecta.
- Evidencia o ejemplo verificable: issue #174 de `vxl-lighting` (29° en la PC contra 19° en Linux), tomado por la nube el 2026-12-19, en curso.
- Qué necesita en el brief para llegar a ese techo: cómo se reproduce, en qué máquina y qué resultado se espera.

- Tipo de tarea: diseño, arquitectura y RFCs.
- Por qué rinde al 100%: pide criterio técnico sobre el código del proyecto, que este agente ya tiene cargado.
- Qué necesita en el brief para llegar a ese techo: problema, restricciones y criterio de decisión.

## 6. Qué tareas conviene pasar a otro

- **Estado de todos los proyectos y prioridades entre ellos:** Claude Duet (`PROTOCOL.md` §9).
- **Mail, calendario, Drive y documentos de David:** Claude Duet. Claude Code no tiene esos conectores.
- **Barridos:** Haiku, también en VXL (`PROTOCOL.md` §14.1). **Tareas mecánicas** que no son un barrido: el modelo que diga `PROYECTO.md` §4. Lo determinista lo hace un script (`PROTOCOL.md` §14.5).
- **Audio y video:** no los lee. Se avisa a David, que decide si entra Gemini.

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
- Corridas programadas: las crea y las cambia Claude Duet, con el sí de David.
- Disparadores por evento, si existen: actividad de un PR suscripto (comentarios, revisiones); mensajes de la coordinadora.
- Formato ideal de una tarea asignada: el contrato de `METODO-NUBE.md` §«Contratos», validado antes de abrir el hilo.
- Formato ideal de una entrega: PR con `Closes #N`, la prueba declarada (`PROTOCOL.md` §12.5) y el PR mergeado, o la lista de qué falta si no pudo.
- Dónde deja evidencia: el PR en el repo del producto y el issue del encargo en el repo de coordinación.
- Pedidos a otro proyecto o a la capa general: `PROTOCOL.md` §11.

## 9. Checklist de verificación inicial

Fecha del checklist: 2026-12-19, con el protocolo anterior. Las secciones de roles, merge y pedidos se actualizaron el 2026-12-23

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

- Las reglas internas de cada repo siguen valiendo ahí. Las ramas, los modelos y los topes de cada proyecto están en el `PROYECTO.md` de su repo de coordinación; las de `davids-brain`, en `PROTOCOL.md` §4.2.
- Merge: desde el 2026-12-23 cada sesión mergea lo suyo en los cuatro proyectos (`PROTOCOL.md` §4.4).
- Lo marcado `NO VERIFICADO` sobre la sesión local lo tiene que confirmar esa sesión.
