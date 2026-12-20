---
name: feedback-trusses-siempre
description: "David quiere que los trusses del spec se incluyan SIEMPRE en MVR/3D/escena, no como opción"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 34c117ef-fc9a-4b2f-b585-8a22d3a8a045
  modified: 2026-12-02T00:43:59.496Z
---

Incluir siempre los trusses (`specs/rig_spec.json` → `truss[]`) en todo MVR, escena 3D o import a consola; nunca dejarlos como paso opcional.

**Why:** 2026-12-02 David vio el 3D de MA3 sin trusses y pidió "agrega siempre los trusses".

**How to apply:** `generate_mvr.py` debe exportar `<Truss>` por defecto (PR #7, rama feature/mvr-truss). El bridge gma3 (`gma3_patch_import_mvr`) NO importa trusses: hay que hacer Partial Show Read del MVR en la MA3 (UI) o buscar otra vía. Montaje: en los tipos genéricos MA3/GDTF el haz sale por -Z con rotación 0 → móviles colgados 0/0/0, PAR de piso 180/0/0.
