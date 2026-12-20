---
name: reference-medidas-escenarios-layher-ar
description: Medidas reales de escenarios Layher de recitales en Argentina (piso, laterales, backwall, techo, cargas) sacadas de pliegos municipales
metadata:
  type: reference
---

Investigado el 2026-12-13. Al operador le importan las medidas de los módulos laterales y traseros (de ahí también cuelga luces), más que el 3D.

Módulo de planta usado en los pliegos: 2,57 m (5,14 / 7,71 / 10,28 / 12,85 / 15,42 / 20,56 / 25,70). Rosetas cada 0,50 m en altura (catálogo Layher).

| Evento | Piso | Techo | Laterales | Backwall (ancho x prof x alto) |
|---|---|---|---|---|
| Tupungato 2025 | 12,85x7,71 h1,5 | 12,85x7,71 | torres 2,57x2,57x12 con volado 2,57; 5,14x2,57x8 pantallas | 12,85x2,57x8 |
| Nuez 2023 (Tupungato) | 15,42x10,28 | igual; 8 m al suelo, 6 al piso | paredes 5,14x10,28x10 | 15,42x2,57x8 |
| Bolívar 2018 | 15,42x10,28 h2 | igual | áreas 2,57x10,28 | 12,85x2,57x8 |
| La Paz 2026 | 15,42x12,85 h2 | igual; luz 8 m; 4000 kg por cabreada | paredes 5,14x12,56 x14 | 15,42x5,14x10 |
| Malargüe 2025 | 25,70x10,28 h2 | igual; boca 12 m; 4500 kg repartidos por cabreada | torre 2,57x16 PA + 3 torres 2,57x10 por lado | 20,58x5,14x12 |
| Neuquén 2025 y 2026 | 20,56x12,85 h2,30 | 20,56x16 a 14 m | 25,70x7,71x16 por lado | 20,56x5,14x16 |

Son medidas PEDIDAS en pliegos, no relevadas en obra; las cargas son requisitos, no capacidades certificadas.
Fuentes: tupungato.gov.ar (Pliego-Licitatorio-2, 42-Pliego...nuez-2023), sibom.slyt.gba.gob.ar/bulletins/883/contents/1203514, lapazmendoza.gob.ar (Vendimia 2026), malargue.gov.ar (PROPUESTA-TECNICA...ESCENARIO), neuquencapital.gov.ar (25/2024 y 21/2025).
Ver [[reference-layher-3d]].

## Criterio del operador (2026-12-13)
- **Criterio:** módulo cuadrado de 2,57 x 2,57 m para escenario, laterales y trasera; el techo suele ser ground support Layher y repite las medidas del módulo.
- **Textual:** «sí coinciden, los modulos por lo general son cuadrados de 2.57 - y los techos por lo general son ground suport de lahyer tambien con lo cual las medidas de los modulos tambien se repiten».
- **Alcance:** valor por defecto de escenarios al aire libre; «por lo general», así que cada show se confirma con el proveedor. No fija alturas ni cargas.
- **Trabajo que vuelve innecesario:** buscar o comprar librerías 3D de Layher; investigar más medidas de planta.
- **Dónde se ejecuta:** issue #100 (alcance aprobado, diferido: no empezar sin OK del operador). Falta saber: separación de cabreadas, altura libre, cómo se cuelga en laterales.
- **Estado:** vigente; se formaliza en el spec con #100.
