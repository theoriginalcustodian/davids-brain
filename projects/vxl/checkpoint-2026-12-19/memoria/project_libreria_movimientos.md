---
name: project_libreria_movimientos
description: "David pide guardar cada movimiento y diseño de luces probado en una librería reutilizable; ideas pendientes (haces que se alzan, ola)"
metadata:
  node_type: memory
  type: project
  originSessionId: 543f604c-32fd-49dc-94e8-ca072e92e06b
  modified: 2026-12-09T17:33:00.754Z
---

2026-12-09: David pidió que todo lo que se programa (vaivén de marcos + luces, frase de 4 tiempos, colores complementarios, haces que se alzan hacia el lado que sube, abanico en «ola») se vaya guardando en una **librería de movimientos y diseños de iluminación** reutilizable entre shows. Todavía no se decidió el formato ni se empezó («no hagas nada de momento»). **2026-12-09: David dio el OK para arrancarla dentro de la skill de diseño ([[project_skill_diseno_iluminacion]]).**

Ideas registradas como candidatas:
- Frase de 4 tiempos sincronizada con el vaivén (V1–V3 cargadas en «pruebas circulos concentricos», generador `scripts/generate_ma3_luces_vaiven.py`, PR #75).
- Haces que se alzan 60° hacia el lado que sube: cargado en la 921 y visto bien por David (AIM medido, pan en %), commit 80f6422.
- Vuelta blanca (seq 922, a mano): punto blanco de haz cerrado que corre por cada aro en sentidos opuestos; acelera en 30 s de 200 a 25 ms entre luces; final: haces al centro → se elevan 75° → vuelta 360 de pan → golpe y negro. Aprobada por David, show guardado 17:08:55, commit 5832cf7 (sin push). David pidió dejarla tal cual: las próximas modificaciones van a OTRA secuencia, no se toca la 922. Fix 207bbb6: el pan del K10 en el 3D gira al revés (PAN_SIGN = -1, haz hacia (sen p, cos p)); presets del final 2.33–2.38 recalculados, show guardado 17:18:59. Los «Alzar hacia O/E» (2.13/2.15) probablemente quedaron cambiados de lado, pero David pidió dejarlos así. **Corrección final (commit 67c38e7):** rumbo = PAN_ZERO_DEG + PAN_SIGN·pan = (180, −1) en el K10; David confirmó en el 3D que los 26 haces convergen en el centro del piso (presets 2.33–2.38 actualizados).
- **Cono abierto** (posición de haces, pedida por David 2026-12-09): el «al centro» con el cero del pan en 0° en vez de 180° da un cono que se abre hacia afuera desde los aros. Guardado en la consola como presets 2.39 «Cono abierto EXT» y 2.40 «Cono abierto INT» (se calcula con el generador poniendo PAN_ZERO_DEG = 0).
- «Ola»: abanico de haces con inclinación progresiva entre fixtures vecinos (referencia: video DAGE Lighting Show 2018, FK-3820, youtube.com/watch?v=Bkh1pPvUQos). A David le gusta.

**2026-12-09: David la dejó como issue #77** para cuando haya más diseños: ahí está el inventario LIB-01..05 con presets, secuencias, commits y dónde está cada cosa. Al sumar un diseño probado, agregarlo como comentario en el #77. Ojo: `docs/LIBRERIA_DISENOS.md` del PR #76 tiene fichas desactualizadas (LIB-02) y le faltan la vuelta blanca y el cono abierto.

**2026-12-15: David pasó un video de una arena con aros concéntricos y pidió guardar sus efectos.** Fichas LIB-06 a LIB-12 (remolino, remolino que se da vuelta por la estrella, onda que se abre, túnel, faro, chispas azules, arcos rojos), mergeadas en el PR #115. **Ya programadas y vistas en el 3D** en el show MA3 «Biblioteca de Efectos» (copia de «show ejemplo clientes psn»): SQ 146–153 en blanco y 166–173 en cian (sin 171); fichas en `probado 3D` (PR #116 mergeado 2026-12-15). SQ 154 (blanco) y 174 (cian): muestra en bucle de 10 s por efecto, todavía sin anotar en el registro de `grandma3/notes.md`. A pedido de David se sumó un círculo parado al fondo (copia de EXT: 6301, K10 611–616, Mini-B Spot 711–716, universo 7, centro x 0 y 11,6 z 7, SQ 155) y otro interior concéntrico (copia de INT: 6401, Mini-B 811–816), más dos truss parados de 14 m en línea con la punta trasera de los laterales, x ±9 y 11,2, de 0,9 a 14,9 m, para la continuidad techo-fondo que pidió David (TORRE-IZQ 6501–6503 con 111–117 y 211–217; TORRE-DER 6601–6603 con 121–127 y 221–227); se borraron las 6 piezas PRERIG y la planta horizontal subió 5,2 m; todo sumado a todos los efectos (SQ 146–154 y 166–174) y con demo propia en la SQ 156; presets propios 4.101–4.104, 6.101, 2.109, 1.128, 1.129 y 1.131: solo en ese show, no está en el spec ni tiene cálculo de rigging. David detectó que en los truss rectos las luces salían hacia afuera (el giro fijo solo sirve en aros): corregido con haces tangentes a un círculo. Faltan su aprobación, la vista desde el público y el enlace original del video.

**Why:** que los diseños probados no se pierdan en un show de pruebas y se puedan reaplicar a otros rigs.
**How to apply:** antes de programar otro efecto, proponer dónde entra en la librería; no arrancar la librería sin el OK de David. Relacionado: [[project_circulos_concentricos]].

**Laterales horizontales (2026-12-15, pedido de David):** en «Biblioteca de Efectos» quedaron centrados con el círculo grande (centro y 5: truss de y 0 a 10, luces de y 0,5 a 9,5), con su apuntado recalculado y el show guardado. Queda 1 m de hueco con los truss verticales (cara en y 11). David no quiso agregar tramos ni adelantar el resto. El tipo H40V-L200_NEGRO quedó importado sin uso.

**Solo círculos (2026-12-15, pedido de David: «queda todo muy cargado»):** las SQ 146–154, 156, 166–170 y 172–174 usan solo los 36 equipos de los cuatro círculos (techo y fondo); los tramos rectos y verticales siguen montados pero apagados. La versión con todo quedó en el show «Biblioteca completa». Criterio: en esta biblioteca, menos equipos encendidos a la vez.

**Control por estructura (2026-12-15, pedido de David):** cada truss y cada círculo tiene grupo y secuencia propios con el mismo número: 181 círculo techo grande, 182 techo chico, 183 fondo grande, 184 fondo chico, 185 truss frente, 186 truss fondo, 187/188 lateral izq/der, 189/190 vertical izq/der. Cues 1–7 = remolino, estrella, espejado, onda, túnel, faro, chispas; 8 = arcos rojos (solo círculos). Página 4 «ESTRUCTURAS»: fader 201–210 con Go+, tecla 101–110 Off. Presets 1.141 (onda que recorre la estructura) y 1.142 (chispas). El color va en la parte 1 con entrada 0 para que la rueda no barra colores.

**Generador de efectos (issue #119, 2026-12-15):** pasar al repo el armado automático de presets, grupos y secuencias por estructura desde el spec (`make ma3-efectos`), determinista, sin IA. Los scripts de prueba están copiados en el issue como referencia. Nació del video «Ai auto correct prolight» (consola china, sin datos técnicos).
