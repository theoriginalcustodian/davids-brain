---
name: project-alcance-rigging-vs-braceworks
description: Qué se toma y qué no de Vectorworks Braceworks para el rigging (decisión de David 2026-12-08)
metadata:
  node_type: memory
  type: project
  originSessionId: ba8a0f5b-e8fe-46d8-8fef-45e9cbf3a81a
  modified: 2026-12-08T22:38:43.720Z
---

Comparación con Braceworks (manual VW 2023) hecha el 2026-12-08. Decisiones de David:
- **No** verificar truss contra tablas Prolyte/Blackbook: se trabaja con truss variados; los cálculos son aproximados pero seguros.
- **No** truss apilados (truss cross). **Sí a veces pre-rigging** (equivalente al "Mother Grid" de Braceworks) en plantas donde los puntos no se pueden colgar de forma segura: hoy no se modela (ADR-004: sin grillas). Candidato futuro, sin encarar.
- Colorear planos por uso de motor (mapa de calor estilo Braceworks): sí, lo hace OTRA sesión.
- Cálculo de bridas: PR #44 (mergeado), verificado contra el equilibrio estático. Validar una brida ya armada (rig_points[].bridle, ADR-007): PR #49 mergeado 2026-12-08 (a2c987f).

**Why:** evitar re-proponer lo descartado y no pisar el frente de colores de otra sesión.
**How to apply:** antes de proponer mejoras de rigging, partir de esta lista. Ver [[project-criterio-margen-wll]].
