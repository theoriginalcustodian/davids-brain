---
name: project-motor-3d
description: "Motor de cadena 3D de referencia para MA3 (ChainMaster D8 1000 kg, 25 GDTF Generic@motor_d8_1000kg*), PR #38, ADR-006"
metadata:
  node_type: memory
  type: project
  originSessionId: 1112c611-8db5-4333-917b-089b3d2a71c9
  modified: 2026-12-08T21:00:39.984Z
---

Pedido de David (2026-12-08): ver el motor de 1 t colgado del punto superior con la cadena hasta el truss. Referencia elegida: ChainMaster BGV D8 1000 kg. «Es solo de referencia»: poco detalle (cajas). No hay Blender en la máquina: el 3D que se usa es el de MA3.

Mergeado en main: PR #38 (ADR-006, merge 1a6286c) y PR #41 (puntos 6,4 m, merge 40399d5): `make ma3-hoist`, catálogo `data/hoist_library/chainmaster_d8.json`. Verificado en onPC con FID 971 (captura de David); el 971 y su tipo se borraron del show el 2026-12-08 a pedido de David: el motor queda fuera del diseño del show.

No obvio:
- Ningún fabricante publica modelos 3D; ChainMaster sí publica la tabla A×B×C (folleto BGV D8 pág. 17). Ganchos y bolsa son medidas estimadas sobre el dibujo.
- La cadena NO acompaña el movimiento (ver [[project-ma3-3d-sin-canales-geometria]]): largo para la altura de diseño, un tipo por largo cada 0,25 m.
- El motor necesita ~0,67 m debajo del punto. David decidió (2026-12-08) venue 8 m y puntos 6,4 m (cadena 0,7 m): PR #41. Los tests ahora leen la altura del spec.
- Puntero a las librerías 3D (Prolyte, genérico 40x40, motor) en CLAUDE.md, sección «Librerías 3D de truss y motores», dentro del PR #38.
