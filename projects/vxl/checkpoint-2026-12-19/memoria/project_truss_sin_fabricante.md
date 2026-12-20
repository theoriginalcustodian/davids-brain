---
name: project-truss-sin-fabricante
description: "Los truss del inventario de referencia son de acero, marca/espesores desconocidos, sin tabla de carga; prioridad = puntos de rigging y carga de motores"
metadata:
  node_type: memory
  type: project
  originSessionId: 2ec42f24-4899-4295-b8a4-463ad0169416
  modified: 2026-12-02T03:06:04.579Z
---

Dicho por David el 2026-12-02: los truss del inventario de referencia son de **acero**, de marca desconocida, sin tabla de carga ni espesores conocidos. NO son Prolyte, así que las tablas y los admisibles del Blackbook (H30V, M≈15,8 kN·m / V≈9,64 kN) no aplican. Ver [[reference-blackbook-prolyte]].

**Why:** en general el equipo colgado queda muy por debajo de la capacidad del truss. Lo que le importa es el **diseño de los puntos de rigging y la carga sobre cada motor**.

**How to apply:**
- El admisible del truss queda "desconocido" en el reporte; no se inventa.
- Del Blackbook se usa solo lo que no depende del fabricante: estática y reparto en viga continua, factor dinámico, margen de motores, reglas sobre personas, caso de un motor descargado, peso de cadena y motor.
- **Tipos por show (David, 2026-12-08):** los tipos de truss varían según el show; se configuran en `truss_types` del spec de cada show (ADR-003, PR #21), no en un catálogo fijo. Las medidas del cordón y nodos se cargan ahí cuando se midan; no pedirlas de nuevo como bloqueo general.
- **Casi siempre cuelgan sobre gente (David, 2026-12-08):** el default «sí» es el correcto; la plantilla trae `loads_over_people: true`.
