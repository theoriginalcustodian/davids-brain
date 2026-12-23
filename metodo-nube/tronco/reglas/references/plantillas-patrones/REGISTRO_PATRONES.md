# Registro de patrones ejecutables

Patrones que nacieron de intervenciones del operador y que el sistema tiene que ejecutar solo. Cada ficha sigue `ficha-patron.md` y se valida con:

```
python -I -X utf8 ~/.claude/scripts/validar_plantilla.py ~/.claude/references/plantillas-patrones/REGISTRO_PATRONES.md
```

Método: `~/.claude/INL_METODOLOGIA.md`, «De intervención a patrón ejecutable». Alta de un patrón nuevo: skill `/leccion-a-regla`. Un patrón que no se dispara en dos sprints seguidos se revisa y, si no sirve, pasa a «retirado».

**Medida general del registro:** cuántas veces por sprint el operador tuvo que hacer la pregunta que achica el problema. Tiene que bajar.

Primera carga: 2026-12-05. Las pruebas contra el caso raíz se corrieron ese día; los patrones nuevos quedan «en prueba» hasta que se disparen en un sprint real.

## P-01 · Achicar el error antes de informarlo

<!-- plantilla: ficha-patron -->
- **Patrón:** achicar el error antes de informarlo.
- **Caso raíz:** 2026-12-05. Una medición dio 9 errores sobre 608 y el agente informó uno como el más peligroso sólo por su categoría. El operador preguntó por el mecanismo y resultó que no cambiaba el sentido.
- **Disparador:** un informe trae un conteo o una etiqueta de errores («N errores de tipo X») y lo presenta como riesgo o propone un mecanismo.
- **Producto obligatorio:** un bloque `informe-error` por clase de error, dentro del mismo informe.
- **Nivel de exigencia:** 3. `validar_plantilla.py --exigir-si-conteo informe-error <informe>`; quien recibe el informe lo corre antes de leerlo y lo devuelve si sale rechazado.
- **Prueba contra el caso raíz:** corrido sobre el informe original del caso: «RECHAZADO · trae un conteo («9 errores») y no trae un bloque informe-error», salida 1. Lo habría devuelto antes de llegar al operador.
- **Medición:** informes rechazados por el validador; errores informados como riesgo que después resultaron inocuos.
- **Estado:** en prueba desde el 2026-12-05 (la técnica es la regla de oro 9 del `CLAUDE.md` global).
<!-- fin plantilla -->

## P-02 · Tres preguntas antes de construir

<!-- plantilla: ficha-patron -->
- **Patrón:** tres preguntas antes de construir un instrumento, un mecanismo o una ronda más.
- **Caso raíz:** 2026-12-05. Un instrumento de medición llevaba cinco rondas de arreglos y medía algo que el operador no pedía; se archivó entero cuando el operador repasó el sistema completo. También: el operador rechazó un mecanismo por atacar una fracción chica del problema.
- **Disparador:** alguien propone construir un instrumento o un mecanismo, o abrir otra ronda sobre algo que ya tuvo rondas.
- **Producto obligatorio:** una ficha `propuesta-instrumento` completa. Con «Decisión que cambia» en «ninguna», no se construye. **Desde el 2026-12-07 la ficha exige además el «Camino simple» (cómo se haría sin construir nada, y en cuántas horas) y «Por qué no alcanza»: si el camino simple no es peor y no compromete el resultado, gana.**
- **Nivel de exigencia:** 3. Quien aprueba corre `validar_plantilla.py --exigir propuesta-instrumento <propuesta>` y no da el visto bueno sin la ficha válida.
- **Prueba contra el caso raíz:** llenada a mano para el instrumento archivado: «Decisión que cambia» queda en ninguna, porque el criterio del operador ya aceptaba errores de transcripción con revisión humana; «Rondas previas» da cinco. La ficha lo habría frenado en la primera ronda.
- **Medición:** propuestas frenadas por la ficha; instrumentos construidos que después se archivaron sin uso.
- **Estado:** en prueba desde el 2026-12-05. **Ampliado el 2026-12-07** (caso: cuatro rondas sobre un generador de examen, ≈2 h y ≈USD 2, para algo que se resolvió redactando los textos en 20 minutos; la ficha de la tercera ronda se llenó y se aprobó sin que el camino simple apareciera. Prueba: esa ficha, validada con la plantilla nueva, sale RECHAZADA por falta del campo).
<!-- fin plantilla -->

## P-03 · El sistema entero antes que la pieza

<!-- plantilla: ficha-patron -->
- **Patrón:** mirar el sistema entero antes que la pieza.
- **Caso raíz:** 2026-12-05. El operador repasó el recorrido completo de un dato y notó que el plan ignoraba una revisión humana que ya existía antes del punto que se estaba blindando.
- **Disparador:** apertura de un sprint, de un tramo o de un diseño que agrega un control.
- **Producto obligatorio:** el campo «Etapa y control existente» de `propuesta-instrumento`, y en la apertura de un sprint un mapa del recorrido en una página con los controles que ya existen en cada etapa.
- **Nivel de exigencia:** 3, por el mismo validador de P-02 (el campo es obligatorio en la ficha).
- **Prueba contra el caso raíz:** el campo obliga a nombrar la revisión humana anterior; al escribirla queda a la vista que el instrumento medía lo que esa revisión ya controla.
- **Medición:** controles propuestos que duplicaban uno existente.
- **Estado:** en prueba desde el 2026-12-05.
<!-- fin plantilla -->

## P-04 · Criterio del operador con su consecuencia

<!-- plantilla: ficha-patron -->
- **Patrón:** registrar cada criterio del operador con el trabajo que vuelve innecesario.
- **Caso raíz:** 2026-12-04. El operador fijó un criterio que volvía innecesario un frente entero; el agente lo guardó en memoria y siguió alimentando ese frente un día más, con un análisis caro incluido.
- **Disparador:** el operador fija un criterio, una tolerancia, una equivalencia de dominio o un «esto no se hace».
- **Producto obligatorio:** una ficha `criterio-operador` el mismo día, en el archivo de criterios del proyecto.
- **Nivel de exigencia:** 3. `validar_plantilla.py <archivo de criterios>`; el campo «Trabajo que vuelve innecesario» no admite quedar vacío.
- **Prueba contra el caso raíz:** llenada para el criterio del 12-04: el campo obliga a revisar la cola y nombrar el instrumento en curso. Escrito ese día, el frente se habría frenado un día antes.
- **Medición:** días entre un criterio del operador y el freno del trabajo que volvía innecesario.
- **Estado:** en prueba desde el 2026-12-05.
<!-- fin plantilla -->

## P-05 · Jurisprudencia de dominio

<!-- plantilla: ficha-patron -->
- **Patrón:** archivo de fallos de dominio del operador, que se consulta antes de clasificar.
- **Caso raíz:** 2026-12-05. El operador explicó que dos formas de una frase significan lo mismo en el uso real del dominio; el agente las contaba como error grave. Ese conocimiento no está en el código ni en los datos.
- **Disparador:** se va a clasificar un error como grave, o a decidir si dos formas son equivalentes, en un dominio donde el agente no es experto.
- **Producto obligatorio:** consultar el archivo de criterios del proyecto; si el caso no está, preguntar una vez y registrar la respuesta como ficha `criterio-operador`.
- **Nivel de exigencia:** 2 para la consulta; 3 para el registro (mismo validador de P-04). Donde el fallo es una equivalencia, se lleva a una tabla que usan los instrumentos de medición.
- **Prueba contra el caso raíz:** con la equivalencia registrada, el conteo de errores reales baja de 9 a 8 sin intervención del operador en la próxima medición.
- **Medición:** preguntas de dominio repetidas al operador (tiene que ser cero: cada una se pregunta una sola vez).
- **Estado:** en prueba desde el 2026-12-05.
<!-- fin plantilla -->

## P-06 · Tolerancia medible

<!-- plantilla: ficha-patron -->
- **Patrón:** criterio de cierre con número, condición y tamaño de muestra.
- **Caso raíz:** 2026-12-05. Un criterio «cero errores» no se podía cumplir ni comprobar; el operador lo cambió por una meta con margen («apuntar a 0,5 % para lograr al menos 1 % en el peor de los casos»).
- **Disparador:** se escribe o se revisa un criterio de cierre.
- **Producto obligatorio:** una ficha `criterio-cierre`. El tamaño de muestra se calcula, no se estima.
- **Nivel de exigencia:** 3, con `validar_plantilla.py --exigir criterio-cierre <documento del criterio>`.
- **Prueba contra el caso raíz:** llenada para la meta nueva: el campo «Tamaño de muestra» mostró que el banco existente no alcanzaba para afirmar el número y había que ampliarlo. Con el criterio viejo ese hueco no se veía.
- **Medición:** criterios de cierre sin número o sin tamaño de muestra.
- **Estado:** en prueba desde el 2026-12-05.
<!-- fin plantilla -->

## P-07 · Reutilizar antes de construir

<!-- plantilla: ficha-patron -->
- **Patrón:** inventario de lo existente antes de diseñar.
- **Caso raíz:** 2026-12-05. El operador pidió usar para una fuente nueva lo que ya funcionaba en otra; al revisar, el núcleo ya era común.
- **Disparador:** se propone construir algo.
- **Producto obligatorio:** el campo «Qué existe ya» de `propuesta-instrumento`, con ruta y línea o la búsqueda que demuestra que no existe.
- **Nivel de exigencia:** 3, por el validador de P-02. Como regla de texto existía desde antes (reglas de oro 2 y canon del proyecto).
- **Prueba contra el caso raíz:** el campo obliga a listar los módulos compartidos; con la lista hecha, la propuesta de rediseñar no se sostiene.
- **Medición:** componentes construidos que duplicaban uno existente.
- **Estado:** existente desde antes como regla; en prueba como campo validado desde el 2026-12-05.
<!-- fin plantilla -->

## P-08 · De lección a regla

<!-- plantilla: ficha-patron -->
- **Patrón:** al cierre de jornada, cada intervención del operador que cambió el rumbo se convierte en candidato a patrón.
- **Caso raíz:** 2026-12-05. El operador pidió convertir un análisis suyo en técnica general y pasarla al archivo global en el momento.
- **Disparador:** cierre de jornada o de sprint, o el operador corrige el rumbo.
- **Producto obligatorio:** lista de intervenciones que cambiaron el rumbo y, por cada una, una ficha `ficha-patron` o la razón por la que no hace falta.
- **Nivel de exigencia:** 2 hoy (skill `/leccion-a-regla` con plantilla validada). Subir a 3 si se saltea.
- **Prueba contra el caso raíz:** este registro es la primera corrida: doce fichas salidas de las intervenciones de un día, todas validadas.
- **Medición:** intervenciones del operador por sprint que cambiaron el rumbo; cuántas se repiten.
- **Estado:** en prueba desde el 2026-12-05.
<!-- fin plantilla -->

## P-09 · Decisión que no llega a ejecutarse

<!-- plantilla: ficha-patron -->
- **Patrón:** toda decisión que implica código nace con su issue, y los documentos de decisión se barren buscando lo diferido.
- **Caso raíz:** 2026-12-05. Una decisión de un ADR de julio («va en su propio PR») nunca se cableó; apareció por una pregunta casual del operador y explicaba más de la mitad de los errores medidos.
- **Disparador:** se acepta un ADR o un plan; apertura de un sprint.
- **Producto obligatorio:** un issue por decisión que implique código, el mismo día; al abrir un sprint, la tabla de `barrido_decisiones_sin_ejecutar.py` contrastada contra el código. En el ADR, dos estados separados: aceptado, e implementado con evidencia.
- **Nivel de exigencia:** 3. `barrido_decisiones_sin_ejecutar.py <carpeta de ADRs> --filtro ADR-`; las frases viven en `frases_diferimiento.txt`.
- **Prueba contra el caso raíz:** corrido sobre los ADR del proyecto: 38 candidatos en 18 archivos, y entre ellos la línea exacta del caso raíz («en su propio PR»). La habría listado el primer día.
- **Medición:** decisiones diferidas sin issue; meses entre la decisión y su ejecución.
- **Estado:** en prueba desde el 2026-12-05.
<!-- fin plantilla -->

## P-10 · Segunda traba sobre el mismo objetivo

<!-- plantilla: ficha-patron -->
- **Patrón:** las trabas se cuentan por objetivo, no por instrumento.
- **Caso raíz:** 2026-12-05. Cinco rondas de arreglo sobre instrumentos distintos que servían al mismo objetivo no dispararon la regla de parada, porque se contaban por instrumento.
- **Disparador:** se registra una traba cuyo objetivo ya tiene otra traba en el mismo sprint.
- **Producto obligatorio:** parada, y una ficha `informe-error` sobre el objetivo antes de otra ronda; la tabla de trabas lleva una columna «objetivo». **Desde el 2026-12-07, si lo que falló es algo construido (instrumento, generador, mecanismo), a la segunda falla se toma el camino simple que declaró su ficha `propuesta-instrumento`, sin tercera ronda ni card: la salida quedó decidida antes de construir.**
- **Nivel de exigencia:** 2 hoy (columna obligatoria en la tabla de trabas y regla en la adenda de proceso). Subir a 3 con un conteo por script si se saltea.
- **Prueba contra el caso raíz:** reagrupadas por objetivo, las trabas del caso dan tres sobre el mismo; la parada habría saltado en la segunda.
- **Medición:** objetivos con dos o más trabas en un sprint.
- **Estado:** en prueba desde el 2026-12-05 (extiende la regla «cuatro arreglos fallidos = problema de arquitectura»).
<!-- fin plantilla -->

## P-11 · Afirmación comercial con evidencia

<!-- plantilla: ficha-patron -->
- **Patrón:** toda afirmación hacia afuera lleva su estado y su fuente, igual que una técnica.
- **Caso raíz:** 2026-12-05. Afirmaciones como «nadie tiene esto» y un supuesto de ahorro de tiempo se sostenían sin relevamiento; al buscar los estudios, el ahorro medido resultó bastante menor.
- **Disparador:** se escribe un documento para un tercero (cliente, inversor, público) o se fija un precio.
- **Producto obligatorio:** una tabla de afirmaciones del proyecto, con estado (medida, verificada en el código, documentada sin re-verificar, supuesto, sin verificar), fuente y qué falta.
- **Nivel de exigencia:** 2 hoy (la tabla es condición de cierre del documento). Subir a 3 si aparece una afirmación sin fila.
- **Prueba contra el caso raíz:** cargada la tabla del proyecto, las dos afirmaciones del caso quedan a la vista como «sin verificar» y «supuesto».
- **Medición:** afirmaciones sin verificar que llegan a un documento externo (tiene que ser cero).
- **Estado:** en prueba desde el 2026-12-05.
<!-- fin plantilla -->

## P-12 · Cuidar el contexto como recurso

<!-- plantilla: ficha-patron -->
- **Patrón:** checkpoint de todas las sesiones antes de una parada, y escasez como disparador de ejecución.
- **Caso raíz:** 2026-12-04. Con la cuota al 84 %, el operador ordenó parar con un checkpoint general de las cuatro sesiones; la retomada no perdió contexto. Ampliación 2026-12-06: al ordenar el operador «detengamos», el agente ofreció dos veces cortar sin esperar las suites y no dio una recomendación con el costo de cada opción.
- **Disparador:** cuota, crédito o contexto por encima de un umbral; pausa ordenada; el operador ordena parar («detengamos», «pausemos», «pará») con trabajo en vuelo.
- **Producto obligatorio:** un checkpoint por sesión y uno general, con el orden de retomada. Si la parada deja opciones (cortar ya, esperar a que termine una corrida), cada opción va con su costo en minutos, calculado desde un tiempo medido ese día, y con una recomendada primero.
- **Nivel de exigencia:** 2. Skill `/checkpoint` y la regla de escasez de `AGENT_OPS.md`. No se agrega nada nuevo.
- **Prueba contra el caso raíz:** es el caso: el checkpoint general se usó para retomar al día siguiente sin rehacer la conversación.
- **Medición:** retomadas que tuvieron que reconstruir contexto a mano.
- **Estado:** existente desde antes; el costo por opción, en prueba desde el 2026-12-07 (nivel 2: campo de la card de parada).
<!-- fin plantilla -->

## P-13 · El veredicto es el mensaje, no el archivo

<!-- plantilla: ficha-patron -->
- **Patrón:** un veredicto de otra sesión vale por su mensaje con el hash del informe, no por el archivo en el espacio compartido.
- **Caso raíz:** 2026-12-06. Con sesiones paralelas, el informe de auditoría en el espacio compartido ya decía «APROBAR» con la suite sin completar, y se mergeó sobre ese borrador.
- **Disparador:** un merge o un cierre que depende del veredicto de otra sesión.
- **Producto obligatorio:** el mensaje del auditor con el veredicto, el sha completo del head, el sha256 del informe y el árbol probado. El informe se compara por hash y no puede traer marcadores sin completar.
- **Nivel de exigencia:** 3. El verificador de PR del proyecto de referencia rechaza el informe si el sha256 declarado falta o no coincide, o si quedan marcadores sin completar.
- **Prueba contra el caso raíz:** el test del verificador reproduce el informe borrador del caso: «no firme aunque coincida el hash» da False. La suite completa del verificador corrió el 2026-12-07: «OK: todas pasan». Sin hash declarado, el informe es «no firme» por construcción.
- **Medición:** merges sobre informes no firmes (tiene que ser cero); rechazos del gate.
- **Estado:** activo desde el 2026-12-06 en el proyecto de referencia; en prueba como patrón general.
<!-- fin plantilla -->

## P-14 · Custodia comprobada por patrón, no por declaración

<!-- plantilla: ficha-patron -->
- **Patrón:** que un archivo «no trae» material custodiado se comprueba con un escaneo por clases, no con lo que declara su autor.
- **Caso raíz:** 2026-12-06. Un reporte publicado en el espacio compartido declaraba no traer textos del banco custodiado, y traía pares e identificadores. Al día siguiente el custodio lo escaneó por clases, movió el original a la carpeta privada y dejó una versión publicable.
- **Disparador:** se publica en un espacio compartido un archivo derivado de material custodiado, o un archivo declara «sin X».
- **Producto obligatorio:** la salida del escaneo por patrón de cada clase custodiada sobre el archivo, con el conteo por clase, corrida por el custodio antes de publicar.
- **Nivel de exigencia:** 2 hoy (paso obligatorio del custodio). Subir a 3 con un script de clases si se repite.
- **Prueba contra el caso raíz:** el escaneo del 2026-12-07 dio coincidencias en el original y 0 en las cuatro clases en la versión publicable. Lo declaró el custodio; el original está en una ruta privada que el coordinador no abre.
- **Medición:** archivos publicados con material custodiado (tiene que ser cero).
- **Estado:** en prueba desde el 2026-12-07.
<!-- fin plantilla -->

## P-15 · Estimador local con cota alta y re-anclaje

<!-- plantilla: ficha-patron -->
- **Patrón:** un estimador local que decide una parada usa la cota alta, no la estimación central, y pide una lectura oficial nueva cuando se aleja del ancla.
- **Caso raíz:** 2026-12-06. El estimador local de la cuota marcaba 79,5 %, con el ancla de 11 h antes; el panel real marcaba 89 % y la parada la tuvo que disparar el operador. Lo consumido desde el ancla fue el doble de lo estimado.
- **Disparador:** un estimador que decide una parada (cuota, crédito, disco) acumula más de N puntos estimados desde su última lectura oficial.
- **Producto obligatorio:** la parada se calcula con la cota alta (ancla + factor medido × lo estimado desde el ancla). La salida trae `re_anclar` cuando lo estimado desde el ancla pasa el umbral; con esa marca se pide una lectura oficial nueva y se recalcula el factor.
- **Nivel de exigencia:** 3 para la parada: el estimador devuelve rc 3 por la cota alta y el vigía termina y avisa. 2 para el re-anclaje: el campo `re_anclar` se lee en cada recordatorio.
- **Prueba contra el caso raíz:** sobre el registro del 2026-12-06, la cota alta (factor 2) habría disparado la parada a las 12:09; el panel marcó 89 % a las 12:44. El aviso de re-anclaje (5 puntos) habría salido a las 09:57. Corrido el 2026-12-07 con el ancla vieja, como control positivo: cota alta 96,5 %, `re_anclar` verdadero.
- **Medición:** diferencia entre la estimación y cada lectura oficial; el factor se recalcula con cada ancla nueva.
- **Estado:** en prueba desde el 2026-12-07.
<!-- fin plantilla -->

## P-16 · Encargo semi resuelto a un modelo de menor capacidad

<!-- plantilla: ficha-patron -->
- **Patrón:** a un modelo de menor capacidad se le encarga implementar un diseño ya resuelto, no diseñar.
- **Caso raíz:** 2026-12-07. Al pasar dos sesiones de construcción a un modelo de menor capacidad, el operador ordenó darles las tareas semi resueltas, porque ese modelo se equivoca más al decidir el diseño o al encontrar solo el punto de intervención.
- **Disparador:** se encarga una construcción a una sesión o a un subagente cuyo modelo no es el de mayor capacidad del equipo. El id del modelo está en el registro de sesiones o en el parámetro del lanzamiento.
- **Producto obligatorio:** un bloque `encargo-construccion` dentro del encargo. **Desde el 2026-12-22 (orden del operador), además:** una `tarea-mecanica` por cada tarea que se delega en Haiku y un `despacho` para la auditoría, todos escritos en planificación antes de abrir los hilos.
- **Nivel de exigencia:** 3. `validar_plantilla.py --exigir encargo-construccion <encargo>`; quien encarga lo corre antes de mandar el encargo.
- **Prueba contra el caso raíz:** es preventivo, porque no hubo una falla previa. El 2026-12-07 el validador rechazó un encargo escrito sin los campos (salida 1) y aceptó el mismo encargo con el bloque completo (salida 0).
- **Medición:** rondas de auditoría rechazadas en encargos a modelos de menor capacidad.
- **Estado:** en prueba desde el 2026-12-07.
<!-- fin plantilla -->

## P-17 · Causa en una lista incompleta: se completa la clase entera, no el caso

<!-- plantilla: ficha-patron -->
- **Patrón:** cuando un error nace de una lista (léxico, expresión regular, conjunto de valores admitidos), la intervención completa de una vez la clase que esa lista representa, tomada de una fuente externa (gramática, norma, catálogo), y no agrega la forma del caso visto. Las listas hermanas con la misma causa se revisan en la misma pasada. Lo que no se puede listar y lo excluido por ambiguo se declara con su motivo; los falsos positivos se miden antes de mergear.
- **Caso raíz:** 2026-12-07. Un verificador perdía en silencio las condiciones de un dato porque su lista de operadores condicionales tenía dos formas y no reconocía otras dos que aparecieron en un ensayo. La propuesta fue agregar esas dos palabras; el operador preguntó si los errores caían en un grupo macro y después señaló que la clase gramatical es chica y finita: «no tiene sentido trabajar de a 1 a la vez si ya sabemos la causa raíz». Antes ya se habían agregado formas de a una a otras listas del mismo archivo.
- **Disparador:** una ficha `informe-error` cuyo «Origen» apunta a una lista. Lo detecta el campo obligatorio «Clase de la causa».
- **Producto obligatorio:** el campo «Clase de la causa» de `informe-error` (clase, tamaño completo, formas que faltan, fuente) y una intervención que completa la clase.
- **Nivel de exigencia:** 3. `validar_plantilla.py --exigir informe-error` rechaza la ficha sin el campo.
- **Prueba contra el caso raíz:** la ficha del ensayo del 2026-12-07, validada con la plantilla nueva, sale RECHAZADA por falta de «Clase de la causa»; su «Intervención mínima (a)» proponía las dos palabras del caso.
- **Medición:** cuántas veces por sprint se agrega una forma suelta a una lista ya tocada.
- **Estado:** en prueba desde el 2026-12-07.
<!-- fin plantilla -->

## P-18 · Control proporcional al riesgo del cambio

<!-- plantilla: ficha-patron -->
- **Patrón:** el control de un cambio se elige por lo que puede romper, no por costumbre. El nivel (0 documentación o sólo comentarios · 1 tests y herramientas · 2 código que corre) lo calcula un script a partir de los archivos tocados, y cada nivel tiene su control y su suite admitida. Todo encargo nace con presupuesto de tiempo, lista cerrada de qué comprobar y qué queda fuera; una re-auditoría mira sólo el delta desde el sha ya auditado. Es el contrapeso de las reglas de «verificar siempre»: hace visible el costo del exceso igual que ya es visible el del error.
- **Caso raíz:** 2026-12-08. Siete PRs que sólo cambiaban comentarios pasaron por el protocolo de merge de código de producción, y un PR de documentación con un test llevó más de cuatro horas de tres sesiones: la segunda vuelta de auditoría volvió a pedir la suite completa y los puntos ya aprobados. El operador preguntó por qué se re-auditaba todo en vez de comprobar sólo lo corregido, y pidió el mecanismo de raíz en lugar de una regla más de «no hagas».
- **Disparador:** se envía un encargo a otra sesión o a un subagente (construir, auditar o re-auditar). El encargo es un archivo o un mensaje: se valida antes de enviarlo.
- **Producto obligatorio:** un bloque `despacho` dentro del encargo, con el nivel que imprime `nivel_riesgo.py`, y al cierre, el tiempo gastado contra el presupuesto.
- **Nivel de exigencia:** 3. `validar_despacho.py <encargo> --repo <repo>` rechaza el encargo sin el bloque, el nivel declarado que no coincide con el del diff, la suite que excede el nivel sin motivo escrito y el presupuesto sin tiempo. La tabla de niveles vive en `niveles_riesgo.json`; un proyecto pasa la suya con `--config`.
- **Prueba contra el caso raíz:** el 2026-12-10, sobre los 19 PRs reales del caso, el script dio nivel 0 a los siete de comentarios (árbol de sintaxis idéntico), nivel 1 al de documentación con un test y nivel 2 al que traía código de producción. El encargo real de la segunda vuelta, transcrito a la ficha, sale RECHAZADO («pide suite completa en un cambio de nivel 1»); con el nivel inflado a 2, RECHAZADO («el diff da nivel 1»); corregido, sale ok. 14 tests contra un repositorio git real en `scripts/tests/test_nivel_riesgo.py`.
- **Medición:** horas gastadas contra presupuesto por tarea, y cuántas veces por sprint el operador pregunta por qué algo tarda o se repite.
- **Estado:** en prueba desde el 2026-12-10. Límites: «sólo comentarios» se comprueba con analizador únicamente en Python; el tope de una vuelta de corrección depende de que el auditor respete el alcance; la línea en el `CLAUDE.md` global y el detalle en `INL_METODOLOGIA.md` §«Control proporcional al riesgo» existen desde el 2026-12-11 (orden del operador).
<!-- fin plantilla -->
