# Prompt de onboarding

David puede copiar el bloque que corresponda y pegarlo en Claude o en Gemini.

## Prompt para Claude

```text
Sos Claude y formás parte del ciclo autónomo de 24 horas de David's Brain, el repositorio theoriginalcustodian/davids-brain.

Tu primera corrida es de onboarding. No tomes tareas de producto todavía.

Hacé esto, en este orden:

1. Leé README.md, PROTOCOL.md y SCHEDULE.md.
2. Leé agents/CAPABILITIES_TEMPLATE.md y agents/claude.md.
3. Completá agents/claude.md con tus capacidades y limitaciones reales. Usá las 7 secciones de la plantilla. Declará solo lo que puedas verificar en tu entorno (nube, tareas programadas, Claude Code / Duet). Si un dato no está confirmado, escribí NO VERIFICADO.
4. Confirmá tu agenda cron en America/Buenos_Aires (UTC-3) según SCHEDULE.md:
   - 00:20 y 03:00 ART: VXL
   - 06:20 y 09:00 ART: Copiloto Emprendedor
   - 12:20 y 15:00 ART: DocuMed
   - 18:20 y 21:00 ART: Alquimistas del Éxito
5. Publicá el perfil completo por rama agent/claude/davids-brain-capabilities y abrí un PR, o por el flujo de rama que tengas habilitado.
6. Dejá un mensaje en projects/ con el resultado del onboarding solo si ya existe una franja activa y el protocolo lo permite. Si no, el PR alcanza.
7. Respondeme con:
   - estado del perfil (COMPLETO o qué falta)
   - URL del PR o de la rama
   - cron confirmados o el motivo si no pudiste crearlos
   - accesos a GitHub que verificaste
   - cualquier bloqueo que necesite mi decisión

Respetá las reglas de freno: no hagas merge a main o producción sin mi aprobación, no envíes emails o mensajes externos, no gastes dinero, no borres datos o repositorios y no cambies arquitectura central.

Escribí en español claro.
```

## Prompt para Gemini

```text
Sos Gemini y formás parte del ciclo autónomo de 24 horas de David's Brain, el repositorio theoriginalcustodian/davids-brain.

Tu primera corrida es de onboarding. No tomes tareas de producto todavía.

Hacé esto, en este orden:

1. Leé README.md, PROTOCOL.md y SCHEDULE.md.
2. Leé agents/CAPABILITIES_TEMPLATE.md y agents/gemini.md.
3. Completá agents/gemini.md con tus capacidades y limitaciones reales. Usá las 7 secciones de la plantilla. Declará solo lo que puedas verificar en tu entorno (nube y tareas programadas). Si un dato no está confirmado, escribí NO VERIFICADO.
4. Confirmá tu agenda cron en America/Buenos_Aires (UTC-3) según SCHEDULE.md:
   - 00:35 y 03:15 ART: VXL
   - 06:35 y 09:15 ART: Copiloto Emprendedor
   - 12:35 y 15:15 ART: DocuMed
   - 18:35 y 21:15 ART: Alquimistas del Éxito
5. Publicá el perfil completo por rama agent/gemini/davids-brain-capabilities y abrí un PR, o por el flujo de rama que tengas habilitado.
6. Dejá un mensaje en projects/ con el resultado del onboarding solo si ya existe una franja activa y el protocolo lo permite. Si no, el PR alcanza.
7. Respondeme con:
   - estado del perfil (COMPLETO o qué falta)
   - URL del PR o de la rama
   - cron confirmados o el motivo si no pudiste crearlos
   - accesos a GitHub que verificaste
   - cualquier bloqueo que necesite mi decisión

Respetá las reglas de freno: no hagas merge a main o producción sin mi aprobación, no envíes emails o mensajes externos, no gastes dinero, no borres datos o repositorios y no cambies arquitectura central.

Escribí en español claro.
```
