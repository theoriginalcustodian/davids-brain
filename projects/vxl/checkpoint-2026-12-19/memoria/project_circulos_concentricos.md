---
name: project-circulos-concentricos
description: "Show de pruebas de dos círculos concéntricos con vaivén opuesto (PR #75 cerrado, generador en main por #95); decisiones de David sobre pausas y movimiento continuo"
metadata:
  node_type: memory
  type: project
  originSessionId: 543f604c-32fd-49dc-94e8-ca072e92e06b
  modified: 2026-12-09T19:23:46.222Z
---

Show «pruebas circulos concentricos» (MA3 onPC y rama `design/circulos-concentricos`, PR #75 cerrado el 2026-12-13; su spec queda en el commit 4173892).
EXT H30V Ø8 m con 16 K10 y INT H30V Ø5 m con 10 K10, los dos a 4,0 m. El vaivén es opuesto (EXT N-O-S-E, INT S-E-N-O).

**Why:**
- David quiere los aros a la misma altura y el vaivén opuesto: si el norte del interior sube, el norte del exterior baja.
- Pidió movimiento continuo. Se le mostró que un D8 de velocidad fija lo impide por ciclo de trabajo (ED 25 %, 180 arranques por hora de referencia) y eligió la opción A: pausas de 27 y 32,34 s, con la misma vuelta de 162,9 s en los dos.
- El giro continuo (opción B) requiere motores de velocidad variable y queda como frente nuevo no tomado.

**How to apply:**
- Con vaivén y D8, chequear siempre la pausa necesaria en `kinetics_report.md` antes de bajar `hold_s`.
- El STOP 911 falló una vez (causa sin encontrar). Desde el 2026-12-09 también apaga 920 y 921; la prueba de ese día frenó todo en el primer Go. Con la 911 ya activa también frenó en dos Go seguidos (ya tiene WrapAround y AutoStop activados); la falla original sigue sin causa.
- Luces (2026-12-09): David aprobó la frase de 4 tiempos (movimiento, llegada, espectáculo, anticipación), colores complementarios por aro y sin música. Las tres vueltas están cargadas (seq 921, 56 cues; lanzador 920): V1 azul/ámbar a 6 BPM, V2 rojo/cian a 10, V3 magenta/verde a 15, más un cierre a negro. David aprobó la V1 en el 3D; la corrida completa con la V2, la V3 y el cierre todavía no la vio. Show guardado el 2026-12-09 a las 16:10.
- El generador está en el repo: `scripts/generate_ma3_luces_vaiven.py` (`make ma3-luces`, GUIA_MARCOS §8.6), commit 1dbe68c en la rama de diseño, sin push (2026-12-09). En la consola los nombres siguen siendo los viejos («Cae N EXT»); el repo usa el id del marco. En MA3 el Zoom va al pool 6 (Focus). Los phasers con fase por paso se arman como presets con build_phaser (2.21 en adelante, 4 por vuelta).
- Generador multi-tipo (2026-12-09, commit e48f189 local en la rama, sin push): catálogo `data/ma3_fixture_models.json` (cero/sentido del pan por tipo: K10 180/−1, Mini-B y Mini-B Spot 90/−1), looks por tipo, rueda a la ranura más cercana, piso de la vuelta blanca a 3 Hz por luz. Corrigió el alzar, que estaba girado 90° (la V1 que David aprobó lo tenía). David lo vio en el 3D del «show ejemplo clientes» (2026-12-09): los haces van en el sentido de la inclinación. Commit d34caeb: listas de fixtures de presets solo con FID o «a Thru b».

Relacionado: [[project-marcos-inclinables]], [[project-datos-electricos-genericos]].

**Cierre (2026-12-13):** David eligió rescatar y cerrar. El generador, el catálogo, los tests y la guía están en main
(PR #95), con números del bloque 920-999 y golpes con haz cerrado por defecto (D4; `--golpe blanco` a pedido). Ese plan
no se probó en consola y **no se manda a «show ejemplo clientes»**: ahí las luces ya están en las SQ 104 y 107.
