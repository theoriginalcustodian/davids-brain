---
name: project-baules-y-camiones
description: Etiquetas de baúles (#105) y plan de carga de camiones (#106, LED en #107); decisiones de David del 2026-12-13, plantilla mergeada (PR #111); etiquetas y plan de carga por paredes en PR #117; ids por rubro y etiquetas reestructuradas en PR #121 (mergeados 2026-12-15)
metadata:
  type: project
---

Dos trabajos pedidos por David el 2026-12-13, con sus decisiones tomadas en cards. Al 2026-12-13 está mergeada la plantilla de baúles (PR #111: `plantillas/baules.json`, `data/equipos/baules.json` con todo en null, `scripts/baules.py`, hoja `reports/relevamiento_baules.md`); falta que David mida y complete la hoja. El 2026-12-15 se construyeron con el show de ejemplo (baúles y camiones SUPUESTOS) en el PR #117, ADR-014, mergeado el 2026-12-15.

**Etiquetas de baúles (#105):** las luces se direccionan **en el depósito** (un baúl va a un solo truss); sale **una etiqueta por baúl y una por luz**; impresión en **hojas A4**; los baúles tienen **medidas variadas** por modelo. Dato nuevo que hay que pedirle: unidades por baúl de cada modelo.

**Plan de carga de camiones (#106):** alcance **luces, rigging y energía** (pantallas LED en #107, pedido por David); orden al llegar al show **rigging primero** (motores y rigging → truss → energía y cables → luces → consola; lo que sale primero se carga último); **mismo acomodo ida y vuelta**; camiones **alquilados, cambian por show** (cada show declara los suyos). David rechazó el acomodo por filas de un solo tipo (2026-12-15: desperdiciaba espacio, sin baúles transversales ni reparto de peso). Quedó por **paredes** de piso a techo (truck pack), baúles de frente o transversales, izquierda/derecha ≤ 60/40, balance por ejes contra máximos de la Ley 24.449; el orden de descarga manda mientras no se pase un eje. Etiquetas: todo el contenido del baúl con cantidad y especificación (pedido de David).

**Why:** que el depósito y la cuadrilla solo ejecuten ([[project-objetivo-sistema]]).

**How to apply:** orden recomendado: plantilla de baúles → etiquetas → C3 del cableado ([[project-cableado-plan]]) → camiones. Medidas y pesos de anviles, camiones, usina y consola no existen en el repo: FALTA, nunca supuestos. David dijo «antes de hacer nada, verlo en profundidad»: empezar a construir solo con su OK.


**2026-12-15 (PR #121):** identificadores por rubro de uso (`data/equipos/rubros.json`: MOTOR-01 = id del motor, RCAB, RCTL, RGG, TRS, ELEC, DMX, LUZ, CONS; RGG y no RIG porque RIG-xx son los puntos), color de etiqueta por rubro, contenido primero y ubicación con los ids de los planos, bloque del show grande. HOIST → MOTOR en todo lo visible (los campos `hoists`/`hoist_id` del spec quedan). Etiquetas más grandes (4 por hoja): #120, diferido por David. El show de pruebas de MA3 onPC sigue con nombres HOIST: David dijo que no hace falta renombrarlo por ahora.
