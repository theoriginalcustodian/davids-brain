---
name: feedback-suite-completa-no-por-cada-cambio
description: David no quiere la suite completa (12–15 min) por cada cambio simple; correr los tests de lo que se tocó
metadata:
  node_type: memory
  type: feedback
  originSessionId: 543f604c-32fd-49dc-94e8-ca072e92e06b
  modified: 2026-12-14T01:37:30.950Z
---

David (2026-12-13, mientras se cerraba la plantilla de baúles, PR #111): correr la suite completa cada vez que se
agrega algo le parece ineficiente; si el resto ya está probado, correr solo los tests de lo nuevo.

**Why:** la suite tarda 12–15 min y repite comprobaciones de cosas que no se modificaron. Dato medido ese día:
`tests/test_plan_pdf.py` solo tarda ~7,5 min de esos 12.

**How to apply:** mientras se trabaja, correr solo los tests de lo que se tocó y de lo que depende de eso (no solo
los tests nuevos: ese mismo día la suite completa encontró una falla en `test_plan_pdf.py` que los tests nuevos no
veían). Después de una suite completa, un arreglo chico se verifica solo con los archivos de test afectados.

Interpretación mía, propuesta a David y sin confirmar: una sola suite completa por PR, antes de pedir el merge, en
segundo plano; y acelerar `test_plan_pdf.py`. La «Definición de terminado» del `CLAUDE.md` del proyecto sigue
diciendo `make all` en verde: no la cambié.
