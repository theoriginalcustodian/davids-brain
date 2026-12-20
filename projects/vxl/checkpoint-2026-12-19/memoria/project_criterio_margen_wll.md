---
name: project-criterio-margen-wll
description: "Criterio de David para rigging (2026-12-07): trabajar contra el WLL con 20-30 % de margen, y que el sistema calcule cantidad y posición de motores a partir de la planta de luces"
metadata:
  node_type: memory
  type: project
  originSessionId: 0bbb0c8d-9570-45a3-bc60-70fe2adcbbad
  modified: 2026-12-07T23:00:48.410Z
---

Criterio fijado por David el 2026-12-07:
- Eslingas, grilletes y motores ya vienen diseñados con un coeficiente de seguridad de alrededor de 7:1. Por eso alcanza con trabajar contra el **WLL con un margen del 20 al 30 %**. Coincide con `DEFAULT_MARGIN = 1.25` de `scripts/rigspec.py`, así que no hay que cambiar nada.
- **Objetivo:** ir más allá de Perastage. El sistema tiene que calcular, a partir de la información de iluminación, cómo se reparten las cargas y la **cantidad y posición de los motores**, con cálculo estructural por truss y según la normativa.

**Contrapunto que le planteé, sin respuesta todavía:**
1. Manda el eslabón más débil. El 7:1 es típico de las eslingas redondas; motores, cadena y grilletes suelen ir de 4:1 a 6:1, según el fabricante.
2. Con cargas sobre personas, un motor que no sea D8+ / BGV C1 trabaja al 50 % del WLL (regla actual del repo, `over_people_factor`).
3. Los truss son de acero sin tabla de carga ([[project-truss-sin-fabricante]]). Sin las medidas de los cordones (diámetro, espesor y separación de nodos) no hay cálculo estructural del truss.

**Motores (dato de David, 2026-12-07):** son de 1 t y en general D8 comunes, no D8+. Cuánta carga de diseño admite cada motor, con margen 1,25:
- sin público debajo: 800 kg;
- sobre el público, según la regla del Blackbook (pág. 63, 50 % del WLL): 500 kg (sin el 1,25 encima; ver Decisión);
- sobre el público, según IGVW SQ P2: un D8 necesita una suspensión secundaria dimensionada al doble.

**Decisión (David, 2026-12-07): opción A por defecto** (50 % del WLL sobre personas). La B (secundaria ≥ 2×WLL, caída ≤ 0,20 m) queda opcional por punto; personas debajo se declara por truss (sin declarar = sí). **Margen (David, mismo día):** sobre la capacidad ya reducida al 50 % no se suma el 1,25 (`over_people_margin` = 1,0) → 500 kg por motor de 1 t; a WLL completo sigue 1,25 → 800 kg. Si un truss no declara `accessories_kg` (cableado, clamps, safeties), sus motores mantienen el 1,25. Implementado y mergeado a main (PR #20, 420706e) con el ADR-002; el informe de normas también está en main (PR #19). Informe de normas: `docs/investigacion/2026-12-07_rigging_normas_y_guias.md` (PR #19).

**Why:** David no tiene un criterio propio fuera de las normas y guías; este margen es su piso operativo.

**How to apply:** en el diseñador de puntos, el margen por defecto es 1,25, configurable entre 1,2 y 1,3. No dejar que el 7:1 reemplace las reglas de cargas sobre personas ni el factor dinámico; si David decide otra cosa, que quede registrado. Relacionado: [[project-objetivo-sistema]].

**Diseñador de motores v1 (2026-12-08):** `make diseno` → `reports/rig_design.md` (PR #23 mergeado, ADR-004). Hoja para técnicos `reports/hoja_rigging.md` + cotas de puntos en el DXF: PR #25 (main). `--apply` / `make diseno-aplicar` pasa la propuesta al spec (conserva ids y z, quita datos del venue de puntos movidos): PR #28. Disposiciones asimétricas (ADR-004 punto 8, solo si ninguna simétrica cumple; separación mínima 0,5 m = SUPUESTO a confirmar con rigger): PR #37 mergeado (2026-12-08). Elección entre las que cumplen = MENOR MOMENTO (David, PR #39). Estudio de largos `make largo` (a pedido, no versionado; paso 0,5 / alargar 1 / luz a punta 0,25 = supuestos): PR #42 mergeado. Sección del truss: espera que el spec declare tipos con vano máx./tabla. Bridas = pedido de puntos al venue (David: el venue no manda specs; «solo necesitamos el cálculo de carga por punto para las bridas»): reports/puntos_venue.md, capacidad pedida = peor caso x1,4, piernas a 60/90/120°, error >120°, aviso >90° (PR #44, encima de #43; David: mergear todo al final).

**Motor de referencia (David, 2026-12-08):** «los motores de referencia deben ser siempre de 1000 kg WLL... son los que usamos». Spec demo, plantilla y tests de reglas usan D8 de 1000 kg (500 utilizables sobre personas; secundaria >= 2000 kg). No poner motores de 250 kg como ejemplo; capacidades chicas solo en tests que fuerzan sobrecarga a propósito.
