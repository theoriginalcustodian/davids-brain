---
name: project-cableado-plan
description: "Cableado eléctrico y DMX (issue #94, ADR-013): C1 mergeada (#98), C2 recorridos mergeada (#99); faltan C3 lista de depósito y peso, C4 plano. Criterios de David del 2026-12-13"
metadata:
  node_type: memory
  type: project
  originSessionId: 543f604c-32fd-49dc-94e8-ca072e92e06b
  modified: 2026-12-14T02:03:12.500Z
---

Plan de cableado (etapas C1 a C4) en el issue #94, decisiones en el ADR-013, guía en `docs/GUIA_CABLEADO.md`.
C1 (líneas, fases, DMX) mergeada en el PR #98. C2 (metros de cada tirada, bajadas por cadena, cables de motores, caída
de tensión; `scripts/cabling_runs.py`) mergeada en el PR #99 el 2026-12-13. Faltan C3 (lista para
depósito comparada con el inventario, y sumar el peso del cable al rigging: hace falta kg/m de cada cable) y C4 (capa
CABLEADO en los planos).

**Criterios de David (2026-12-13), dichos por él en el chat:**
- Tensión: mezcla según el equipo (unas luces se enlazan, otras con línea propia). Fichas según el equipo: powerCON, CEE
  industrial monofásica 16 A o IRAM de tres patas. Enlazan con powerCON los equipos que lo permiten.
- Señal de la MA2: depende del show (DMX directo o nodo).
- Consola en el FOH; tableros y splitters debajo del escenario. La posición y el recorrido al FOH cambian por show.
- Líneas cargadas entre el 50 % y el 60 %, máximo final 65 %.
- Cada truss tiene sus cables de alimentación independientes; no se encadena DMX de un truss a otro.
- Lo que se mueve (kinetics): el motor va arriba, no sobre el truss; todos los cables bajan por las cadenas, sujetos cada
  2 m aprox., y al subir el truss el cable se junta en la cadena (como el festón de un puente grúa). Si son muchos,
  bajan en cables gruesos de varios envíos.
- Con pre-rigging no se va al techo: el cableado de arriba corre por el pre-rigging. Los motores del pre-rigging van del
  lado del truss.
- Truss fijos: el cable sale por un extremo hacia el fondo del show o por donde menos se vea; que el público no lo note.
- Subida: en escenario tipo Layher, por los parantes y por dentro de los módulos (tapados con tela microperforada). Si el
  venue es distinto o no hay escenario, se declara en la fase de diseño.
- Largos: DMX y alargues 1, 3, 5, 10, 15, 20, 25 m; puentes powerCON 1, 3, 5, 10 m; cables de varios envíos de 25, 35 y
  50 m con 6 envíos de 16 A, terminados en CEE 16 A azul o toma IRAM de tres patas 10 A (no usan Socapex).
- Medio metro de holgura por puente está bien; el largo real lo define el cable estándar.
- El show de ejemplo lleva datos completos rotulados EJEMPLO / GENÉRICO sin verificar para que salgan todas las cuentas;
  FALTA es el comportamiento cuando a un show real le falta un dato. Tiene que haber plantillas para cargar los datos
  reales de todo.

- Respuestas del 2026-12-13 (cards): la bajada por cadena se calcula hasta el piso; en truss fijos el motor va del lado
  del truss; cable de 6 envíos desde 3 líneas a una misma estructura; 20 % de más en cada tirada; alargues y cables de
  envíos de 2,5 mm², puentes y cables de alimentación de 1,5 mm²; avisar desde 3 % de caída de tensión; cable de motor:
  uno por motor, trifásico más tierra, ficha industrial roja de 16 A y 4 pines.

- Señal DMX (2026-12-13, tras el mapa de puntos de fallo `docs/investigacion/2026-12-13_puntos_de_fallo_dmx.md`,
  issues #109 y #112): **24 equipos por cadena** («deja 24 por cadena»; es margen, la norma admite 32 cargas). El
  controlador de motores, si se corta el DMX, apaga la señal que acciona los motores («deja de recibir información»);
  dicho, sin prueba registrada. La señal va a veces por Art-Net y a veces por DMX directo.

**Supuestos que quedan (rotulados en el reporte y en el ADR-013):** factor de potencia 1 si el modelo no lo declara;
largos y sección del cable de motor; largos del puente TRUE1 y de los cables de alimentación; el 3 % no está verificado
contra la AEA 90364.

**Why:** la documentación técnica final (#93) tiene que incluir lo que se prepara en depósito.

**How to apply:** no volver a preguntar lo ya contestado arriba. Todo PRELIMINAR; lo firma un electricista.
Relacionado: [[project-show-ejemplo-clientes]], [[project-pre-rigging]].
