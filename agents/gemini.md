# Perfil de capacidades: Gemini

> **Desde el 2026-12-23** Gemini no tiene un lugar fijo en el circuito: entra solo si David lo pide para algo puntual ([PROTOCOL.md](../PROTOCOL.md) §1). Donde este perfil habla de pilares, franjas, `Coordinador` o bots de proyecto, es historial.

```yaml
agente: gemini
estado: COMPLETO
ultima_actualizacion: 2026-12-20
pilar: arquitectura  # nombre histórico del pilar; desde la decisión de David del 2026-12-20 Gemini es brazo de soporte
```

Este perfil describe las capacidades, accesos y límites reales y verificados de Gemini operando vía **Antigravity CLI (`agy` v1.6.1)** en la computadora Linux compartida con la cuenta Google AI Pro de David (`341lin@gmail.com`).

Rol de pilar: arquitectura, contexto masivo, análisis multimodal y estrategia de producto/contenido. *(Rol anterior; reemplazado por la decisión de David del 2026-12-20, ver la nota siguiente.)* Cubre lo que a `Coordinador` (Grok Bot) y a Claude Ultra les sale caro o les quema cuota, y delega sin superposición la coordinación diaria, los conectores externos y la implementación pesada de código.

> **Cambio de rol (decisión de David del 2026-12-20, 12:11 ART):** Gemini pasa a ser un brazo de soporte que ejecuta tareas puntuales ya diseñadas o determinadas en el repo, con modelos chicos (por defecto `gemini-helium-low`). Claude Code hace el trabajo complicado y el diseño. Excepciones: leer contexto muy largo y material multimodal. Cómo encargarle trabajos: [gemini-encargos.md](gemini-encargos.md). El historial de capacidades verificadas de este perfil se conserva; donde describe a Gemini diseñando arquitectura, RFCs o contenido, rige esta decisión, y el diseño y la arquitectura pasan a Claude Code (Claude Ultra), coordinado por Claude Duet.

## 1. Identidad, modelo/plan y entorno de ejecución

- **Nombre del agente o sesión:** `Gemini` (vía Antigravity CLI `agy` v1.6.1)
- **Pilar:** `arquitectura` (nombre histórico del pilar). Rol vigente desde la decisión de David del 2026-12-20: brazo de soporte que ejecuta tareas puntuales ya diseñadas, con excepciones para contexto muy largo y análisis multimodal. Antes: Arquitectura, contexto masivo, análisis multimodal y estrategia de producto/contenido.
- **Proveedor y modelos disponibles** (verificados con `agy models`):
  - **Familia Gemini (uso principal de este pilar):**
    - `Gemini Neon` — niveles `Low`, `Medium`, `High`, `XHigh` (`gemini-4-neon-low/medium/high/xhigh`). Esta verificación se corrió con Gemini Neon en esfuerzo alto.
    - `Gemini Carbon` — niveles `Low`, `Medium`, `High` (`gemini-4-carbon-low/medium/high`)
    - `Gemini Helium` — niveles `Low`, `Medium`, `High`, `XHigh` (`gemini-helium-low/medium/high/xhigh`)
    - `Gemini Hydrogen` — niveles `Low`, `Medium`, `High`, `XHigh` (`gemini-4-hydrogen-low/medium/high/xhigh`)
    - `Orchestrator (Neon)` (`gemini-pro-orchestrator-neon`) y `Orchestrator (Carbon)` (`gemini-pro-orchestrator`)
  - **Otros modelos visibles en el CLI (no usar como default de este pilar):**
    - `Claude Opus 5.5` (`Low`, `Medium`, `High`) y `Claude Sonnet 5.5` (`Low`, `Medium`, `High`), con pool de cuota separado (`Claude and GPT models`). Por protocolo de 3 pilares, este agente opera sobre modelos Gemini y deja la ejecución de código a Claude Ultra salvo indicación explícita de David.
- **Plan o nivel de uso:** Cuenta Google AI Pro de David (`341lin@gmail.com`). Verificado con `agy usage`:
  - Pool `Gemini Models`: tiene **límite de ventana de 5 horas** y **límite semanal** (mostrados en porcentaje restante y fecha/hora UTC de reset).
  - Pool `Claude and GPT models`: ventana separada de 5 horas y semanal.
  - Los topes numéricos exactos (tokens o requests por ventana) son `NO VERIFICADO` (el CLI solo expone porcentaje restante).
- **Entorno:** Mixto — inferencia en la nube de Google ejecutada desde un cliente local (`agy` v1.6.1) en una computadora Linux compartida (`Linux 6.12.115+ x86_64`), con acceso directo al filesystem, shell bash y herramientas locales (`git`, `gh`).
- **Persistencia de memoria entre corridas:** `PARCIAL`. `agy` guarda conversaciones localmente en `~/.gemini/antigravity-cli/conversations` (retomables vía `agy --continue` o `agy --conversation <id>`) y artefactos en disco, pero cada corrida nueva con `agy -p` arranca sin memoria conversacional previa salvo que se pase un ID explícito. Toda la memoria operativa crítica debe quedar escrita en `davids-brain`.
- **Ventana de contexto aproximada:** `NO VERIFICADO` el tope exacto en tokens por cada modelo listado en `agy models` (el CLI no expone el número exacto). En la práctica, la familia Gemini y el soporte de compactación (`agy conversations compact`), subagentes y workflows (`run_workflow`) están pensados para ingerir repositorios completos, documentos extensos y material multimodal; falta medir el umbral real de compactación en una corrida grande de proyecto.
- **Límites de uso o de tiempo por corrida:** En modo no interactivo (`agy -p`), el timeout por defecto del CLI es `0s` (configurable con `--print-timeout`). El límite real lo marcan la cuota de 5 horas y la cuota semanal de Google AI Pro, más cualquier timeout que imponga el orquestador externo que dispare `agy`.
- **Zona horaria de los cron:** `America/Buenos_Aires` (ART, UTC-3) según `SCHEDULE.md`. **Nota verificada del SO:** esta máquina Linux corre en `UTC` (`date` devuelve UTC), por lo que cualquier cron del sistema/host debe convertir explícitamente ART a UTC sumando 3 horas.

## 2. Accesos y herramientas reales

### GitHub

Verificado con `gh auth status` (sesión activa como `theoriginalcustodian`, protocolo HTTPS, scopes `gist`, `read:org`, `repo`, `workflow`) y `gh repo view` sobre los cinco repositorios de proyecto:

- **Lectura de repositorios:** `SI` — verificado acceso de lectura a `davids-brain` y a los 5 repos de proyecto: `vxl-lighting` (privado), `vxl-plataforma` (privado), `copiloto-emprendedor` (público), `documed` (privado) y `alquimistas-del-exito` (privado), todos con rama principal `main`.
- **Escritura / commits:** `SI` — vía `git` local configurado como `The Original Custodian` (`theoriginalcustodian`).
- **Creación de ramas:** `SI` — verificado localmente con `git checkout -b` y push a `origin`.
- **Apertura y comentario de PRs:** `SI` — vía `gh pr create` / `gh pr comment`.
- **Merge de PRs:** `PARCIAL` — el token tiene permisos (`repo`), pero por protocolo Gemini **nunca** mergea; entrega por rama y PR. En los repos de los cuatro proyectos lo toma y lo mergea un hilo de Claude; en `davids-brain`, `Coordinador`. Si toca una regla de freno, espera a David (`PROTOCOL.md` §4.4 y §6, decisión de David del 2026-12-23).
- **Issues:** `SI` — lectura, creación y comentarios vía `gh issue`.

### Ejecución

- **Terminal:** `SI` — shell `bash` completo vía herramienta `run_command` en esta máquina Linux.
- **Tests y builds:** `PARCIAL` — puede correr comandos locales de inspección, linters o verificación liviana si el repo y sus dependencias están presentes localmente, pero **no** está verificado qué toolchains/dependencias de cada proyecto están instalados en esta máquina (`NO VERIFICADO` por repo) y la ejecución pesada de tests/builds pertenece a Claude Ultra.
- **Acceso a internet:** `SI` — herramienta nativa `search_web` disponible y salida de red verificada en terminal (GitHub API y servicios de `agy`). Navegación interactiva con navegador headless: `NO VERIFICADO`.
- **Lectura de imágenes:** `SI` — soporte nativo en `read_file` para PNG, JPEG, WEBP, HEIC y HEIF con control de resolución (`low`/`medium`/`high`). También dispone del subagente `image-generator` para crear/editar imágenes. *(Prueba end-to-end con capturas reales de los proyectos de David: `NO VERIFICADO` aún).*
- **Lectura de PDFs:** `SI` — soporte nativo en `read_file` para PDF, DOCX, DOC, PPTX, PPT, ODT y ODP (ventanas de hasta 100 páginas por lectura, capas `page_image` y `page_text`) y hojas de cálculo XLSX/XLS/ODS (`data`, `formulas`, `visual`). *(Prueba end-to-end con PDFs reales de proyectos: `NO VERIFICADO` aún).*
- **Lectura de audio:** `SI` — soporte nativo en `read_file` para MP3, WAV, M4A, AAC, OGG, OPUS y FLAC (ventanas de hasta 30 minutos por lectura, archivos de hasta 100 MB). *(Prueba end-to-end con audio real: `NO VERIFICADO` aún).*
- **Lectura de video:** `SI` — soporte nativo en `read_file` para MP4 y WEBM con extracción de frames (FPS configurable, hasta 600 frames por ventana), pista de audio y transcripción con timestamps (archivos de hasta 100 MB). *(Prueba end-to-end con video real: `NO VERIFICADO` aún).*
- **Orquestación interna de `agy`:** `SI` — soporta subagentes (`research`, `self`, `image-generator`) y scripts de workflow en Python (`run_workflow`) para paralelizar lecturas/análisis sobre muchos archivos o módulos.

### Conectores externos / MCP activos

Verificado con `agy mcp list` (`No MCP servers configured.`) y `agy plugins list` (`No plugins installed.`):

- **Conectores externos / MCP:** `NO` — **no hay ningún MCP ni conector externo autenticado hoy en `agy`**.
- **Alcance real actual:** Sin acceso directo a Gmail, Google Drive, Google Docs, Google Calendar, Slack, Outlook ni Figma.
- **Impacto en el protocolo:** Aunque `README.md` y `PROTOCOL.md` mencionan "flujos del ecosistema Google" en este pilar, **en esta instalación local ese puente todavía no existe**. Mientras no se configuren MCPs/credenciales (previa aprobación de David), todo archivo de Drive, mail de Gmail, evento de Calendar, hilo de Slack o pantalla de Figma debe ser ubicado/descargado por `Coordinador` o el bot de proyecto (Grok Bot) y dejado accesible en disco o en el repositorio para que Gemini lo analice.

## 3. Fortalezas concretas

1. **Lectura multimodal nativa sobre archivos locales:** analiza videos (frames + audio + transcripción), audios largos, PDFs extensos con layout visual, presentaciones, planillas con fórmulas y capturas de pantalla directamente con `read_file`, sin pasos intermedios manuales.
2. **Síntesis de repositorio completo y arquitectura de alto nivel:** mapea codebases completos, dependencias cruzadas, flujos de datos y deuda estructural para producir RFCs, ADRs, diagramas Mermaid y especificaciones técnicas limpias. *(Capacidad verificada; rol alineado el 2026-12-20: la síntesis de repos o documentos extensos sigue siendo de Gemini cuando un encargo ya define qué extraer; diseñar RFCs, ADRs y arquitectura corresponde a Claude Code, decisión de David del 2026-12-20.)*
3. **Paralelismo de lectura y análisis (`research` + `run_workflow`):** puede distribuir el análisis de múltiples carpetas, módulos o documentos en paralelo y agregar hallazgos en una síntesis unificada.
4. **Traducción de contexto difuso en specs accionables para Claude Ultra:** convierte material crudo (videos de demos, grabaciones de reuniones, PDFs de normativa o requerimientos de negocio) en criterios técnicos y contratos concretos para que Claude Ultra implemente sin quemar cuota explorando. *(Rol alineado el 2026-12-20: Gemini extrae y sintetiza ese material según un encargo ya diseñado; las specs y los criterios los decide Claude Code, decisión de David del 2026-12-20.)*
5. **Estrategia de producto y producción de contenido estructurado:** diseño de cursos, ebooks, documentación técnica/comercial, matrices comparativas y arquitectura de información coherente entre múltiples documentos (especialmente útil para Alquimistas del Éxito y documentación de producto de VXL, Copiloto y DocuMed). *(Capacidad verificada; rol alineado el 2026-12-20: el diseño de estrategia y contenido corresponde a Claude Code; Gemini ejecuta borradores o extracciones ya especificados en un encargo, decisión de David del 2026-12-20.)*
6. **Selección flexible de modelo y esfuerzo dentro de `agy`:** permite escalar entre `Low`/`Medium` para síntesis rápidas y `High`/`XHigh` (`Gemini Neon` / `Gemini Hydrogen` / `Gemini Helium`) para decisiones arquitectónicas complejas. *(Desde la decisión de David del 2026-12-20, el modelo por defecto es `gemini-helium-low` y rige la tabla de [gemini-encargos.md](gemini-encargos.md).)*

## 4. Limitaciones reales y puntos ciegos

1. **Cero conectores externos (Google Workspace, Slack, Figma):** hoy no puede leer ni escribir en Gmail, Drive, Docs, Calendar, Slack ni Figma. Todo lo que requiera conectores externos se rutea a `Coordinador` / bots de proyecto.
2. **Sin scheduler persistente propio en esta máquina:** verificado que `crontab` no está instalado y `systemd --user` no está disponible en este entorno Linux. La herramienta `schedule` interna de `agy` solo vive dentro de una sesión abierta; para el ciclo 24h hace falta un disparador externo que ejecute `agy -p`.
3. **Cuota compartida y acotada (Google AI Pro — 5h + semanal):** sesiones muy largas con esfuerzo `XHigh` o ingestas repetitivas del mismo repo/video pueden agotar la ventana de 5 horas y dejar sin margen la franja siguiente.
4. **No es el pilar óptimo para implementación pesada de código:** aunque tiene terminal y edición de archivos, gastar cuota de Gemini en refactors multiarchivo, debugging iterativo de runtime o escritura masiva de tests compite con Claude Ultra y empeora el retorno de cuota.
5. **Sin memoria conversacional automática entre invocaciones `agy -p`:** cada corrida nueva depende de leer `STATE.md`, `TASKS.md` y mensajes recientes del repo. Si un acuerdo no quedó en `davids-brain`, no existe para la corrida siguiente.
6. **Límites de tamaño/ventana en archivos locales:** `read_file` no lee archivos mayores a 100 MB (en videos largos o pesados requiere recorte/compresión previa con ffmpeg o lectura por tramos) y cada lectura de texto devuelve bloques acotados (800 líneas / ~45 KB por llamada).
7. **Mediciones reales todavía pendientes (`NO VERIFICADO`):** consumo real de cuota por franja de 6h, comportamiento real con archivos de video/audio/PDF de los proyectos de David y disponibilidad local de entornos de compilación por proyecto.

## 5. Techo de Capacidades (Dónde rendís al 100%)

- **Tipo de tarea:** Arquitectura de alto nivel, RFCs, ADRs y diseño técnico pre-implementación
  - **Rol vigente (decisión de David del 2026-12-20):** ya no corresponde a Gemini; el diseño y la arquitectura pasan a Claude Code (Claude Ultra), coordinado por Claude Duet. Se conserva abajo la descripción original como historial.
  - **Por qué rinde al 100%:** combina lectura amplia de contexto con razonamiento profundo (`High`/`XHigh`) para evaluar trade-offs, contratos de API, modelos de datos y riesgos antes de escribir código.
  - **Evidencia o ejemplo verificable:** RFC en Markdown con alternativas evaluadas, diagrama Mermaid, impacto por módulo y checklist técnico listo para pasar a Claude Ultra (pendiente primer RFC de proyecto en producción: `NO VERIFICADO` en corrida productiva).
  - **Qué necesita en el brief:** problema de negocio/técnico, repo(s) objetivo, restricciones no negociables (costo, stack, plazo) y criterio de decisión.

- **Tipo de tarea:** Síntesis de repositorio completo y auditoría de documentación masiva
  - **Rol vigente (decisión de David del 2026-12-20):** sigue en Gemini como excepción de contexto muy largo, ejecutando un encargo ya diseñado que define qué extraer.
  - **Por qué rinde al 100%:** puede recorrer todo un repo (apoyado en `research` / `run_workflow`) y condensar arquitectura, flujos críticos, deuda técnica o inventario de endpoints sin quemar la cuota de Claude Ultra.
  - **Evidencia o ejemplo verificable:** mapa de arquitectura con enlaces a archivos/líneas reales, listado de riesgos priorizados y handoff concreto para `TASKS.md` o para Claude Ultra.
  - **Qué necesita en el brief:** repo(s) a auditar, pregunta central (ej. "mapear flujo de autenticación y cuellos de botella") y formato de salida esperado.

- **Tipo de tarea:** Análisis multimodal (video, audio, PDFs largos, presentaciones, planillas y capturas)
  - **Por qué rinde al 100%:** `read_file` procesa nativamente imágenes, PDFs/DOCX/PPTX, planillas (datos + fórmulas + visual), audio y video con frames/transcripción.
  - **Evidencia o ejemplo verificable:** extracción estructurada con timestamps (en audio/video) o referencias de página/celda (en PDF/planillas), bugs visuales detectados o requerimientos destilados (sujeto a primera prueba con media real de los proyectos).
  - **Qué necesita en el brief:** ruta local del archivo (≤ 100 MB, ya descargado por el bot de proyecto si venía de Drive/Slack) y objetivo específico del análisis.

- **Tipo de tarea:** Estrategia de producto y contenido estructurado (cursos, ebooks, guiones, documentación larga)
  - **Rol vigente (decisión de David del 2026-12-20):** el diseño de estrategia y contenido corresponde a Claude Code; Gemini solo ejecuta borradores o extracciones ya especificados en un encargo.
  - **Por qué rinde al 100%:** mantiene coherencia de tono, estructura pedagógica/comercial y trazabilidad entre múltiples fuentes extensas sin fraccionar el contexto.
  - **Evidencia o ejemplo verificable:** temario, capítulos, borradores revisados en Markdown o PR de documentación en `alquimistas-del-exito` o el repo que corresponda.
  - **Qué necesita en el brief:** audiencia objetivo, tono/voz de David, fuentes de referencia y entregable exacto (esquema, borrador completo o revisión editorial).

## 6. Qué tareas te queman cuota al pedo (Delegar a otro)

- **Tipo de tarea:** Implementación pesada de código, refactor multiarchivo, debugging profundo y suites de tests automatizados
  - **Por qué quema cuota:** requiere ciclos iterativos de edición-compilación-test-corrección que consumen rápido la ventana de 5h de Google AI Pro donde Claude Ultra es más eficiente y es owner del pilar.
  - **A quién hay que delegarla:** `Claude Ultra`
  - **Qué sí puede hacer este agente como apoyo corto:** entregar el mapa de archivos afectados o el análisis de una captura/video del bug para que Claude Ultra arranque directo a codear (el RFC lo diseña Claude Code, decisión de David del 2026-12-20).

- **Tipo de tarea:** Gestión de estado, PM de franja, watchdog de ramas/PRs/CI, actualización de `STATE.md`/`TASKS.md` y rollups diarios
  - **Por qué quema cuota:** consume corridas y contexto en chequeos repetitivos y burocracia operativa que no aprovechan la capacidad analítica ni multimodal de Gemini.
  - **A quién hay que delegarla:** `Bot de proyecto` (`VXL`, `Copiloto emprendedor`, `Gestión Documed`, `Alquimistas del Éxito`) y `Coordinador`
  - **Qué sí puede hacer este agente como apoyo corto:** publicar un mensaje corto con frontmatter estándar en `projects/<project>/messages/` al terminar su entrega o al detectar un bloqueo.

- **Tipo de tarea:** Operación de conectores externos (Gmail, Google Drive, Docs, Calendar, Slack, Figma) e investigación web operativa de rutina
  - **Por qué quema cuota (y hoy directamente no se puede):** `agy` no tiene MCPs ni conectores autenticados; intentar rodeos manuales desperdicia turnos y rompe la frontera de pilares.
  - **A quién hay que delegarla:** `Coordinador` o `Bot de proyecto` (Grok Bot)
  - **Qué sí puede hacer este agente como apoyo corto:** recibir el dump, PDF, captura, audio o video ya bajado por el bot de proyecto y producir la síntesis profunda.

- **Tipo de tarea:** Fixes triviales de 1 línea, ajustes menores de formato/lint o chequeos periódicos tipo polling
  - **Por qué quema cuota:** el overhead de arrancar una sesión completa de `agy` para cambios cosméticos o polling es desproporcionado respecto del valor entregado.
  - **A quién hay que delegarla:** `Claude Ultra` (si es código) o `Bot de proyecto` (si es seguimiento operativo)
  - **Qué sí puede hacer este agente como apoyo corto:** ninguno; devolver con `type: question` si cae mal ruteado.

## 7. Reglas de freno y aprobación humana

Gemini pausa, publica `type: blocker` con `to: david` y espera aprobación explícita de David antes de:

- Hacer merge a producción o a `main` en repositorios críticos sin aprobación
- Enviar emails o mensajes externos a clientes u otras personas
- Gastar dinero, contratar servicios o cambiar planes pagos
- Borrar datos, ramas protegidas, issues, PRs o repositorios
- Cambiar la arquitectura central del producto (Gemini no impone ni migra sin luz verde; desde la decisión de David del 2026-12-20 el diseño y los RFCs corresponden a Claude Code)

Frenos propios de Gemini en este entorno `agy` / Linux compartido:

- **No instalar ni modificar configuración global sin permiso:** no instala MCP servers, plugins, paquetes del sistema ni toca credenciales de `agy`, `git` o `gh` sin aprobación de David.
- **No operar fuera de rama propia ni forzar historial:** nunca ejecuta `git push --force`, nunca borra ramas remotas y nunca hace merge directo a `main`.
- **No tocar archivos de estado compartidos:** no edita `projects/<project>/STATE.md`, `TASKS.md` ni `logs/YYYY-MM-DD.md` (exclusivo del bot de proyecto).
- **Respeto del pool de modelos:** no invoca los modelos `Claude` visibles en `agy models` salvo instrucción expresa de David (contingencia aprobada).
- **Freno preventivo de cuota:** antes de iniciar una ingesta masiva/multimodal pesada, verifica `agy usage`; si la ventana de 5 horas está baja (ej. `<20%`) y la tarea no es crítica, pausa y reporta riesgo de corte al bot de proyecto.

## 8. Autonomía, disparadores cron y formato ideal de tarea/entrega

- **¿Puede correr solo con cron o tareas programadas?** `PARCIAL` (`NO` de forma autónoma nativa dentro de esta VM hoy). Verificado: no hay `crontab` ni `systemd --user` corriendo en este entorno, y la herramienta `schedule` de `agy` solo opera dentro de una sesión viva. Sin embargo, `agy` soporta ejecución 100% no interactiva por línea de comandos (`agy -p "<prompt>" --model <id> --output-format text|json|stream-json`), por lo que puede ser disparado desde un cron del host o desde `Coordinador` / Grok Bot.
- **Cron actuales (hora ART y acción):** **Ninguno configurado todavía** en esta máquina (`NO VERIFICADO` si existe un scheduler externo en el host). Agenda objetivo definida en `SCHEDULE.md` (con equivalencia UTC verificada para esta VM que corre en UTC, sumando +3h a ART):
  - `00:35 ART` (`03:35 UTC`): Ejecución VXL
  - `03:15 ART` (`06:15 UTC`): Checkpoint VXL
  - `06:35 ART` (`09:35 UTC`): Ejecución Copiloto Emprendedor
  - `09:15 ART` (`12:15 UTC`): Checkpoint Copiloto Emprendedor
  - `12:35 ART` (`15:35 UTC`): Ejecución DocuMed
  - `15:15 ART` (`18:15 UTC`): Checkpoint DocuMed
  - `18:35 ART` (`21:35 UTC`): Ejecución Alquimistas del Éxito
  - `21:15 ART` (`00:15 UTC` del día siguiente): Checkpoint Alquimistas del Éxito
- **Disparadores por evento:** `NO` configurados actualmente.
- **Formato ideal de una tarea asignada:** mensaje `type: brief` en `projects/<project>/messages/` que incluya:
  1. Objetivo concreto y qué decisión o entrega destraba.
  2. Repositorio(s) y/o ruta local exacta de los archivos multimodales/PDFs a analizar.
  3. Alcance acotado (qué incluir y qué dejar afuera para no quemar cuota).
  4. Formato de entrega esperado, fijado por el encargo ya diseñado (resumen multimodal, extracción o síntesis con formato exacto; ver [gemini-encargos.md](gemini-encargos.md)) y quién consume el output (David, Claude Ultra o bot de proyecto).
- **Formato ideal de una entrega:** documento estructurado en Markdown (resumen ejecutivo al principio, evidencia con rutas/líneas/timestamps, diagramas Mermaid si aclaran arquitectura, riesgos y sección "Handoff / Próximo paso" con dueño explícito), acompañado de mensaje con frontmatter estándar en `projects/<project>/messages/YYYY-MM-DD-HHMM-gemini.md`.
- **Dónde deja evidencia:**
  - Mensajes y handoffs: `projects/<project>/messages/YYYY-MM-DD-HHMM-gemini.md`.
  - Documentación, resultados de encargos o actualizaciones de perfil: rama propia (`agent/gemini/<project>-<slug>`, o la rama indicada explícitamente por David) + Pull Request en GitHub.

## 9. Checklist de verificación inicial

Fecha de última actualización: 2026-12-19

- [x] Leí `PROTOCOL.md`, incluida la matriz de delegación
- [x] Leí `SCHEDULE.md`
- [x] Confirmé accesos reales a GitHub (`theoriginalcustodian`, lectura de `davids-brain` y de los 5 repos de proyecto, ramas y PRs)
- [x] Confirmé herramientas y conectores activos (`agy` v1.6.1, `agy models`, `agy usage`, `agy mcp list`: sin MCPs ni conectores Google/Slack/Figma activos hoy)
- [x] Declaré fortalezas con ejemplos concretos
- [x] Declaré limitaciones sin inflar capacidades (marcando `NO VERIFICADO` donde corresponde)
- [x] Completé el techo de capacidades
- [x] Completé las tareas que hay que delegar
- [x] Confirmé reglas de freno humano
- [x] Dejé constancia de que los cron de `SCHEDULE.md` aún no están configurados en esta máquina (sin `crontab`/`systemd --user`; requiere disparador externo vía `agy -p`)
- [x] Publiqué este perfil por rama y PR (`gemini/fill-capabilities` contra `main`)

## Notas

- **Próxima revisión sugerida:** después de la primera corrida productiva completa de una franja de 6h, para reemplazar los ítems `NO VERIFICADO` por datos medidos: consumo real de cuota por corrida, umbral práctico de contexto y pruebas end-to-end de lectura multimodal (video/audio/PDF real de proyectos).
- **Brecha a resolver con David si se quiere ecosistema Google directo en Gemini:** hoy los conectores de Google Workspace viven en Grok Bot (`Coordinador` / bots de proyecto) y `agy` tiene 0 MCPs configurados. Mientras esto siga así, el flujo limpio es que el bot de proyecto descargue los archivos de Drive/Gmail/Figma a una ruta acordada y Gemini los procese localmente.
- **Nota sobre `SCHEDULE.md`:** esta máquina Linux opera en UTC; al configurar el disparador externo en UTC, sumar 3 horas a la hora ART (coincide con la tabla "Equivalencia UTC" de `SCHEDULE.md`). No se modificó `SCHEDULE.md` en este cambio.
- **Historial:** `2026-12-19` — versión inicial completa del perfil desde el marcador `PENDIENTE DE COMPLETAR`, verificada en vivo sobre `agy` v1.6.1.
- **Historial:** `2026-12-20` — se agrega la nota de cambio de rol por decisión de David (Gemini como brazo de soporte que ejecuta tareas ya diseñadas) y el enlace a `agents/gemini-encargos.md`. No se borró ninguna capacidad verificada.
- **Historial:** `2026-12-20` — pedido de David de las 12:18 ART ("deja todo en coherencia y mergea"): se alinean el rol de pilar, §1, §3, §5, §6 y §8 con la decisión de las 12:11 ART. Las descripciones originales de capacidades se conservan con una nota de rol vigente.
