---
name: ejecutar-con-eficiencia
description: Paquete operativo para trabajo grande que se reparte en piezas independientes (headless, script-first, background, waves, modelo por tarea). Usar cuando el operador pide paralelizar o ejecutar eficiente, o cuando la tarea tiene varios componentes independientes, un refactor de muchos archivos o un diagnóstico en varias capas separables. NO usar para bugfixes triviales, edits de un solo archivo, preguntas conceptuales ni spikes cortos.
---

# /ejecutar-con-eficiencia — Paquete operativo eficiencia multi-agente

Aplica los 5 pilares de ejecución eficiente (headless, script-first, background, wave, modelo-por-tarea). Antes de ejecutar cualquier tarea no trivial, leé `~/.claude/references/efficiency-protocol.md` para el detalle completo de pilares, gates mecánicos y anti-patterns.

## Cuándo aplicar (decisión rápida)

| Aplicar SÍ | Aplicar NO |
|---|---|
| Sprint multi-componente >4h estimado | Bugfix trivial single-file |
| Refactor toca >3 archivos distintos | Pregunta conceptual / explicación |
| Diagnóstico ≥3 capas independientes (infra + DB + spec API) | Single-file edit mecánico |
| Feature backend + frontend + tests + docs | Spike <2h primera vez con tech nueva |
| Provisioning multi-env / multi-VPS | Status check / conversación |
| N sub-agentes leerían los MISMOS K archivos grandes | Steps con dependency chain estricta inevitable |
| ≥2 ops MCP independientes en secuencia | Tarea destructiva sin aprobación per-step del operador |

Si NO aplica → ejecutar directo. La sobrecarga de planificación destruye velocidad en tareas chicas.
