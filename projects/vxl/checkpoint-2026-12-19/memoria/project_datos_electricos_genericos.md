---
name: project_datos_electricos_genericos
description: "David autorizó datos eléctricos GENÉRICOS del motor D8 1 t (1,1 kW, 3,1 A, arranque 15,5 A) hasta tener la placa"
metadata:
  node_type: memory
  type: project
  originSessionId: 0bbb0c8d-9570-45a3-bc60-70fe2adcbbad
  modified: 2026-12-09T02:33:51.295Z
---

El 2026-12-09, David pidió completar la tabla eléctrica del reporte de kinetics. Textual: «agregar el consumo de un motor promedio... calcular el pico de arranque de cada motor... usa datos genericos pero realistas».

Valores cargados en `hoist_types` D8-1T, con `electrical_verified: false` y la cuenta en `electrical_source`:
- **Potencia: 1,1 kW.** Sale de la ficha de venta del ChainMaster D8+ de 1000 kg a 4 m/min.
- **Corriente nominal: 3,1 A.** Cuenta: 1100 / (√3 · 380 · cos φ 0,75 · η 0,72).
- **Corriente de arranque: 15,5 A,** o sea 5 × la nominal.

Esto cambia la regla anterior «eléctrico nunca se asume».

**Why:** David quiere el reporte completo para mostrar. Los datos reales de placa siguen pendientes, en su lista.

**How to apply:**
- Un motor nuevo sin placa puede llevar datos genéricos solo si cumple tres cosas: fuente explícita, `verified: false` y aviso visible en el reporte.
- Nunca presentarlos como dato de placa.
- Para el motor de 2000 kg del pre-rigging hace falta una cuenta propia.

Relacionado: [[project_criterio_margen_wll]], [[project_pre_rigging]].
