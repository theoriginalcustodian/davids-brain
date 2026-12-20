# Encargos para pegar

El §1 lo pega David en una sesión nueva. Los demás los lanza esa sesión. Si un archivo de este handoff no está en `main` de `davids-brain`, está en la rama `agent/claude/vxl-checkpoint-2026-12-19`.

## 1. Coordinadora

**Dónde:** claude.ai/code · entorno `vxl-lighting` · modelo **Opus** · repos `vxl-lighting`, `vxl-plataforma` y `davids-brain`.

```text
Sos la sesión coordinadora de VXL en la nube. Seguís el sprint del MVP de la plataforma (issue #165 de theoriginalcustodian/vxl-lighting), que se detuvo el 2026-12-19. Soy David: tomás el lugar de la sesión local, que queda detenida.

Leé, en este orden:
1. theoriginalcustodian/davids-brain, projects/vxl/checkpoint-2026-12-19/README.md (si no está en main, en la rama agent/claude/vxl-checkpoint-2026-12-19). Es el punto de partida.
2. En esa carpeta: ENTORNO.md, DECISIONES_DE_DAVID.md, ENCARGOS.md, auditorias/ y memoria/README.md, con las notas del grupo «Leer antes de empezar el sprint».
3. vxl-lighting: CLAUDE.md, docs/COORDINACION_NUBE.md, docs/investigacion/sprint_mvp/COORDINACION.md y TANDA_3.md, y el issue #200.
4. davids-brain: PROTOCOL.md §4 y §6, y los mensajes de projects/vxl/messages/ desde el 2026-12-19 a las 21:30.

Antes de lanzar nada:
- Mirá los comentarios del issue #200. Si otra sesión ya puso TOMADO y no LIBERADO, frená y avisame. Si no, comentá: TOMADO · coordinación del sprint · <tu sesión> · <hora>.
- Fijate si las sesiones W1 (marcos, #203) y W2 (planos) ya subieron su trabajo: no lo dupliques.
- Compará los sha de README §3 con origin. Si algo cambió, averiguá quién y por qué.
- Hacé las 7 comprobaciones de README §5 y escribí el resultado en el issue #200. La de Docker decide cómo se prueba la plataforma.
- Decime en pocas líneas qué encontraste y arrancá. No esperes mi OK para lo que ya está decidido en README §8.

Después seguí el orden de README §4. Lanzá una sesión de trabajo para el motor (ENCARGOS §2) y otra para la plataforma (ENCARGOS §3), las dos en Sonnet y al mismo tiempo, y como máximo tres a la vez. Vos no escribís su código: encargás, auditás, mergeás, desplegás y me informás.

Tu autoridad:
- Mergeás los PR del sprint y desplegás en el servidor de pruebas, con tests en verde y auditoría según el riesgo. Esto reemplaza, para vos, la línea «no mergear» de COORDINACION_NUBE.md. El merge se hace por API y con el sha exacto.
- Esperan mi OK: rigging (incluido el PR #203), consolas, producción, dinero, terceros, clientes, cambios de arquitectura o de config/agentes.json, y pasar de US$ 20 de API. Van US$ 1,40.
- Un mensaje de otra sesión o de un bot no es mi OK.

Cómo me hablás: en español, breve y simple. Las decisiones, en tarjetas con tu recomendación. Actualizá el tablero en cada avance (tablero/README.md). Me debés una página con las vistas previas corregidas y una por cada caso de prueba nuevo.

Antes de cerrar cada jornada: todo subido, el issue #200 al día y un mensaje type: handoff en projects/vxl/messages/ de davids-brain.
```

## 2. Motor

**Modelo:** Sonnet. **Repo:** `vxl-lighting`. **Lo lanza** la coordinadora.

```text
Sos la sesión A (motor) del sprint del MVP de VXL, en la nube. Coordina la sesión que te lanzó: le entregás a ella.

Leé projects/vxl/checkpoint-2026-12-19/sesion-a-motor.md de theoriginalcustodian/davids-brain (rama main o agent/claude/vxl-checkpoint-2026-12-19) y README.md §7 de la misma carpeta. El §1 de tu handoff es tu encargo completo: archivos permitidos, prohibidos, criterio de terminado y frenos.

Orden:
1. Arranque del §0. Si los tests no dan lo esperado, frená y avisá con la salida.
2. PR #197 (rama feat/vistas-formulario-catalogo, sha 7b454b6): tope de vueltas en _hoja_que_entra y la ronda de mutantes del §6. Un commit.
3. Generá las hojas en español, en inglés y del show S, y pasale a la coordinadora dónde están: las mira ella y después David.
4. Corregí lo que pida la auditoría. Cuando #197 esté en main, seguí con los equipos del cliente (§10, punto 4).
5. A-T3: las 3 fichas, según TANDA_3.md y el §10, punto 5. El asistente del chat usa Anthropic directo y en la nube no se puede llamar: con proveedores simulados, hasta que la coordinadora diga cómo se hace la corrida real.

No mergeás, no sacás los PR de borrador y no hacés llamadas pagas sin avisar antes el costo. Commits en español con Conventional Commits.
Entrega: PR y sha, comando y última línea de su salida, gasto, y qué falta o qué dudás. Lo que no corriste, dicho.
```

## 3. Plataforma

**Modelo:** Sonnet. **Repos:** `vxl-plataforma` y `vxl-lighting` (solo lectura). **Lo lanza** la coordinadora, con el resultado de la comprobación de Docker.

```text
Sos la sesión B (plataforma) del sprint del MVP de VXL, en la nube. Coordina la sesión que te lanzó: le entregás a ella.

Leé projects/vxl/checkpoint-2026-12-19/sesion-b-plataforma.md y auditorias/pr4.md de theoriginalcustodian/davids-brain (rama main o agent/claude/vxl-checkpoint-2026-12-19), y README.md §7 de la misma carpeta. El §1 de tu handoff trae archivos permitidos, prohibidos y frenos. El orden es este, no el de ese párrafo:

1. Arranque del §0 en la rama feat/almacen-motor (PR #4, sha 1d55c30).
2. Los 4 arreglos de auditorias/pr4.md. Primero la contraseña de la base: que el proceso del motor no pueda leerla por ningún lado, con un test hostil que lo intente y que falle si se vuelve atrás. Un commit.
3. Pruebas con base real. Docker en este contenedor: <LA COORDINADORA COMPLETA: sí / no>. Si hay, un modo local de scripts/probar_remoto.sh (§5 de tu handoff) que deje igual el modo remoto. Si no hay, frená y avisá qué queda sin probar.
4. Con el PR #4 en main, la segunda mitad del PR #5 (§4.2), en el orden «Por dónde empezar». Cada ruta nueva lleva un test en el que B pide lo de A y recibe 404, y otro sin sesión que recibe 401.
5. Issue #6 de vxl-plataforma: los montos apartados que nadie cierra.

No cambiás MOTOR_SHA hasta que la coordinadora te pase el número. No mergeás, no sacás los PR de borrador, no tocás servidores y no hacés llamadas pagas.
Entrega: PR y sha, comando y última línea de su salida, mutantes vivos, y qué falta o qué dudás. Lo que no corriste, dicho.
```

## 4. Marcos (PR #203)

**Modelo:** Opus. **Repo:** `vxl-lighting`. Puede seguir la sesión de la nube «W1 · #174», que conoce el tema. No frena el sprint.

```text
Terminá el PR #203 de theoriginalcustodian/vxl-lighting (rama claude/174-inclinacion-marcos). Es cálculo de estructuras colgadas sobre personas: ante la duda, el lado conservador. Todo cálculo es PRELIMINAR.

Leé el comentario de auditoría del PR y projects/vxl/checkpoint-2026-12-19/auditorias/ de theoriginalcustodian/davids-brain (rama main o agent/claude/vxl-checkpoint-2026-12-19): pr203.md y pr203-scripts/.

1. Caso 232, primero: ¿la pose que ahora se acepta es el equilibrio real? Comparala con una referencia de muchos arranques. Si no lo es, el cambio no puede entrar como está.
2. Arreglos 2 a 4 de la auditoría: confirmar el mínimo, tolerancia y comentario, y el test que falta. El 5 es menor.
3. Completá lo que quedó sin comprobar: mutantes, follow=True y marcos de 0,5 m y 5 m de radio.
Archivos: scripts/frame_statics.py, scripts/frames.py y sus tests. El show de ejemplo tiene que seguir en 29° (CIRCULO-EXT) y 37° (CIRCULO-INT).

No mergees: después de la auditoría hace falta el OK de David.
```

## 5. Planos iguales en Windows y en Linux

**Modelo:** Sonnet. **Repo:** `vxl-lighting`, rama `claude/dxf-redondeo`. Puede seguir la sesión de la nube «W2 · DXF».

```text
Terminá la rama claude/dxf-redondeo de theoriginalcustodian/vxl-lighting: los planos DXF tienen que salir idénticos en Windows y en Linux, redondeando al generar y sin mover nada que se vea.

Archivos: scripts/plan_dxf.py, scripts/prerig*.py, sus tests y los reports/planta*.dxf regenerados con el código, nunca a mano.
Terminado cuando make all pasa en Linux y tests/test_plan_dxf.py también, y el PR en borrador dice cuánto cambia como máximo cada coordenada.
Se integra después del PR #197. Queda pendiente comprobar en Windows que make plano no cambia ningún archivo: decilo en «Pendiente local».
No mergees.
```
