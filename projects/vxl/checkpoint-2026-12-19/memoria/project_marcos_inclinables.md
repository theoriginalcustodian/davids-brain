---
name: project-marcos-inclinables
description: Círculos y marcos de pantallas que se inclinan con motores de cadena; decisiones de David y estado (ADR-008)
metadata:
  type: project
---

David quiere calcular cargas de motores y puntos del techo para marcos rígidos que se inclinan: círculos Prolyte
(hasta 10 m, 3/4/6 motores, pueden ir concéntricos) y cuadrados de pantallas LED. Efectos: vaivén (la inclinación
gira norte-oeste-sur-este) y giro a vertical bajando solo dos motores. Decisiones (2026-12-08):
- Sin celdas de carga (no se consiguen en Argentina): se dimensiona y se pide al venue con la **envolvente
  conservadora** (con 4+ motores, dos enfrentados pueden llevarse la mitad del peso cada uno).
- La inclinación máxima es un **resultado** del cálculo (lo que aguanten motores y puntos), no un dato.
- Motores **casi siempre arriba** (colgados del techo); contemplar también montados en el truss y decir cuál conviene.
- Solo interesa la carga de motores y rig points; la resistencia del círculo queda para el rigger.
- **Vaivén = siempre 3 motores** («para este tipo de movimiento vamos a usar la configuración de 3 motores», David,
  2026-12-08). Alcance: el efecto de vaivén en círculos; no decide los marcos de pantallas de 4 motores ni los
  círculos de 4/6 que no hacen vaivén (ahí sigue la envolvente). Trabajo que vuelve innecesario: calcular el vaivén
  con 4/6 motores, la perturbación de largos de cadena para ese efecto y los cues de vaivén de 4/6 motores.
  Dónde se ejecuta: ADR-008 + regla de validación (vaivén declarado en un marco que no tiene 3 motores = error).
  Estado: pendiente de formalizar en el ADR-008. Pendiente del rigger: si el círculo aguanta 3 puntos (tabla Prolyte).
- **Programación de los movimientos para las dos consolas** (David, 2026-12-08): grandMA3 (la que suelen pedir) y
  grandMA2 (la del inventario de referencia), porque no se sabe con cuál se opera. Hoy los cues de motores solo se generan para MA3 y
  mueven todos los motores del truss juntos: inclinar exige cues por motor. Etapa posterior a los cálculos.
- **Previsualización solo en grandMA3** (David, 2026-12-08). MA2 es onPC sin 3D: MA 3D quedó descartado (no
  descargarlo ni proponerlo) y no se convierten shows de MA2 a MA3. **Las dos consolas se programan para operar** (se usa la que haya
  disponible en cada show); MA3 además sirve para previsualizar. Mismo movimiento en ambas: salen del mismo cálculo.
- **Un marco rectangular se arma con piezas reales** («el cuadrado de truses se debe componer de las truses
  perimetrales conectadas por cubos», David, 2026-12-09, al ver en el 3D de MA3 el marco como un bloque macizo).
  Alcance: marcos rectangulares de serie Prolyte: 4 cubos (box corner de la serie) + tramos rectos de catálogo
  por lado; vale para el 3D, el despiece y el peso. Interpretación mía: los círculos de catálogo (5, 6, 8, 10 m)
  usan el tipo `Prolyte@` de círculo. Trabajo que vuelve innecesario: el tipo genérico macizo `Generic@marco_*`
  (E5) como geometría de marcos Prolyte; queda solo de reserva para medidas fuera de catálogo. Dónde se ejecuta:
  etapa E5b del plan (despiece en `frames.py`, plan de MA3 con piezas hijas del MArker).
- Número asignado por David: **ADR-008** (el 007 lo tomó otra sesión para validar bridas, PR #49). Orden acordado: investigación → prueba de equilibrio → ADR → construir.

**Why:** el sistema solo modelaba truss rectos y nivelados ([[project-criterio-margen-wll]], [[project-objetivo-sistema]]).
**How to apply:** no arrancar la implementación sin el ADR-008; investigación en
`docs/investigacion/2026-12-08_marcos_inclinables_motores_cadena.md` (rama `docs/investigacion-marcos-inclinables`).
