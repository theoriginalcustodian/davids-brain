---
name: project-libreria-truss-prolyte
description: "Librería 3D de truss Prolyte para MA3 (186 GDTF Prolyte@, aluminio y _NEGRO) desde DWG oficiales vía ODA→DXF R12; PR #33, ADR-005"
metadata:
  node_type: memory
  type: project
  originSessionId: 1112c611-8db5-4333-917b-089b3d2a71c9
  modified: 2026-12-08T20:09:16.844Z
---

Decisión de David (2026-12-08): librería de truss 3D para MA3 con geometría OFICIAL de Prolyte y nombre con la marca (`Prolyte@<código>`). El 40x40 de acero del inventario de referencia sigue `Generic@truss_box400_*` (ver [[project-truss-sin-fabricante]]). Peso: nunca desde estos modelos, sale del spec.

Implementado en PR #33 (mergeado a main el 2026-12-08, 62a02d4; ADR-005): `make prolyte-fetch` + `make ma3-truss-prolyte`, catálogo `data/truss_library/prolyte.json`. 186 GDTF (93 piezas × acabado aluminio y `_NEGRO` 60,60,60, archivos independientes) instalados en la librería de usuario de MA3 el 2026-12-08. Verificado en onPC (show «pruebas truss prolyte»): aluminio FID 951-954 y negro FID 955-958 (recto, esquinero, cubo y círculo), con capturas de David. Cada negro usa su propio `USERMESH/<código>_NEGRO.3ds`.

No obvio:
- Fuente: prolyte.com/support/symbols, descarga directa sin login. No hay API de modelos en ningún lado.
- DWG 3D = sólidos ACIS; solo exportando con ODA a **DXF R12** quedan mallas polyface legibles por ezdxf. ODA quedó en `%LOCALAPPDATA%\Programs\ODA\ODAFileConverter` (env `ODA_FILE_CONVERTER`).
- Se descartó STP+gmsh (4x más pesado, no cubre H52V/círculos/pre-rig).
- Círculos H30V/H40V: David eligió "opción A" (armar con segmentos oficiales), pero la lámina DWG trae segmentos superpuestos/no ubicados → se derivan curvando el recto oficial (declarado "DERIVADA" en el GDTF y en el ADR). Ø 5, 6, 8, 10 m.
- S36PRD1/S36PRD2 del paquete de pre-rig son dollies (carros), excluidos.
- En los DWG el largo va siempre en X (H30V-L025 es más corto que su sección: no usar "eje más largo").
