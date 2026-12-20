---
name: project_skill_diseno_iluminacion
description: "Skill de diseño de iluminación de shows: decisiones de David 2026-12-09 (alcance diseñar+revisar, en el repo, con librería de movimientos, strobe ≤3 Hz)"
metadata:
  node_type: memory
  type: project
  originSessionId: 3a153544-1949-4639-a3c5-e94fd1c28df1
  modified: 2026-12-09T16:54:15.301Z
---

2026-12-09: David pidió una skill experta en diseño de iluminación de shows, con investigación previa (no existe nada reutilizable: piezas sueltas en inglés, sin licencia o GPL; informes A/B/C copiados a `docs/investigacion/`).

Decisiones de David:
- **Alcance:** diseñar y revisar (concepto, paleta, rol por familia, look por sección de tema, estructura de cues, crítica con checklist senior). Programar en consola NO: eso sigue en la skill `grandma2` y los generadores MA3.
- **Ubicación:** `.claude/skills/diseno-iluminacion/` en el repo; PR #76 mergeado (2026-12-09), probado con agente nuevo; skill `grandma3` + trampas de MA3 en `grandma3/notes.md` mergeadas en PR #78.
- **Librería de movimientos:** OK para arrancarla dentro de la skill con las 3 ideas registradas (levanta la pausa de [[project_libreria_movimientos]]).
- **Strobe:** tope 3 Hz por defecto; más que eso, avisar y pedir confirmación del responsable del show.

**Why:** que el diseño creativo tenga el mismo rigor que el rigging y termine en documentación para los técnicos ([[project-objetivo-sistema]]).
**How to apply:** no reabrir estas cuatro preguntas; cambios de alcance los decide David.
