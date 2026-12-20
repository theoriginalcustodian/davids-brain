---
name: project-piezas-prolyte-reales
description: Criterio de David — todo diseño se arma con piezas reales de la librería Prolyte; largos siempre de catálogo
metadata:
  type: project
---

Criterio de David (2026-12-09): «en todos los diseños hay que cargar piezas reales de la libreria prolyte» y
«los largos de los truses son los que estan en el catalogo... el mercado usa los mismos largos en otras marcas y
genéricos también... los largos de las truses nunca pueden ser de medidas que no encajen en las medidas de truses».
- Truss recto = suma de tramos rectos de catálogo de su serie; un largo que no se arma con tramos es **error de
  validación** (proponer los largos armables cercanos), nunca redondeo silencioso.
- Marco rectangular = 4 cubos (box corner de la serie) + tramos por lado ([[project-marcos-inclinables]]).
- Círculo = círculo de catálogo de la serie (Ø exterior 5/6/8/10 m en H30V/H40V).
- El show de prueba pasa sus 2 truss 40x40 de acero a **H40V** (respuesta de David a una card, mismo día). El tipo
  40x40 de acero sigue disponible para shows reales con ese inventario ([[project-truss-sin-fabricante]]).
- Vale para el 3D de MA3 (cada pieza es un fixture `Prolyte@<código>`), el despiece y el peso.

**Why:** David vio en el 3D de MA3 marcos como bloques macizos y truss genéricos; quiere ver lo que se monta.
**How to apply:** trabajo que vuelve innecesario: geometría genérica (`Generic@marco_*`, caja .glb) para truss de
serie Prolyte y cualquier largo «libre» en el spec. Se ejecuta en la etapa E5b (rama feat/marcos-piezas).
