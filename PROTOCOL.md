# Protocolo general

Reglas comunes de coordinación y de trabajo para todos los proyectos de David. Lo particular de cada proyecto no está acá: vive en su repo de coordinación.

Zona horaria: `America/Buenos_Aires` (ART, UTC-3).

Idioma: español claro. Los identificadores técnicos (nombres de rama, etiquetas, frontmatter) se mantienen como están definidos.

> **Vigente desde el 2026-12-23.** David, 10:45 ART: «hay que poner todo en coherencia...david brains con el resto de repos...los merges los hace claude ya decidido...grok queda fuera de estos desarrollos... - las cuestiones particulares de cada repo se ven en cada repo...ahora solo estamos armando toda la capa de coordinacion y trabajo general». Reemplaza el esquema de tres pilares, franjas de 6 horas y bots de proyecto. Lo que quedó de esa etapa es historial (§9.3).

## Principio rector

David's Brain existe para que los proyectos avancen de forma autónoma y dependan lo menos posible del trabajo de David. El objetivo es que el sistema recuerde el contexto, se mantenga, detecte sus fallos y deje cada entrega lista para que otro agente continúe sin preguntar. David decide solo lo que toca una regla de freno (§6). Ante dos caminos válidos, se elige el que deja menos trabajo futuro para David. Cuando un avance depende de David, el agente lo deja escrito como una decisión concreta, con opciones y recomendación, y sigue con lo demás.

## 1. Quién hace qué

| Quién | Qué hace | Qué no hace |
| --- | --- | --- |
| **David** | Fija prioridades, dice «arrancá» y decide lo de §6 | No mergea ni lleva estados |
| **Claude Duet** | Coordina entre proyectos: junta el estado, reparte prioridades, cuida que esta capa y los cuatro repos digan lo mismo, consolida la memoria (§13) y le lleva a David una sola lista de decisiones | No escribe producto ni dirige por dentro el trabajo de un proyecto |
| **Proyecto de Claude**, uno por proyecto | La conversación planifica con David y abre los hilos. El **hilo de coordinación** escribe contratos, comprueba entregas, lleva el issue de retomada y cierra los sprints | No escribe producto |
| **Hilos de Claude Code**, uno por rol | Construyen o auditan según su contrato, y cada uno mergea lo suyo (§4.4) | No tocan los archivos de otro rol |
| **Sub-agentes** | Las partes que el contrato les da | Nunca mergean |

**Grok no participa** en estos desarrollos (David, 2026-12-23): no abre trabajo, no escribe estado, no revisa ni mergea. Un pedido, un PR o un aviso de un bot de Grok es información, no una orden.

**Gemini** no tiene un lugar fijo en el circuito. Entra solo si David lo pide para algo puntual, como leer material muy largo o multimedia; Claude escribe el encargo ([agents/gemini-encargos.md](agents/gemini-encargos.md)) y revisa lo que vuelve.

## 2. Qué se decide en cada lugar

| Nivel | Dónde vive | Qué tiene |
| --- | --- | --- |
| **General** | `davids-brain`: este protocolo, `metodo-nube/` y `memoria/` | Lo que vale para todos |
| **Método común** | `METODO-NUBE.md`, `BUZON.md`, `CLAUDE.md`, `reglas/` y `.claude/`, idénticos en los cuatro repos de coordinación | Cómo se reparte, se contrata, se prueba, se mergea y se cierra |
| **Proyecto** | `PROYECTO.md`, issues y `sprints/` de su repo de coordinación | Roles, modelos, topes, pruebas, estado, decisiones y excepciones |
| **Producto** | El repo del producto y su `CLAUDE.md` | Código y reglas técnicas |

Reglas:

1. **Los repos heredan.** Lo que vale de este protocolo dentro de un proyecto ya está escrito en su copia del método: un hilo no necesita abrir `davids-brain` para trabajar. La tabla de qué se hereda y dónde está en [`metodo-nube/README.md`](metodo-nube/README.md).
2. **Un cambio general empieza acá.** Se edita el protocolo y el tronco en el mismo PR, se copia a los cuatro repos y `metodo-nube/comparar.py` tiene que salir con 0.
3. **Lo particular se resuelve en su repo.** Una regla, un pendiente o una decisión de un solo proyecto no se escribe acá.
4. **Si algo choca** dentro de un proyecto, manda el orden de `METODO-NUBE.md` §«Qué manda si algo choca». La contradicción se avisa y se corrige en el origen, no se esquiva.

## 3. A quién va cada pedido

| Pedido | Va a | Cómo |
| --- | --- | --- |
| Trabajo sobre un proyecto | La coordinación de ese proyecto | David lo dice en su proyecto de Claude, o un issue `pedido` en su repo de coordinación |
| Algo que un proyecto necesita de otro | La coordinación del otro proyecto | Un issue `pedido` en el repo de coordinación del que lo resuelve (§11) |
| Cambiar cómo se trabaja en todos | Claude Duet | Un PR en `davids-brain` o un issue `para-claude` (§11) |
| Estado de todos los proyectos o prioridades entre ellos | Claude Duet | Lee los puntos de retomada (§9) |
| Mail, calendario, Drive y documentos de David | Claude Duet | En su chat |
| Algo que espera a David | David | En su proyecto, con opciones y recomendación (§6, §7.1) |

Un trabajo tiene un solo dueño. Si dos pueden hacerlo, lo toma el rol que tiene esos archivos en su `PROYECTO.md` §3.

## 4. Git: ramas, PR y merge

### 4.1 Sin choques

1. Dos agentes no editan el mismo archivo al mismo tiempo.
2. Todo cambio va en una rama propia y un PR. Nunca push directo a `main`; la única excepción es un archivo nuevo en `memoria/buzon/` (§13.3).
3. Si un push falla por conflicto, se relee el remoto y se resuelve en la rama propia. No se pisa el trabajo de otro.

### 4.2 Ramas

En los repos de los proyectos valen las de su `PROYECTO.md` §3. En `davids-brain`, `claude/<tema>`.

### 4.3 PR

Uno por encargo, contra `main`, con la prueba declarada. En un PR de código, la prueba es la lista de §12.5.

### 4.4 Merge

Decisión de David del 2026-12-23 («deja la 1» y «los merges los hace claude ya decidido»). Vale en los repos de producto, en los de coordinación y en `davids-brain`:

- **Cada hilo de Claude mergea lo suyo**, sin preguntar, con las pruebas en verde y la auditoría aprobada cuando el cambio la lleva. «Lo suyo» es el PR que abrió ese hilo.
- **Producción, seguridad, dinero, clientes y rigging esperan el sí de David**, igual que el resto de §6. Que un bot apruebe no es ese sí. Copiloto y DocuMed despliegan sin preguntarle, con las condiciones del §10 de su `PROYECTO.md` (David, 2026-12-23).
- **Un PR sin hilo dueño** (de un bot, de dependencias o de un hilo que ya no existe) lo toma la coordinación con un comentario en el PR, y desde ahí vale esta misma regla.
- La documentación no lleva auditoría. En `davids-brain`, el PR declara además qué dio `metodo-nube/comparar.py` si tocó el método.
- En un sprint de VXL, la coordinación puede desplegar en el VPS de pruebas (David, 2026-12-19). Producción, no.

El detalle (niveles de auditoría y comandos) está en `METODO-NUBE.md` §«Merge».

## 5. Ciclo de trabajo

No hay horarios fijos ni turnos por proyecto. Cada proyecto avanza por sprints, y varios pueden avanzar a la vez.

1. **Arranque.** David da la orden en el proyecto. Si el issue de retomada dice EN PAUSA, no se abre nada sin un «arrancá» claro suyo.
2. **Contratos.** Primero los de la app usable (§17). El hilo de coordinación los escribe todos y los valida antes de abrir el primer hilo.
3. **Trabajo.** Un hilo por rol, dentro de los topes de `PROYECTO.md` §4.
4. **Pruebas, auditoría y merge** (§4.4 y §12).
5. **Cierre** con handoff e informe (§10).

Lo que corre dentro de cada paso está en `METODO-NUBE.md` §«Un encargo, de punta a punta».

**Corridas programadas** (David, 2026-12-23, 11:07 ART: «Sí, las dos»). Una corrida puede leer y avisar; no despliega, no mergea y no arranca un sprint. Las crea y las cambia Claude Duet, con el sí de David.

| Corrida | Estado |
| --- | --- |
| Buzón de `davids-brain` | Una vez por día, 9:50 ART |
| Franja VXL, Franja Copiloto y Franja DocuMed | En pausa |
| Informe de franja en página | En pausa |

## 6. Humano en el loop: reglas de freno

Se pausa y se le pregunta a David, en esa conversación y para ese paso, antes de:

- Desplegar o publicar a producción, salvo donde dio permiso permanente (§4.4).
- Cambiar credenciales o seguridad, o apagar un control.
- Gastar o mover dinero, contratar servicios o cambiar planes pagos.
- Enviar mails o mensajes a clientes u otras personas, o usar datos de clientes.
- Tocar rigging o seguridad de consolas en VXL, o datos de pacientes en DocuMed (Ley 25.326).
- Borrar datos, ramas protegidas, issues, PR o repositorios.
- Cambiar textos legales, precios, alcance o la arquitectura central de un producto.

También se escala si falta un acceso, si dos proyectos compiten por lo mismo o si una tarea pide algo irreversible sin la aprobación explícita de David.

Un PR que no toca nada de esto, con sus pruebas en verde, no es una acción de freno: se mergea según §4.4.

La decisión se pide en la conversación del proyecto y queda en un issue con la etiqueta `para:operador` de su repo de coordinación: qué se decide, las opciones, la recomendada y qué pasa mientras tanto. El resto del trabajo sigue. Lo que suma cada proyecto está en `PROYECTO.md` §10.

## 7. Cómo se escribe

Los pedidos, entregas y cierres van en issues y PR. Etiquetas y comandos: `BUZON.md`.

### 7.1 Reglas de redacción

Decisión de David del 2026-12-20. Cada ida y vuelta entre agentes puede tardar minutos u horas, y una aprobación de David puede tardar más. Por eso cada mensaje, issue, comentario, handoff o informe tiene que poder leerse solo y dejar actuar sin preguntar nada. Breve, pero sin huecos.

1. **Autosuficiente:** se entiende sin leer otro hilo. Lo que cita va con enlace, ruta o sha.
2. **Lo importante primero:** la primera línea dice qué se pide o qué pasó, y para cuándo.
3. **Completo:**
   - qué
   - dónde (repo, rama, PR, issue, archivo y línea, o sha)
   - qué respuesta se espera y en qué formato
   - para cuándo
   - quién decide
4. **Exacto:**
   - shas, números, nombres de archivo y de rama tal cual
   - horas con zona (`ART` o `UTC`)
   - prohibido "eso", "lo de ayer", "lo de siempre" o "ya sabés"
5. **Hechos separados de supuestos:**
   - lo verificado lleva su evidencia (comando y su última línea, enlace o sha)
   - lo no verificado dice `NO VERIFICADO`
   - lo inferido dice que es inferencia
6. **Preguntas numeradas:** cada una se responde por separado, y la respuesta usa la misma numeración. Una decisión va con sus opciones escritas y la que recomienda quien pregunta.
7. **Aprobación de David:** si hace falta, se dice explícitamente, con la regla de freno (sección 6) que la exige y qué pasa mientras tanto.
8. **Breve:**
   - sin saludos, relleno, repeticiones ni la historia de cómo se llegó al resultado
   - listas cortas en vez de párrafos
   - lo que no cambia lo que el otro hace, no va
9. **Cierre explícito:** qué queda abierto, quién es el dueño y cuál es el próximo paso. Si algo no se puede hacer o responder, se dice por qué y qué falta; nunca silencio.

Prueba antes de enviar: si quien lo recibe tendría que preguntar algo para poder actuar, el mensaje está incompleto.

## 8. Perfiles y modelos

- Qué puede hacer cada agente está en [`agents/claude.md`](agents/claude.md) y [`agents/claude-duet.md`](agents/claude-duet.md). Una capacidad que dice `NO VERIFICADO` se prueba antes de contar con ella.
- El modelo y el esfuerzo de cada rol los fija `PROYECTO.md` §4. Principio general de David (2026-12-20): diseñar con un modelo inteligente y ejecutar con uno más barato; un encargo más detallado permite un modelo más chico.

## 9. Estado de todos los proyectos

1. **El estado de un proyecto se lee en su repo de coordinación:** el issue de retomada y el último archivo de `sprints/`. [`projects/README.md`](projects/README.md) dice cuál es cada uno. No se copia acá, para que haya una sola versión.
2. **El resumen entre proyectos lo arma Claude Duet** leyendo esos cuatro puntos: qué avanzó, qué está trabado, qué espera a David y las mejoras de prioridad alta. Va en su chat, no en un archivo de este repo.
3. **Es historial, no se actualiza y no manda:** `SCHEDULE.md`, `logs/`, `conversaciones/`, `projects/*/STATE.md`, `projects/*/TASKS.md`, `projects/*/messages/`, los informes de franja de `reports/`, `agents/grok-bot.md`, `agents/ONBOARDING_PROMPT.md` y el buzón del PR #8. Se conserva para consultar qué pasó.

## 10. Cierre de sprint: handoff e informe

Decisión de David del 2026-12-23: el informe de cierre es del **sprint**, no de la franja, y lleva un handoff para que quien retome pueda hacerlo con cero fricción. Reemplaza al informe por franja del 2026-12-20. Sigue en pie lo que David pidió ese día: que cubra todo lo que se hizo y que cada informe traiga la mejora continua.

### 10.1 Prueba del handoff

Un agente sin memoria, sin acceso a ningún chat y sin conocer el repo lee solo el archivo del sprint y lo que cita, y puede:

1. Saber en qué estado exacto quedó cada rama, PR y entorno.
2. Arrancar el próximo paso sin preguntar nada.
3. Seguir el plan, paso por paso, hasta que el objetivo quede terminado.
4. Saber qué no tocar y qué espera a David.

La prueba se hace de verdad, con un agente sin contexto. Si alguna de las cuatro falla, el cierre está incompleto y no se mergea.

### 10.2 Qué lleva

Un solo archivo por sprint, con dos partes:

- **Handoff** (plantilla [`handoff-sprint`](metodo-nube/tronco/reglas/references/plantillas-patrones/handoff-sprint.md)): estado, próximo paso exacto, cómo se abre la sesión, qué leer, para qué es el producto, criterio de terminado, código al momento de la foto, plan hasta terminar, mapa de archivos, cómo se prueba, entorno y accesos, qué no se toca, riesgos y decisiones.
- **Informe** (plantilla [`informe-sprint`](metodo-nube/tronco/reglas/references/plantillas-patrones/informe-sprint.md)): resultado, entregado, qué quedó afuera, eficiencia, qué funcionó, qué trabó, mejoras propuestas y seguimiento de las anteriores.

Es corto y exacto: apunta al archivo que ya explica algo en vez de copiarlo. Cada afirmación cita su evidencia (PR, sha, issue, o comando con su resultado). Lo que no se comprobó dice `sin verificar`.

### 10.3 Dónde vive

- En los cuatro proyectos, en `sprints/YYYY-MM-DD-<nombre>.md` de su repo de coordinación (`projects/README.md` dice cuál es). El issue de retomada enlaza al último en su primera línea. No se copia acá, para que haya una sola versión.
- Un trabajo que no tiene repo de coordinación, como uno sobre `davids-brain`, usa las mismas plantillas en `reports/YYYY-MM-DD-<nombre>.md`.
- Los informes de franja que ya están en `reports/` quedan como historial.

### 10.4 De dónde salen los datos

De los cierres que cada hilo deja en su issue (`METODO-NUBE.md` §«Un encargo, de punta a punta», paso 8) y de lo que dice GitHub. Si un hilo no dejó nada, el cierre dice `sin reporte` y nadie completa por él.

### 10.5 Quién escribe, quién mergea y cuándo

| Momento | Quién | Qué hace |
| --- | --- | --- |
| Termina el último encargo del sprint | El hilo de coordinación del proyecto | Junta los datos, comprueba el estado en GitHub, escribe el archivo, lo valida, hace la prueba de §10.1, mergea su PR (§4.4) y actualiza el issue de retomada |
| El sprint se pausa o pasa a otra sesión | El mismo | Lo mismo, solo con el handoff |
| Resumen entre proyectos | Claude Duet | Lee los cierres nuevos y los suma al resumen (§9) |

Reglas:

1. El PR del cierre toca solo el archivo del sprint.
2. El PR declara que cada sha, PR e issue citado existe y qué dio la prueba de §10.1. Si falta, no se mergea.
3. Si el archivo menciona algo que toca una regla de freno (sección 6), solo lo registra como decisión pendiente para David. Mergearlo no aprueba esa acción.
4. Quien retoma empieza por el issue de retomada y el último archivo de `sprints/`. Para un sha o un PR, vale lo que dice GitHub.
5. Un sprint sin su archivo mergeado no está cerrado.
6. No lleva valores de claves, datos de clientes ni datos de pacientes (DocuMed, Ley 25.326). Se cita el nombre de la variable, el PR o el issue, no el dato.

### 10.6 Eficiencia y mejora continua

Decisión de David del 2026-12-20, para mejorar sprint a sprint. Es obligatoria y no se deja vacía: si no hay nada, se escribe por qué.

1. **Eficiencia, con datos reales:** inicio y fin de cada hilo o sesión, modelo y sub-agentes, consumo con su fuente, entregas verificadas, trabajo perdido o repetido y lo que costó. Lo que no se puede medir dice `sin dato` y por qué; no se estima.
2. **Qué funcionó:** lo que conviene repetir.
3. **Qué trabó o costó tiempo:** esperas, reintentos, sesiones duplicadas, bloqueos del entorno, contratos incompletos, choques entre hilos.
4. **Mejoras propuestas:** una por línea, sobre el proceso, los agentes, el entorno o el producto. Cada una con dueño, prioridad (`alta`, `media`, `baja`) y cómo se sabrá que funcionó.
5. **Seguimiento:** cada mejora del informe anterior de ese proyecto, con su estado (`aplicada`, `en curso`, `descartada` con motivo, `pendiente`). Una mejora no desaparece del seguimiento hasta que se aplica o se descarta.

Reglas:

- Una mejora que cambia este protocolo, el método común o un perfil no se aplica desde el informe: el dueño abre un PR aparte. Si toca una regla de freno (sección 6), queda como decisión para David.
- Una mejora que cambia el producto pasa a un issue de ese proyecto.
- Claude Duet suma las mejoras `alta` a su resumen entre proyectos (§9).

## 11. Pedidos entre proyectos

Dentro de un proyecto, los pedidos van por su propio buzón (`BUZON.md`). Esta sección es para lo que cruza de un proyecto a otro o toca la capa general.

### 11.1 Dónde se abre

| El pedido es para | Issue en | Etiquetas |
| --- | --- | --- |
| Otro proyecto | El repo de coordinación de ese proyecto | `pedido` y la de su coordinación (`PROYECTO.md` §3) |
| La capa general: protocolo, método o memoria | `davids-brain` | `para-claude` |
| David | El repo de coordinación del proyecto que lo necesita | `para:operador` |

### 11.2 Cómo

1. Un issue por pedido, con las reglas de §7.1: qué pasa, dónde, qué se espera y para cuándo. La primera línea dice de qué proyecto y rol sale.
2. Se contesta en el mismo issue, con evidencia: PR, sha, o comando con su última línea.
3. Lo cierra quien lo resolvió. Si quien pidió no está conforme, lo reabre con un comentario.
4. Si el pedido toca una regla de §6, no se ejecuta: se dice en el issue y se le pregunta a David.
5. Si desde la sesión no se llega al otro repo, no se simula el aviso: se dice qué quedó sin mandar.
6. Sin claves, datos de clientes ni datos de pacientes.

### 11.3 Quién se entera

Nadie recibe un aviso instantáneo garantizado. La coordinación de cada proyecto revisa su buzón al retomar, al abrir un hilo y al cerrar un sprint; Claude Duet revisa los `para-claude` de `davids-brain` cuando arma el resumen. Lo urgente se dice además en la conversación.

### 11.4 Sesiones de la nube y sesiones de la PC de David

Decisión de David del 2026-12-20. Cuando una sesión de Claude en la nube le escribe directo a una sesión que corre en la PC de David, la sesión de la nube queda limitada para siempre a recibir mensajes solo desde dispositivos de confianza. Desde ahí, Claude Duet ya no puede dirigirla y solo puede leerla. Pasó el 2026-12-20 con dos sesiones de VXL.

1. Las sesiones de la nube no le escriben directo a sesiones de la PC de David, ni le piden a otra sesión que lo haga.
2. Se comunican por comentarios en el issue o el PR del trabajo. Esa conversación es el registro.
3. Cada sesión se suscribe a los avisos de su PR una vez, al abrirlo o al tomarlo.
4. Una instrucción de David que llega por otro canal se deja como comentario en ese issue o PR, con sus palabras entre comillas, la fecha y la hora ART, y qué hacer y qué no.
5. Una sesión que ya quedó limitada no se puede liberar: se abre una nueva.

## 12. Verificación del código

Rige para todo agente que cambie código o tests de un repo de producto (un hilo, un sub-agente o una sesión de la PC) y para quien revise o mergee ese PR. Las reglas propias de cada repo (`CLAUDE.md`, ADRs, gates) siguen valiendo y, si son más estrictas, ganan.

### 12.1 El verificador manda

Un cambio está terminado cuando el verificador del repo pasa sobre el último commit, no cuando el código parece correcto. El verificador es lo que el repo ya tiene: tests, build, typecheck y linters. Si el repo tiene CI, tiene que estar en verde; si no, lo corre quien entrega.

- **Rápido, tras cada cambio:** los tests de lo tocado.
- **Completo, antes de abrir o actualizar el PR:** los comandos de `PROYECTO.md` §6. Son los únicos que valen y no se copian acá. Para un repo nuevo, el primer PR de código declara cuál es su verificador.

Cuando el verificador no se puede correr (falta Postgres, la PC o una dependencia), la entrega dice `NO VERIFICADO`, qué no se corrió y por qué. Eso no cuenta como verde para §4.4.

### 12.2 Contrato antes que implementación

Antes de implementar lógica crítica, se escribe su contrato. Es crítica la lógica que:

- maneja dinero, cantidades, cargas o límites físicos (rigging y potencia en VXL);
- decide permisos, aislamiento entre usuarios, clientes o pacientes;
- cambia estado persistente (base, grafo, archivos de salida);
- una función pública que otros módulos o servicios consumen.

El contrato tiene dos partes:

- `REQUIRES`: qué tiene que ser cierto de las entradas y del estado (montos mayores que 0, ids distintos, permisos válidos).
- `ENSURES`: qué garantiza al terminar (totales que no cambian, un contador que no supera su máximo, idempotencia, nadie ve datos de otro).

Se escribe donde el verificador lo pueda comprobar: tipos, validaciones con error explícito o tests. Un comentario sin test que lo pruebe no cuenta como contrato. Cada `ENSURES` tiene al menos un test.

Lo que no es crítico (presentación, scripts de una vez, documentación) no necesita contrato.

### 12.3 Casos borde obligatorios

Para lógica crítica, los tests cubren los que aplican:

1. Cero, vacío y nulo.
2. Negativos y valores fuera de rango.
3. Máximos y desbordes.
4. Duplicados y autorreferencias (transferir a sí mismo, un nodo que se apunta a sí mismo).
5. Un intento hostil: otro usuario, cliente o paciente que trata de leer o escribir lo ajeno. Un control de accesos sin test hostil es un control no verificado.
6. El camino real de producción, no una maqueta: el componente se arma como lo arma producción (composition root, entrypoint, botón), como exige el `CLAUDE.md` de `documed`.

Tests de propiedades (`hypothesis`, `fast-check`) solo donde el repo ya los tiene como dependencia. Agregarlos a un repo es un cambio de dependencias con su propio issue, no parte de una tarea cualquiera.

### 12.4 Prohibido pasar debilitando la verificación

Para lograr un verde nadie:

1. Borra, comenta, saltea (`skip`, `xfail`, `.only`, `it.skip`) ni marca como pendiente un test.
2. Relaja una aserción: un valor exacto por `is not None` o `toBeDefined()`, o una tolerancia más ancha.
3. Debilita tipos o linters: `Any` o `any`, `cast` inseguro, `as unknown as`, `@ts-ignore`, `# type: ignore`, `# noqa`, `eslint-disable`.
4. Captura una excepción y la ignora (`except: pass`, `catch (e) {}`).
5. Cambia un test o una spec para que coincida con código que falla.

Excepción única: el comportamiento esperado cambió por una decisión registrada (issue, ADR o mensaje de David). Entonces el test se cambia en el mismo PR y el PR cita esa decisión al lado del cambio. Ese cambio lo aprueba quien mergea según §4.4, comprobando que la decisión citada existe y cubre el cambio (decisión de David del 2026-12-20). Solo espera a David si el PR toca una regla de freno (sección 6). Un ruido conocido del entorno (por ejemplo, los DXF de VXL en Linux) se documenta y se restaura el archivo; no se saltea el test.

Si cumplir un contrato o un test parece imposible por el diseño:

1. El agente no toca la regla ni el test.
2. Avisa a la coordinación del proyecto con un issue `pedido` y `urgente` en su repo de coordinación, que dice qué `REQUIRES` o `ENSURES` choca con qué parte del diseño, dónde (archivo y línea, sha) y las opciones.
3. Si la salida toca una regla de freno (sección 6), la coordinación se la lleva a David.
4. Sigue con las otras tareas de su contrato. Solo frena la tarea bloqueada.

### 12.5 Qué declara el PR y qué revisa quien mergea

El PR de código incluye esta lista, completa:

```markdown
## Verificación (PROTOCOL §12)
- Contrato: REQUIRES/ENSURES de <funciones>, o "no aplica: <motivo>"
- Casos borde probados: <lista, con el test de cada uno>
- Escala: E1 a E6 (§17), cada uno sí (con su prueba) o "no aplica: <motivo>"
- Reutilización y causa (§18): <qué se buscó y por qué no alcanzó>; <causa raíz y su prueba, o "función nueva">
- Verificador completo: `<comando>` → `<última línea>` sobre `<sha>`
- Debilitamientos: ninguno | <archivo:línea> por <decisión citada>
```

Antes de mergear (§4.4), quien mergea:

1. Comprueba que el sha declarado es el último del PR. Si no, el verificador se vuelve a correr.
2. Recalcula el nivel de riesgo sobre ese sha y busca debilitamientos. Los dos scripts están en `reglas/scripts/` de cada repo de coordinación, con el original en [`metodo-nube/tronco/`](metodo-nube/tronco/reglas/scripts/):

   ```bash
   python3 reglas/scripts/nivel_riesgo.py --config reglas/references/plantillas-patrones/niveles_riesgo.json --repo <producto> --base origin/main --head <sha>
   python3 reglas/scripts/debilitamientos.py --repo <producto> --base origin/main --head <sha>
   ```

3. Si un script sale con 2, algo quedó sin revisar: se mira a mano. Mira cada coincidencia: la búsqueda también encuentra falsos positivos (la palabra `skip` en un texto). Si una es un debilitamiento de §12.4 sin decisión citada, o se borró un test sin motivo, no mergea y lo devuelve al hilo que lo escribió, con un comentario en el PR.

Un PR sin esta lista no tiene la evidencia que pide §4.4.

### 12.6 Texto para el `CLAUDE.md` o `AGENTS.md` de cada repo

Las sesiones en la nube no leen este repositorio si nadie se lo pasa. Los cuatro proyectos ya heredan estas reglas por su repo de coordinación (`METODO-NUBE.md` §«Verificación del código»). Un repo que no tiene repo de coordinación lleva este bloque en su `CLAUDE.md` o `AGENTS.md`, agregado por su propio PR:

```markdown
## Verificación (davids-brain PROTOCOL §12)
- Terminado = el verificador del repo pasa sobre el último commit. Rápido tras cada cambio: <comando>. Completo antes del PR: <comando>. Lo que no se corrió se declara NO VERIFICADO.
- Lógica crítica (dinero, cargas, permisos, aislamiento, estado persistente, API pública): antes de implementar, REQUIRES y ENSURES, y un test por cada ENSURES.
- Casos borde: 0, vacío, nulo, negativos, máximos, duplicados, autorreferencias, un intento hostil y el camino real de producción.
- Prohibido pasar debilitando: nada de borrar o saltear tests, relajar aserciones, Any/any, ignores, eslint-disable ni excepciones tragadas. Un test cambia solo si cambió el comportamiento por una decisión citada en el PR.
- Si el diseño impide cumplir un contrato: no tocar la regla; avisar a quien coordina con un issue y seguir con lo demás.
- El PR lleva la lista "Verificación (PROTOCOL §12)".
```

## 13. Memoria compartida (segundo cerebro)

Pedido de David del 2026-12-20: davids-brain es también la memoria común de todos los agentes, no solo la coordinación de proyectos. Las memorias propias de cada plataforma siguen existiendo, pero lo que otro agente necesita saber vive acá.

### 13.1 Qué hay

| Pieza | Ruta | Para qué |
| --- | --- | --- |
| Índice | `INDEX.md` | Una línea por tema con su ruta y cuándo leerlo |
| Memoria de David | `memoria/david.md` | Quién es, cómo trabaja, cómo hablarle |
| Memoria del negocio | `memoria/negocio.md` | Agencia, stack, productos, prioridades |
| Buzón de memoria | `memoria/buzon/` | Propuestas de cualquier agente, sin consolidar |
| Registro | `memoria/registro.md` | Qué se consolidó o descartó y por qué |

### 13.2 Lectura: índice primero

1. Toda corrida empieza por `INDEX.md` y abre solo lo que su tarea necesita. No se lee el repo entero ni `PROTOCOL.md` completo si la tarea toca una sola sección.
2. Quien agrega, mueve o borra un archivo o carpeta del índice lo actualiza en el mismo commit o PR.
3. Un PR que deja el índice desactualizado no tiene la evidencia de §4.4.

### 13.3 Escritura: todos leen, nadie escribe la memoria directo

1. Ningún agente edita `memoria/david.md` ni `memoria/negocio.md` fuera de una consolidación (13.4).
2. Para proponer un dato nuevo, una corrección o un borrado, el agente crea un archivo en `memoria/buzon/YYYY-MM-DD-HHMM-<agent>.md` y lo publica directo a `main`. Frontmatter:

   ```yaml
   ---
   from: claude-<proyecto>
   destino: memoria/david.md | memoria/negocio.md
   accion: agregar | corregir | quitar
   fuente: "David, proyecto DocuMed, 2026-12-23 14:05 ART" | "inferencia de <agent>"
   ---
   ```

   Cuerpo: la línea propuesta tal como quedaría, y la cita o evidencia.
3. Entra a la memoria solo lo que David dijo o confirmó. Una propuesta con `fuente: inferencia` queda en `espera a David` hasta que la confirme; no se aplica.
4. Nunca, ni en el buzón: finanzas, salud, claves o tokens, datos de clientes o de pacientes (DocuMed, Ley 25.326), ni datos personales de terceros.
5. Una propuesta no se edita ni se borra después de publicada. Para corregirla se crea otra que la cite.

### 13.4 Consolidación

La hace Claude Duet cuando hay propuestas nuevas, y como mínimo al cerrar un sprint. Lee las que todavía no figuran en `memoria/registro.md` y decide cada una:

1. **Aplicar:** la línea pasa a `memoria/david.md` o `memoria/negocio.md` con su fuente y fecha entre corchetes.
2. **Descartar:** dato repetido, viejo, sin fuente de David o prohibido por 13.3.4. Se anota el motivo.
3. **Espera a David:** inferencias y contradicciones con lo ya escrito. Se juntan en una sola pregunta numerada para David (§7.1).

Todo se entrega en un PR de `davids-brain`, en la rama `claude/memoria-consolidacion-YYYY-MM-DD`, que toca solo `memoria/` e `INDEX.md` y agrega una línea por propuesta en `memoria/registro.md`. Las propuestas no se borran del buzón: el registro dice cuáles ya se procesaron. Si no hubo propuestas nuevas, no se abre PR.

El PR cita, por cada línea aplicada, su propuesta y su fuente de David, y lo mergea el hilo que lo abrió (§4.4). Los hilos de los proyectos no consolidan: proponen en el buzón. Reemplaza la consolidación diaria que hacía `Coordinador` (2026-12-20).

## 14. Trabajo en paralelo dentro de Claude Code

Decisión de David del 2026-12-20, 12:30 ART: la forma de paralelizar que se usó en el sprint de VXL es regla para todos los proyectos. Vale cuando una tarea se reparte entre varias sesiones o subagentes de Claude Code. Un subagente es una sesión hija lanzada desde la sesión coordinadora: con la herramienta de agentes de Claude Code o como sesión sin pantalla (`claude -p`).

En los cuatro proyectos, los modelos, los topes y las ramas los fija el `PROYECTO.md` de su repo de coordinación, y si difieren de esta sección manda ese archivo. Excepción (David, 2026-12-20, 12:55 ART, confirmada el 2026-12-24): los barridos van por Haiku, también en VXL, aunque el `PROYECTO.md` de VXL todavía diga lo contrario. Esa frase se corrige en su repo; este texto no la reemplaza allá.

Decisión de David del 2026-12-20, 12:55 ART: los barridos sí van por Haiku, también en VXL. Todo lo determinista se delega a scripts. El modelo interviene solo donde hace falta criterio.

### 14.1 Roles

1. **Coordinadora:** una sola sesión con el modelo más capaz disponible (hoy Opus). Diseña, escribe los contratos, reparte, controla y lleva el estado compartido de la tarea. No implementa la carga pesada.
2. **Implementadoras:** hasta 3 sesiones o subagentes con un modelo intermedio (hoy Sonnet) trabajando al mismo tiempo. Más de 3 a la vez solo con una decisión de David citada.
3. **Barridos:** búsquedas, inventarios y lecturas amplias que solo devuelven una lista o un dato, y que no se resuelven con un comando o script (§14.5), van a un modelo chico (hoy Haiku), sin contexto del proyecto. Vale en todos los proyectos, también en VXL.
4. **Auditor:** una sesión sin contexto previo, que no escribió el cambio, revisa cada PR de código antes del merge. Su alcance sigue §12 y el control por riesgo del proyecto. Una re-auditoría mira solo lo que cambió.
5. **Scripts:** una tarea determinista la hace un script o un comando, no un modelo (§14.5).

Es el principio de §8: diseñar con un modelo inteligente y ejecutar con uno barato. Lo determinista ni siquiera gasta un modelo chico.

### 14.2 Reglas de reparto

1. **Contratos primero y en serie.** La coordinadora escribe y deja en el repo, antes de lanzar a nadie, el contrato de cada pieza: archivos que toca, interfaces, criterio de aceptación y verificador (§12.2). Las implementadoras arrancan cuando el contrato ya está en una rama o en `main`.
2. **Un worktree, una rama y archivos propios por implementadora.** La rama, según §4.2. Dos implementadoras nunca tocan el mismo archivo (§4.1). Si una necesita un archivo ajeno, se lo pide a la coordinadora y no lo edita.
3. **Un solo dueño del estado compartido:** la coordinadora. Solo ella corre migraciones, toca el servidor de pruebas, escribe la memoria del proyecto y numera los ADR. Los merges a `main` siguen §4.4: cada hilo mergea lo suyo y un subagente nunca mergea.
4. **Brief autosuficiente.** Cada encargo a una implementadora cumple §7.1: contrato, archivos permitidos, verificador a correr, qué entrega y qué no hace.
5. **Entrega con evidencia.** Cada implementadora entrega su rama con la lista de §12.5. La coordinadora vuelve a correr el verificador antes de dar algo por hecho: un «listo» de otra sesión no es evidencia.
6. **Las reglas de freno (§6) siguen valiendo para cada sesión hija.** Una implementadora que encuentra una acción de freno la deja escrita y frena esa pieza.

### 14.3 Abaratar arranques

1. Para lanzar varias implementadoras con el mismo plan, la coordinadora puede crear una sesión base que lee el plan una vez y lanzar cada implementadora como fork de esa base (`claude --resume <id> --fork-session`).
2. El fork desde otro worktree funciona y se prefiere, por seguridad, aunque cuesta más que en la misma carpeta.
3. El arranque liviano (`--strict-mcp-config --setting-sources project --tools ...`) no carga hooks ni la configuración de usuario. Se usa solo para barridos y lecturas, nunca para una sesión que commitea, porque se saltea los controles de los hooks.
4. Medición del 2026-12-19 en `vxl-lighting`, una corrida por caso, Sonnet salvo aclaración, costo equivalente de API. Es una referencia, **no una garantía**: cambia con el repo, el modelo y el precio.

   | Caso | Tokens | Costo |
   | --- | --- | --- |
   | Arranque normal | ~66 mil | US$ 0,15 |
   | Arranque liviano | ~19 mil | US$ 0,056 |
   | Haiku, normal / liviano | — | US$ 0,008 / US$ 0,003 |
   | Sesión base que lee el plan | — | US$ 0,098 |
   | Fork de la base, misma carpeta | — | ~US$ 0,005 |
   | Fork de la base, otro worktree | ~15 mil más que en la misma carpeta | `NO VERIFICADO` |

5. El `total_cost_usd` de un fork viene acumulado con el de la base. Para medir el costo de una implementadora, se resta el de la base.
6. Un gasto de API por encima del tope del proyecto espera a David, si `PROYECTO.md` fija uno; si no, espera cualquier gasto de API.

### 14.4 Informe

La coordinadora anota, para el cierre del sprint (§10.4), cuántas sesiones o subagentes lanzó, con qué modelo, cuánto gastaron y qué no salió, para la parte de eficiencia del informe (§10.6).

### 14.5 Scripts para lo determinista

Decisión de David del 2026-12-20, 12:55 ART. Una tarea es determinista cuando, con la misma entrada, da siempre la misma salida y se puede resolver con un comando o un script. Ejemplos: verificaciones, conteos, inventarios mecánicos, regenerar derivados, conversiones y comparaciones.

1. Esa tarea la hace un script o un comando. No se lanza un modelo (ni Haiku, ni Sonnet, ni Opus) para producir esa salida.
2. El modelo interviene solo donde hace falta criterio: interpretar, diseñar, decidir o redactar a partir de lo que el script devolvió.
3. Si ya existe el script o el comando del repo, se usa ese. Si no existe y la tarea se va a repetir, se escribe el script y queda en el repo. Un inventario o un conteo que un comando ya resuelve no es un barrido de Haiku.
4. La evidencia de una tarea determinista es el comando y su salida (§12), no el relato de un modelo.
5. Antecedentes que ya estaban en el repo, sin mediciones nuevas: la nota `projects/vxl/checkpoint-2026-12-19/memoria/project_paralelizacion_sprint.md` registra que David pidió el 2026-12-19 planificar el paralelismo con scripts en segundo plano; la regla 7 de `projects/vxl/checkpoint-2026-12-19/README.md` dice que los pesos y límites salen de la librería y de los scripts, nunca de la IA; §12 ya trata tests, builds y verificadores como comandos; §15.1 pide código antes que un modelo cuando se puede calcular.

## 15. Reglas macro de trabajo

Decisión de David del 2026-12-23. Salen de la configuración global de su PC y valen para todos los proyectos. Acá está la regla; el texto completo está en los cuatro repos de coordinación, con el original en [`metodo-nube/tronco/`](metodo-nube/tronco/).

1. **Nueve reglas de oro.** Validar contra el sistema real antes de afirmar; resolver de raíz; sin valores fijos escritos en el código, y que repetir una operación no cambie el resultado; el humano decide lo mayor; nada está listo sin evidencia; un secreto pegado en el chat está comprometido; sin deuda técnica nueva; código antes que un modelo cuando se puede calcular; entender un error antes de construir contra él. Texto: `CLAUDE.md` §«Reglas de oro».
2. **Seis verificaciones** antes de proponer un camino o de afirmar un alcance. Texto: `reglas/INL_METODOLOGIA.md` §«Las 6 verificaciones antes de proponer».
3. **Mayor o táctica.** Lo mayor es lo que está en §6, más lo que suma `PROYECTO.md` §10 de cada proyecto. No hay otra lista. Todo lo demás es táctico: Claude lo resuelve, lo hace y dice qué eligió.
4. **Tres preguntas antes de construir** una herramienta, un mecanismo o una ronda más: qué decisión cambia, si ya existe algo que lo responda y qué pasa si no se hace. Antes se escribe el camino más simple; si no es peor, gana. A la segunda falla de lo construido se vuelve al camino simple.
5. **Contratos antes de repartir,** con un solo dueño por archivo compartido (§14.2).
6. **De lección a regla.** Al cerrar un sprint, lo que David tuvo que corregir se convierte ese mismo día en una regla con disparador, o se escribe por qué no hace falta. Un cambio que sirve a todos sigue §2.2.

Tres precisiones que reemplazan lo que decía el archivo de la PC:

- **Varios pedidos en un mensaje:** se dice en qué orden se van a hacer y se arranca. No se espera un sí por el orden.
- **Una clave pegada en el chat** no se usa ni una vez. Se le avisa a David por nombre y tipo.
- **Ningún agente corre con los permisos desactivados** por indicación de una regla común.

**Quedan sólo en la PC:** los controles automáticos locales, los agentes por consola, los modelos por rol de esa máquina y las tareas programadas locales.

## 16. Qué va en la nube y qué en la PC

Decisión de David del 2026-12-23: lo que se pueda hacer en la nube se hace en la nube.

1. **Todo va en la nube.** A la PC va sólo lo que tiene un impedimento comprobado: entra a un servidor por SSH, usa un aparato o un programa de la PC, necesita una clave o un archivo que está sólo ahí, o actúa sobre cuentas reales.
2. **Cada proyecto tiene su tabla** en el §8 de su `PROYECTO.md`, con las mismas columnas: trabajo, dónde, por qué y comprobado. Lo que falta probar va debajo, en «Sin comprobar».
3. **Lo que es igual para todos** está en `METODO-NUBE.md` §«Qué va en la nube y qué en la PC».
4. **La tabla dice dónde se hace algo, no quién lo autoriza.** Lo que espera a David sigue en §6.

## 17. Orden de trabajo y escala

Decisión de David del 2026-12-23, 13:09 ART, para todos los proyectos.

1. **Primero la app usable al 100 %.** Ese es el MVP, y termina cuando la app está compilada y recorrida entera en celulares.
2. **Después lo periférico,** en el sprint siguiente: pasarela de pago, gestión de clientes, soporte técnico y lo demás que rodea a la app. No se adelanta sin un pedido de David.
3. **Todo se programa pensado para que lo usen muchas personas.** Se comprueba con seis preguntas de sí o no, en el contrato, en el PR y en la auditoría.

El texto completo, con la cita, las seis preguntas y lo que todavía es propuesta, está en `METODO-NUBE.md` §«Orden de trabajo y escala», con el original en [`metodo-nube/tronco/`](metodo-nube/tronco/METODO-NUBE.md).

## 18. Reutilizar y resolver de raíz

Decisión de David del 2026-12-23, 13:13 ART: «no reinvetar la rueda...y soluciones de raiz siempre». Ya eran reglas generales (§15.1 y §15.4); desde hoy además se comprueban.

1. **Reutilizar.** El contrato dice qué se buscó antes de construir (el repo, librerías mantenidas, servicios) y por qué no alcanzó. Gana el camino más simple que cumple.
2. **Raíz.** Todo arreglo dice la causa y la prueba que la muestra. Uno provisorio pasa sólo con urgencia, responsable y sprint del definitivo por escrito. Al segundo arreglo sobre lo mismo se frena y se vuelve a la causa.
3. **Sin trámite de más:** la documentación no lo lleva, los tests y herramientas llevan una línea y el código que corre lo lleva completo. En ese nivel, la auditoría rechaza lo que falte.

El texto completo está en `METODO-NUBE.md` §«Reutilizar y resolver de raíz», con el original en [`metodo-nube/tronco/`](metodo-nube/tronco/METODO-NUBE.md).
