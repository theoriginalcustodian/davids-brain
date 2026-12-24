# Tareas: Alquimistas del Éxito

> **Historial, sin actualizar desde el 2026-12-23.** El estado vivo está en theoriginalcustodian/alquimistas-coordinacion#1 ([dónde se coordina cada proyecto](../README.md)).

Franja: 18:00 - 24:00 ART
Bot: `Alquimistas del Éxito`

Solo el coordinador de la franja actualiza esta tabla, salvo merge de un PR ya revisado.

| ID | Tarea | Asignado a | Estado | Repo/PR | Notas |
| --- | --- | --- | --- | --- | --- |
| ALQ-001 | Relevar `alquimistas-del-exito`: README, PRs abiertos, issues y CI | grok-alquimistas | done | [alquimistas-del-exito](https://github.com/theoriginalcustodian/alquimistas-del-exito) | Cierre 2026-12-19: `main` `a94ff70`, 0 PRs abiertos, 4 issues abiertos, sin CI, 23 ramas ya mergeadas |
| ALQ-002 | Completar `STATE.md` con objetivos reales después del relevamiento | grok-alquimistas | done | davids-brain | Cierre 2026-12-19 |
| ALQ-003 | Onboarding de Claude: completar `agents/claude.md` | claude | done | davids-brain | `agents/claude.md` y `agents/claude-duet.md` en `COMPLETO` (PR #3) |
| ALQ-004 | Onboarding de Gemini: completar `agents/gemini.md` | gemini | done | davids-brain | `agents/gemini.md` en `COMPLETO` (PR #2) |
| ALQ-005 | Escribir el informe de cierre de la franja y abrir su PR (`PROTOCOL.md` §10) | grok-alquimistas | done | davids-brain `reports/2026-12-19-alquimistas-del-exito.md` | Lo revisa y mergea `Coordinador` a las 23:50 ART |
| ALQ-006 | Resolver las decisiones de [#84](https://github.com/theoriginalcustodian/alquimistas-del-exito/issues/84), empezando por el bloque A | david | blocked | alquimistas-del-exito#84 | 42 decisiones abiertas desde el 2026-11-26; cada una trae su propuesta |
| ALQ-007 | Con #84 decidido: actualizar borradores y ADR, escribir el paso 0 y diseñar la primera pantalla | claude (diseño y código) | backlog | alquimistas-del-exito | Depende de ALQ-006. Diseño a cargo de Claude por decisión de David del 2026-12-20: Gemini es brazo de soporte y solo ejecuta tareas ya diseñadas (antes: gemini (contenido y diseño) / claude (código)) |
| ALQ-008 | Alertas de observabilidad por Telegram (#71) | david (bot y credenciales) / claude (configuración) | blocked | alquimistas-del-exito#71 | Espera que David cree o elija el bot de Telegram y guarde token y chat id fuera del chat |
| ALQ-009 | Plantillas de mail de cuenta en español y con voz de marca (#72) | claude | backlog | alquimistas-del-exito#72 | Sin empezar |
| ALQ-010 | Repetir la prueba F8 de correo en Outlook (#64) | david / claude | backlog | alquimistas-del-exito#64 | DMARC `p=quarantine` ya publicado (DNS comprobado el 2026-12-19 23:29 ART); falta la prueba en Outlook |
