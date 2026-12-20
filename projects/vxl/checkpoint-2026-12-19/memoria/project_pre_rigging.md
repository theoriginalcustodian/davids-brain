---
name: project-pre-rigging
description: "Pre-rigging ADR-009: v1 (#62), docs E9 (#64) y v2 automático (#65) mergeados; un solo nivel; motores 2000 kg, H52V"
metadata:
  node_type: memory
  type: project
  originSessionId: 543f604c-32fd-49dc-94e8-ca072e92e06b
  modified: 2026-12-09T03:24:18.578Z
---

Pedido de David (2026-12-08): diseñar el pre-rigging de cualquier planta. Motores de **2000 kg** (uno por punto del
pre-rigging), truss **H52V** rectos e independientes (no grilla; BOX-H52V es el cubo), cargas del pre-rigging y de
**todos** los puntos del venue, reporte propio (md y PDF) y plano propio. Decisiones: plan
`docs/investigacion/2026-12-08_plan_marcos_inclinables_y_pre_rigging.md` §2.

- David, 2026-12-08: primero **v1** (el operador dibuja) y después **v2 automático construido sobre v1** (v1 es el juez).
- David, 2026-12-08: **un solo nivel** de pre-rigging.
- Estado (2026-12-09): v1 cálculo #62, reporte/plano/hoja #64 (`reports/pre_rigging_report.md`, `planta_prerigging.dxf`),
  v2 #65 (`make prerig-propuesta` / `prerig-aplicar`). Supuestos de la v2 a confirmar por David: caída 1,0 m y
  holgura sobre el show 0,5 m. E10: motor de diseño por defecto = el único tipo que no es `prerig_hoist_type`.
- David, 2026-12-13: **motores de 1000 kg en el pre-rigging cuando las cargas lo permiten**; 2000 kg siempre es un exceso innecesario. Implementado en la rama `feat/prerig-motor-1t` (issue #102, PR #104 mergeado el 2026-12-13): `constraints.prerig_hoist_types`, lista en orden de preferencia. Criterio confirmado por David el 2026-12-13: **menos motores primero** y, con esa cantidad, el primer tipo de la lista, «salvo que especifiquemos lo contrario nosotros, porque hay veces que no tenemos disponibilidad de motores de 2000 kg» (entonces el show declara solo `["D8-1T"]`). También preguntó por qué los puntos de kinetics no caen al centro del pre-rigging: no es error, el punto lo fija el círculo y el pre-rigging va entre dos vigas del venue; los dos motores cargan distinto (regla de la palanca).

**Why:** ADR-004 no modelaba grillas; David quiere diseño manual y automático.
**How to apply:** cambios de pre-rigging en `scripts/prerig.py` (cálculo) y `prerig_designer.py` (v2); no duplicar lógica.
Relacionado: [[project-plan-autonomo-marcos-prerigging]], [[project-criterio-margen-wll]].
