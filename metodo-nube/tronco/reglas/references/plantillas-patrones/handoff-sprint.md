# Plantilla: handoff de sprint

Cuándo: al terminar un sprint, al dejarlo en pausa o al pasarlo a otra sesión. Es la primera parte del archivo del sprint, `sprints/YYYY-MM-DD-<nombre>.md` de este repo, bajo el título `## Handoff: cómo se retoma`. Sirve para que cualquier agente siga el trabajo sin conocer el repo y sin preguntar.

- **Corto y exacto:** si algo ya está explicado en un archivo, se apunta a él (ruta desde la raíz de su repo, y sección o línea) y no se copia. Con esa ruta, quien lee tiene que saber qué va a encontrar.
- Los sha van completos y las horas con ART. Lo no comprobado dice `sin verificar`; lo que no va, `No aplica: <motivo>`.
- Las claves se citan sólo por su nombre. No entran datos de clientes, de pacientes ni de personas.
- Se copia el bloque de abajo **con sus dos marcas** (`<!-- … -->`): el validador lo busca por ellas. Adentro de un campo puede haber listas o tablas, sin renglones en blanco y sin empezar un ítem en negrita.

Se valida con `bash reglas/scripts/validar-contrato.sh handoff-sprint <archivo>`, y después se hace la prueba de lectura en frío (`METODO-NUBE.md` §«Cierre de sprint»).

<!-- plantilla: handoff-sprint -->
- **Estado:** cerrado, en pausa o abierto; la foto (fecha y hora ART) y una línea con lo que quedó. Si está en pausa, quién puede dar la orden de seguir.
- **Próximo paso exacto:** uno solo, listo para arrancar: qué se hace, en qué repo y rama, con qué contrato y con qué primer comando. El comando se frena si algo falla, y dice si ya se corrió.
- **Cómo se abre la sesión:** los repos que se suman, el rol, el modelo y si es nube o PC.
- **Qué leer, en orden:** hasta cinco archivos o issues, con la ruta y para qué sirve cada uno; primero el issue de retomada. De `METODO-NUBE.md`, sólo la sección de la tarea. Las reglas vivas de la memoria se escriben acá: no se manda a leerla entera.
- **Qué es y para qué:** el producto y el objetivo del sprint, en tres líneas, para quien no conoce el repo.
- **Terminado cuando:** la lista de condiciones que se comprueban con sí o no, marcadas las cumplidas y con su evidencia.
- **Código al momento de la foto:** el sha de `main` de cada repo; cada PR o rama abierta con su sha, su estado y lo que le falta; qué versión está instalada en cada entorno.
- **Plan hasta terminar:** todos los pasos que faltan, numerados, cada uno con rol, contrato o issue, de qué depende, nube o PC y cuándo se da por hecho.
- **Mapa de archivos:** cada tema del sprint con el archivo donde se toca o se entiende, y qué hay ahí.
- **Cómo se prueba:** los comandos copiables, o la sección que los tiene, y el último resultado: cuántas pasaron, fallaron y se saltearon, sobre qué sha.
- **Entorno y accesos:** servicios, variables y claves por nombre, dónde se cargan, y si están probados o faltan.
- **No tocar:** ramas, archivos y PR con dueño, sesiones que siguen corriendo y tareas que otro ya tomó.
- **Riesgos y bloqueos:** qué puede romperse, qué quedó sólo en una máquina y no está en GitHub, qué frena, quién lo destraba y cómo.
- **Decisiones tomadas:** las que no se vuelven a preguntar, con fecha y dónde quedaron escritas.
- **Decisiones que esperan a David:** cada una con sus opciones, la recomendada y qué frena mientras tanto.
<!-- fin plantilla -->
