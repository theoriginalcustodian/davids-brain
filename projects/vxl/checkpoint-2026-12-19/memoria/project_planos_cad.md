---
name: project-planos-cad
description: "Planos CAD de montaje: salen de rig_spec.json con ezdxf, no de la MA; resultado de la prueba del 2026-12-07 y cómo leer DXF de productores"
metadata:
  node_type: memory
  type: project
  originSessionId: 0bbb0c8d-9570-45a3-bc60-70fe2adcbbad
  modified: 2026-12-07T21:53:51.827Z
---

Desde el 2026-12-07 está en main: se mergeó el PR #18 (merge cb60f55): `scripts/plan_dxf.py`, `make plano`, `reports/planta.dxf` (derivado versionado) y el ADR-001 en `docs/adr/`. La importación de planos de productores quedó diferida en el issue #17.

- **La MA no exporta DXF ni DWG.** El manual de MA3 2.5 no los menciona: la consola solo maneja MVR y modelos 3D. Los planos los generamos nosotros desde el spec.
- **ezdxf 1.4.5** está instalada en el Python del sistema (3.14), con OK de David, pero todavía no figura en `requirements.txt`.
- **Plano generado:** DXF R2018 en metros, con capas VENUE, ESCENARIO, PUBLICO, TRUSS, PUNTOS, FIXTURES, ROTULOS, COTAS y CAJETIN. Los fixtures son bloques con atributos ID y DMX, y cada tipo tiene un símbolo único. La hoja A3 elige sola la escala normalizada que entra: el spec demo da 1:75. Lleva cajetín, leyenda y la advertencia de cargas PRELIMINARES. La auditoría de ezdxf dio 0 errores.
- **Lectura de un plano ajeno:** se probó con un DXF real de UW, el Meany Studio (AutoCAD 2004, en pulgadas, 30 capas). Se leyó sin errores y se sacaron automáticamente las 10 varas («PIPE A».. «PIPE J») con su Y en metros.
- **Alinear un plano ajeno exige un punto de referencia elegido por un humano** (por ejemplo, centro y boca de escenario) y la conversión de unidades según $INSUNITS.
- **Versiones por uso (David, 2026-12-08):** imprimir = blanco y negro (fondo blanco, todo negro); digital = fondo negro y todo en blanco; además una versión color (fondo negro, como CAD: amarillo/cian no se leen sobre blanco). `make pdf` → `exports/planos/` (no versionado), PR #30. Plano de rigging sin luces = `planta_rigging.dxf` (PR #27, en main). Entregables solo en PDF (`montaje_*`, `rigging_*`), pero `reports/planta.svg` (make ma2) SE QUEDA: David lo usa para ver diseños en el navegador (2026-12-08). `grandma2/planta_fondo.png` es fondo de layout MA2, no entregable.
- **Criterios de David para los planos (2026-12-13, PR #101):** la hoja muestra solo lo nuestro (escenario y lo colgado), sin el espacio del público, que va como rótulo; lo nuestro que vaya entre el público se declara en el spec antes de armar el plano. Cada punto de colgado con forma y color de su familia: truss fijo círculo blanco, pre-rigging cuadrado cian, kinetics rombo naranja (el violeta no se veía; David eligió naranja, blanco y cian). La leyenda dice dónde va el motor de cada familia según el show (kinetics: arriba, en el pre-rigging); puede haber pre-rigging sin kinetics. Los puntos de kinetics (marcos) se acotan sobre el pre-rigging del que cuelgan. Vale para todos los planos. Ningún texto del cajetín fuera del recuadro. `planta.svg` y `planta_fondo.png` siguen con el venue entero (decisión mía, por el Layout de MA2; David no lo confirmó).
- **Render sin matplotlib:** PyMuPDF está instalada: `ezdxf.addons.drawing.pymupdf` da PDF y PNG directo (texto como trazos). Antes: se usa el backend SVG de ezdxf y Chrome headless (`--screenshot`) para pasarlo a PNG.

**Why:** es la base de la documentación para técnicos: [[project-objetivo-sistema]].

**How to apply:** el determinismo exige metadatos fijos y la sección CLASSES ordenada: si se toca `dxf_text()`, mantener las dos cosas. Un DWG se convierte antes a DXF (con ODA File Converter, gratis); un PDF sirve solo como referencia.
