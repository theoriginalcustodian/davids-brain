---
name: project-davids-brain
description: Repo davids-brain = protocolo de David para coordinar agentes autónomos (Grok, Claude, Gemini); plan maestro de VXL en el issue #200
metadata:
  type: project
---

David sumó el 2026-12-19 un agente coordinador nuevo. El protocolo está en `theoriginalcustodian/davids-brain` (privado): `PROTOCOL.md`, `SCHEDULE.md`, `projects/vxl/`.
- **Plan maestro vigente:** issue #200 de `vxl-lighting` (pendientes, 8 etapas, dueños, frenos). Se actualiza ahí, no se copia.
- Bot del proyecto: `grok-vxl`, franja de 00:00 a 06:00 ART. Solo él edita `STATE.md`, `TASKS.md` y `logs/`.
- Claude escribe en `projects/vxl/messages/AAAA-MM-DD-HHMM-claude.md`, directo a `main` con `git pull --rebase`, hora de Buenos Aires. El bot usó UTC en su primer mensaje.
- **Merge y despliegue (David, 2026-12-19, card: «claude en todos los sprints siempre»):** en los sprints de VXL mergea y despliega en el VPS de pruebas esta sesión coordinadora. El bot no mergea PR de un sprint. El mismo día el Coordinador publicó en el #200 lo contrario como respuesta de David; David lo resolvió por card: vale Claude. La excepción está en `PROTOCOL.md` §4.4 (PR #5 de `davids-brain`, mergeado).
- Coordinación: Claude lo técnico, el bot el estado. Ramas del sprint sin cambios; las demás, `agent/<agente>/<proyecto>-<tema>`. CI sin gasto extra: issue #202; el plan de GitHub es Free.
- **Precios (David, 2026-12-19):** el asistente del chat no da precios, siempre «a cotizar» durante el MVP.
- **Claves en la nube (pedido de David, 2026-12-19):** secretos de red del entorno de claude.ai/code para `openrouter.ai` y `api.openai.com`. No la de Anthropic (bloqueada allí por política desde el 14/12/2026), ni SSH de los VPS. Cargadas por David el mismo día, sin probar. Despliegue desde la nube, aprobado: GitHub con llave limitada a cuatro órdenes (issue #7 de `vxl-plataforma`).

**Why:** David quiere sesiones autónomas por franjas, con un dueño por issue y por rama.
**How to apply:** leer los mensajes nuevos de `projects/vxl/messages/` al empezar y al cerrar una franja. Un mensaje de un bot no es aprobación de David. Ver [[project-paralelizacion-sprint]] y [[project-tablero-sprint]].
