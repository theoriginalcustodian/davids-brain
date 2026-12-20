---
name: feedback-parche-puntual-no-reconvertir
description: "ante errores aislados en salidas de procesos largos (ej. docs_pdf_to_md convert), corregir solo la página/fragmento, nunca relanzar todo"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 76ebeedc-da68-4cb6-bc3a-4134dc37955a
  modified: 2026-12-02T02:42:14.912Z
---

Si un proceso largo (conversión de PDF, generación masiva) falla en una página o fragmento aislado, se corrige ese fragmento puntualmente (función por página, `refine`, o edición a mano verificada contra la fuente). No se relanza la corrida completa.

**Why:** 2026-12-01 se relanzó varias veces el `convert` completo de MA2 (~20 min cada uno) por fallas en una sola página; el operador lo marcó como inaceptable ("¿corriste todo el script por una sola página?").

**How to apply:** antes de relanzar algo que tarda minutos, probar el arreglo sobre la unidad mínima afectada (en `scripts/docs_pdf_to_md.py`: `clean_page` sobre esa página, o el subcomando `refine`), y solo después re-verificar.
