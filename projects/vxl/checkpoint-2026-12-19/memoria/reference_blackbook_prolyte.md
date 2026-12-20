---
name: reference-blackbook-prolyte
description: Blackbook Prolyte 2024 (español) es la fuente técnica de rigging/truss; md verificado en main (PR #13)
metadata:
  node_type: memory
  type: reference
  originSessionId: 2ec42f24-4899-4295-b8a4-463ad0169416
  modified: 2026-12-02T03:18:39.234Z
---

`docs/Blackbook-2024-spanish-edition.pdf` (Prolyte, 96 págs, sin TOC embebido; pág impresa = pág PDF + 2).
Markdown verificado en main desde PR #13 (2026-12-02): `docs/Blackbook-2024-spanish-edition.md` + partes en
`docs/manuales_md/prolyte_blackbook_2024/`. Regenerar con `scripts/docs_pdf_to_md.py ... --profile
docs/manuales_md/perfiles/prolyte_blackbook.json` (verify 15/15; tablas giradas págs 23/29/75 verificadas número a número).
Fuente para alimentar el cálculo de rigging (PR #11, `truss_analysis`, campos `allowable_*` del truss).

Contenido útil (págs PDF): tipos de carga UDL/CPL/no uniforme 15-16; voladizos 18;
vigas múltiples + tolerancia de altura de ganchos 20-21 (regla: UDL de viga simple del vano más largo −50 %;
un apoyo descargado duplica el vano); tablas de carga por serie desde 23 (H30V: UDL/CPL/TPL/QPL/FPL por vano,
flecha y peso; 6,3 kg/m); circulares 29-30; torres 34; eslingado 41; propiedades técnicas 1.9 desde 51.
Las tablas son de viga simple sin voladizo y redondean el vano hacia arriba (9,5 m → 10 m).

Datos estructurados (en main desde PR #12, 2026-12-02): `data/referencias/prolyte_blackbook_2024.json`
+ `scripts/blackbook.py check` (verifica tablas y 168 citas contra el PDF por sha256). Solo vale para truss Prolyte;
no hay tabla H40V; M≈15,8 kN·m / V≈9,64 kN del H30V son DERIVADOS → usarlos como admisibles lo decide un humano.
