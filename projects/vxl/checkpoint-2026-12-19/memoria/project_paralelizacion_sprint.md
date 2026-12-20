---
name: project-paralelizacion-sprint
description: Boceto de paralelización del sprint del #165 (2026-12-19) y medición de agentes headless con y sin contexto en este repo
metadata:
  type: project
---

David pidió el 2026-12-19 planificar el paralelismo con `claude -p` con y sin contexto, scripts en segundo plano y Sonnet/Haiku.

**Medido en este repo (una corrida por caso, Sonnet salvo aclaración, costo equivalente de API):**
- Arranque normal: ~66 mil tokens, US$0,15. Liviano (`--strict-mcp-config --setting-sources project --tools ...`): ~19 mil, US$0,056.
- Haiku: US$0,008 normal, US$0,003 liviano.
- Sesión base que lee el plan: US$0,098. Fork de esa base (`--resume <id> --fork-session`) en la misma carpeta: ~US$0,005.
- El mismo fork desde otro worktree funciona, pero suma ~15 mil tokens nuevos. Se prefiere igual, por seguridad.
- `total_cost_usd` de un fork viene acumulado con el de la base. El modo liviano no carga los hooks ni la configuración de usuario.

**Reparto aprobado por David (2026-12-19):** esta sesión (Opus) coordina y controla; dos sesiones Sonnet implementan: A = motor, B =
plataforma. Contratos en `docs/investigacion/sprint_mvp/` (mergeados). Aprobó también: claves de API copiadas a `unreal-copilot`
(`/etc/vxl/claves.txt`, solo root) y el orden (propuesta de punta a punta; después autohealing, Graphity y motor del RAG).
**Iniciado el 2026-12-19.** A = sesión «Contrato de la sesión coordinadora» (worktree `vxl-lighting-motor`); B = «Seguimiento del contrato de
coordinación» (`vxl-lighting-plataforma`). David pasó las dos a Sonnet el 2026-12-19.

**How to apply:** 3 Sonnet a la vez, cada uno en su worktree y con archivos propios; Haiku sin contexto para barridos; auditor sin
contexto. Contratos primero y en serie. Un solo dueño del estado compartido (VPS, migraciones, merges, memoria, ADR).
Ver [[project-arquitectura-plataforma-temporal]].
