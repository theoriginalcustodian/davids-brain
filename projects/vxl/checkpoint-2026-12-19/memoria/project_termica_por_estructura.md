---
name: project-termica-por-estructura
description: "Criterio de David — cada estructura que se mueve entera en una térmica (puede compartirla con otras enteras); arranque de a 4 motores; consumo R/S/T por momento"
metadata:
  node_type: memory
  type: project
  originSessionId: 0bbb0c8d-9570-45a3-bc60-70fe2adcbbad
  modified: 2026-12-09T13:30:00.000Z
---

Criterio de David (2026-12-09, corregido el mismo día): todos los motores de una estructura que se mueve (círculo,
marco, truss móvil) van en la MISMA térmica. Varias estructuras enteras pueden compartir una (dos truss de 2 motores
en una térmica de 4). Lo importante: si salta una térmica se para entero lo que está en ella y nada queda inclinado.
Controlador real: 12 motores, 4 por térmica (1-4, 5-8, 9-12), C25.

También: como mucho 4 motores arrancan a la vez en todo el controlador (tandas, cada estructura entera en una), y
el reporte da el consumo por momento en R, S y T y el pico máximo. Motores trifásicos, sin cargas monofásicas
(electrónica a 24 V, despreciable): R = S = T.

**Why:** si una estructura queda partida, al saltar una térmica pierde parte de sus motores y se inclina sin
control (caso: círculo interior en M04 térmica 1 y M05-M06 térmica 2).

**How to apply:** validación (error si está partida; advertencia si tiene más motores que una térmica), diseñador
(busca una térmica con lugar para todos), `kinetics_loads.controller_moments`. Descartado: «cada estructura en su
propia térmica» (versión estricta: obligaba a un segundo controlador). Ver [[project-datos-electricos-genericos]].
