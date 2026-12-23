# Método de trabajo en la nube: coordinación, hilos y sub-agentes

> **Versión del método: 2026-12-23.5.** Archivo del tronco común: es idéntico en los cuatro repos de coordinación
> (`copiloto-coordinacion`, `documed-ops`, `alquimistas-coordinacion`, `vxl-coordinacion`). **No se edita acá:** se cambia en
> `davids-brain/metodo-nube/tronco/` y se copia a los cuatro. Lo que cambia de un proyecto a otro está en
> [`PROYECTO.md`](PROYECTO.md), con las mismas secciones en todos.

**Este documento no abre ningún trabajo.** Qué sigue lo dicen el issue de retomada (`PROYECTO.md` §1) y David. Si
`PROYECTO.md` §2 o ese issue dicen EN PAUSA, no se abre ningún hilo ni se manda ningún contrato sin un «arrancá» claro de
David. Leer y contestar preguntas, sí.

## Dónde está cada cosa

| Archivo | Qué tiene | ¿Igual en los cuatro? |
|---|---|---|
| `METODO-NUBE.md` | Cómo se reparte, se contrata, se prueba, se mergea y se cierra | Sí |
| `BUZON.md` | Cómo se manda, se toma y se cierra un pedido; comandos que andan en la nube | Sí |
| `CLAUDE.md`, `reglas/`, `.claude/` | Reglas generales, plantillas de contrato, validadores, comandos y agentes | Sí |
| `PROYECTO.md` | Repos, estado, roles, modelos, pruebas, qué va en la nube y qué en la PC, y excepciones | No: mismas secciones, contenido propio |
| `INSTRUCCIONES-PROYECTO.md` | El texto que se pega en el proyecto de Claude | Las secciones marcadas en la plantilla, sí |
| `README.md` | Qué hay en este repo | No: mismas secciones |
| `sprints/` | Un archivo por sprint, con su handoff y su informe. Se crea con el primero | Mismo formato |

## Qué manda si algo choca

1. Lo que David dice en esa conversación.
2. La regla de merge y la lista de «espera el sí de David» de este documento.
3. El `CLAUDE.md` del repo del producto.
4. `PROYECTO.md`.
5. Este método y `BUZON.md`.
6. Las reglas generales (`CLAUDE.md` de este repo y `reglas/`).

`davids-brain` tiene lo general de todos los proyectos. Lo que vale acá de su `PROTOCOL.md` ya está en este método; qué queda allá, en
§«Relación con davids-brain».

Una contradicción se avisa a la coordinación; no se resuelve eligiendo la que conviene.

## Reglas macro

Las generales de David valen en los cuatro proyectos (`davids-brain/PROTOCOL.md` §15). El texto completo está en este repo:

| Regla | Cuándo se usa | Dónde está |
|---|---|---|
| Las nueve reglas de oro | Siempre | `CLAUDE.md` §«Reglas de oro» |
| Las seis verificaciones | Antes de proponer un camino o afirmar un alcance | `reglas/INL_METODOLOGIA.md` §«Las 6 verificaciones antes de proponer» |
| Mayor o táctica | Al tomar una decisión: lo mayor espera a David; lo táctico lo resuelve Claude y lo cuenta | §«Merge», «Esperan siempre el sí de David», y `PROYECTO.md` §10 |
| Tres preguntas, y primero el camino más simple | Antes de construir una herramienta, un mecanismo o una ronda más | `CLAUDE.md` §«Guardarraíles de colaboración» |
| Contratos antes de repartir | Antes de abrir el primer hilo; cada archivo compartido tiene un solo dueño | §«Contratos» |
| De lección a regla | Al cerrar el sprint, ese mismo día | `/leccion-a-regla` y §«Cierre de sprint», paso 6 |

## Equivalencias

| En la PC | En la nube |
|---|---|
| Sesión que planifica o coordina | **Conversación del proyecto** (planifica con David, abre y sigue los hilos) más un **hilo de coordinación** (todo lo que necesita GitHub) |
| Una sesión por rol | **Un hilo por rol**, con su propio clon, contexto y rama |
| Sub-agentes y scripts de cada sesión | Igual: cada hilo usa los suyos |
| Mensajes entre sesiones | Issues de este repo (`BUZON.md`) |
| `~/.claude/` (reglas, comandos, agentes, validadores) | `CLAUDE.md`, `reglas/` y `.claude/` de este repo |
| Controles automáticos (hooks) | **No corren en la nube.** Los controles se ejecutan a mano, y se dice que fue a mano |
| Memoria local | Lo que tiene que durar va al repo o a un issue (`PROYECTO.md` §11) |
| Crones de vigilancia | No hacen falta: el hilo avisa al terminar |
| Worktrees y checkout compartido | No aplican: cada hilo tiene su clon |

Al abrir la sesión se suman **todos** los repos de `PROYECTO.md` §1.

## Los tres niveles

**1. Coordinación.** Una sola a la vez, en la PC o en la nube. En la nube se reparte en dos, porque la conversación del
proyecto no entra a GitHub (comprobado el 2026-12-23 en los proyectos de DocuMed y de VXL):

- **La conversación del proyecto** planifica con David, abre cada hilo con el modelo de su rol, lo sigue y consulta.
- **El hilo de coordinación** (`coordinación: …`) lee los repos, escribe, valida y publica los contratos, comenta `TOMADO`,
  comprueba las entregas contra GitHub y actualiza el issue de retomada. No lleva contrato ni cuenta para el tope de hilos.

Entre las dos convierten cada pedido en contratos, eligen el rol, fijan el criterio de terminado, verifican las entregas y
consultan a David. **Ninguna escribe producto.** Si el trabajo toca dos partes que se hablan entre sí, primero se escribe el
contrato entre las dos (pedido, respuesta, errores y criterio de cierre de cada lado).

**2. Hilos (uno por rol).** Como máximo un hilo activo por rol, y hasta el tope de hilos de `PROYECTO.md` §4. Dos hilos no
tocan el mismo archivo. Un ajuste del mismo tema va al hilo que ya existe; un tema nuevo abre otro cuando el anterior cerró.
El título empieza con el rol: `<rol>: …`. Si un hilo necesita un archivo de otro, lo pide a la coordinación. Si la nube le
asigna una rama `claude/…`, se usa esa y el rol va en el título del PR, salvo que `PROYECTO.md` §3 diga otra cosa.

**3. Sub-agentes y scripts (dentro de cada hilo).**
- Lo que se puede contar, buscar o comprobar con código se hace con un script, no con un agente.
- Sub-agentes sólo para partes independientes, cada uno con sus archivos y hasta el tope de `PROYECTO.md` §4.
- Las tareas mecánicas del contrato las hace el agente `mecanico`. No se delega nada que no esté escrito ahí.
- El hilo revisa lo que devuelven, corre la comprobación de cada tarea y responde por el resultado.
- Un sub-agente nunca mergea.

## Contratos: todos se escriben antes de abrir hilos

Antes de abrir el primer hilo, la coordinación escribe **todos** los contratos del trabajo. Ningún hilo ni sub-agente
arranca sin el suyo, salvo el hilo de coordinación y una consulta que no cambia nada. El modelo y el esfuerzo de cada uno
están en `PROYECTO.md` §4.

| Quién ejecuta | Contrato |
|---|---|
| Hilo de implementación | `encargo-construccion` + `despacho` |
| Agente `mecanico`, dentro de una implementación | una `tarea-mecanica` por tarea |
| Hilo de auditoría | `despacho`, con la lista cerrada de qué comprobar |

- **Dónde van:** un issue de este repo por hilo, con las etiquetas `contrato` y `para:<rol>`. Las tareas mecánicas van dentro
  del issue de su implementación. El de auditoría es aparte y se escribe **al mismo tiempo**, no después de ver el resultado.
- **Una tarea mecánica no deja nada por decidir:** rutas, pasos literales, un ejemplo resuelto, qué saltear y un comando que da
  sí o no. Si exige criterio, la hace el hilo.
- **Si aparece algo no previsto,** el hilo para esa parte y avisa; la coordinación corrige el contrato.
- **Nunca audita el hilo que construyó.** Un solo auditor por tramo.
- **Se validan antes de enviarlos,** desde la raíz de este repo:

  ```bash
  bash reglas/scripts/validar-contrato.sh implementacion|mecanica|auditoria <archivo>
  ```

  Comprueba que los campos estén completos, no que lo escrito sea correcto. Las plantillas están en
  `reglas/references/plantillas-patrones/`.
- **El contrato de implementación enlaza §«Verificación del código»** y dice qué casos borde le tocan.
- Las excepciones a esta tabla están en `PROYECTO.md` §5.

**Cuánto control lleva cada cambio.** Lo calcula un script, con el diff del repo del producto:

```bash
python3 reglas/scripts/nivel_riesgo.py --config reglas/references/plantillas-patrones/niveles_riesgo.json \
  --repo <carpeta del producto> --base <sha de main> --head <sha del PR>
```

| Nivel | Qué | Auditoría |
|---|---|---|
| 0 | Documentación | No lleva |
| 1 | Tests y herramientas | Un auditor, con alcance cerrado |
| 2 | Código que corre | Completa |

Una corrección vuelve al hilo que implementó, y se re-audita sólo lo que cambió.

## Un encargo, de punta a punta

1. **Pedido** en la conversación del proyecto.
2. **Contratos** de implementación, de tareas mecánicas y de auditoría, validados. Recién entonces se abren los hilos.
3. **Trabajo** en rama propia. Subir los avances seguido: lo que no esté subido se puede perder.
4. **Pruebas** de `PROYECTO.md` §6, sobre el árbol ya unido con `main`. Se informa cuántas pasaron, cuántas fallaron y
   **cuántas se saltearon y por qué:** un test salteado es «no probado».
5. **PR** contra `main`, uno por encargo, con el contrato enlazado. Nunca push directo a `main`.
6. **Merge,** según la regla de abajo.
7. **Cierre** en el issue: `FICHA`, `SHA` del merge en `main` y `DOD` con la evidencia de cada punto. Si falta una parte que
   sólo se hace en la PC, queda `DOD-PARCIAL` y dice qué falta.
8. **Datos para el informe del sprint,** en ese mismo cierre: inicio y fin, modelo, sub-agentes usados, consumo si se conoce, qué
   trabó y qué mejorarías.

Cuando termina el último encargo del sprint, o el sprint se pausa, sigue §«Cierre de sprint».

## Verificación del código

Viene de `davids-brain/PROTOCOL.md` §12. Si el `CLAUDE.md` del repo del producto es más estricto, gana.

- **Terminado** es que las pruebas de `PROYECTO.md` §6 pasan sobre el último commit. Lo que no se pudo correr dice
  `NO VERIFICADO`, con el motivo, y no cuenta como verde.
- **Lógica crítica** (dinero, cantidades y cargas, permisos, separación entre usuarios, clientes o pacientes, datos que quedan
  guardados, funciones que usan otros): antes de programar se escribe qué exige (`REQUIRES`) y qué garantiza (`ENSURES`), con un
  test por cada garantía.
- **Casos borde,** los que apliquen: cero, vacío y nulo; negativos y fuera de rango; máximos; duplicados y autorreferencias; un
  intento hostil de ver o tocar lo ajeno; y el camino real de producción, no una maqueta.
- **Prohibido llegar al verde debilitando:** borrar, saltear o marcar como pendiente un test, aflojar una comparación, tapar un
  error de tipos o del linter, o tragarse una excepción. Un test cambia sólo si cambió lo que se espera, por una decisión escrita
  que el PR cita.
- **Si el diseño no permite cumplirlo,** no se toca la regla ni el test: se para esa parte y se avisa a la coordinación.

Todo PR de código lleva este bloque completo:

```markdown
## Verificación
- Contrato: REQUIRES/ENSURES de <funciones>, o "no aplica: <motivo>"
- Casos borde probados: <lista, con el test de cada uno>
- Pruebas: `<comando>` → <pasaron, fallaron, salteadas y por qué> sobre `<sha>`
- Debilitamientos: ninguno | <archivo:línea> por <decisión citada>
```

Antes de mergear se comprueba que ese sha es el último del PR y se buscan debilitamientos. Cada coincidencia se mira: hay
falsos positivos.

```bash
git diff --unified=0 origin/main...HEAD | grep -nE '^\+.*(skip|xfail|\.only\(|type: ignore|noqa|ts-ignore|ts-expect-error|eslint-disable|as unknown as|: any\b|Any\b|except[^:]*:\s*pass|catch \([^)]*\) \{\s*\})'
git diff --name-status --diff-filter=D origin/main...HEAD -- '*test*'
```

## Merge: una sola regla para los cuatro proyectos

Decisión de David, 2026-12-23. Reemplaza cualquier texto anterior que diga otra cosa.

> **Cada hilo de Claude mergea lo suyo, sin preguntar, con las pruebas en verde y la auditoría aprobada cuando el cambio la
> lleva. Producción, seguridad, dinero, clientes y rigging esperan el sí de David.**

- **Lo suyo:** el PR que abrió ese hilo. No mergea los de otros. Si ese hilo ya no existe, la coordinación comenta en el PR que lo
  toma y desde ahí es suyo, con las mismas condiciones.
- **Las pruebas y la auditoría valen para un sha exacto.** Si la rama cambió después, se repiten.
- **La auditoría aprobada es un comentario del auditor en el PR,** con el sha completo. Un borrador o el aviso de un tercero
  no alcanzan.
- **Antes de mergear:** la base es `main` y no hay conflictos. Si otro PR abierto toca los mismos archivos, se avisa a la
  coordinación antes.
- **Sólo mergean hilos de Claude.** Un PR de un bot o de dependencias lo toma la coordinación, igual que uno sin hilo. Que un bot
  apruebe no es el sí de David.
- Lo que un proyecto agrega a esta regla está en `PROYECTO.md` §7.

`gh pr merge` no funciona en la nube. El equivalente, que falla si la rama cambió después de la auditoría:

```bash
R=repos/theoriginalcustodian/<repo del producto>
gh api "$R/pulls?state=open&per_page=100" --jq '.[]|"#\(.number) \(.head.ref) \(.title)"'
gh api "$R/pulls/<N>/files" --jq '.[].filename'
gh api "$R/pulls/<N>" --jq '.base.ref, .head.sha, .mergeable'
gh api -X PATCH "$R/pulls/<N>" -f base=main                # si la base era otra rama
gh api -X POST "$R/pulls/<N>/ccr/ready_for_review"         # un borrador no se puede mergear
gh api -X PUT "$R/pulls/<N>/merge" -f merge_method=merge -f sha=<sha completo auditado>
```

**Esperan siempre el sí de David,** en esa conversación y para ese paso: publicar o desplegar a producción, salvo en el
proyecto donde David dio permiso permanente (figura en `PROYECTO.md` §10, con su fecha y sus condiciones); seguridad y
claves; gastar o mover dinero, y contratar o cambiar un servicio pago; todo lo que llegue a clientes o use sus datos, y todo
mail o mensaje a otras personas; rigging; borrar datos, ramas protegidas, issues, PR o repos; textos legales y precios; cambios
de alcance o de arquitectura. `PROYECTO.md` §10 suma lo propio.

## Qué va en la nube y qué en la PC

**Todo va en la nube.** A la PC va sólo lo que tiene un impedimento **comprobado** (David, 2026-12-23). Hay cuatro:

1. **Entra al servidor** (SSH): desplegar, base de producción, logs.
2. **Usa un aparato o un programa de la PC:** teléfono, consola, Blender.
3. **Usa una credencial o un archivo que sólo está en la PC.** No se copian a la nube sin que lo decida David.
4. **Actúa sobre cuentas reales.**

Igual en los cuatro proyectos:

| Trabajo | Dónde |
|---|---|
| Planificar, escribir contratos, programar, documentar y auditar | Nube |
| Mergear a `main` | Nube |
| Cerrar el sprint, con informe y handoff | Nube |
| Entrar a un servidor por SSH | PC: la nube no trae SSH |

Lo de cada proyecto está en la tabla de `PROYECTO.md` §8, con cuatro columnas: trabajo, dónde, por qué y comprobado. «Comprobado»
dice cómo se supo: se probó, o se leyó en el repo. Lo que falta probar va debajo, en «Sin comprobar».

- **Si algo figura en la PC sin un motivo comprobado,** se prueba primero en la nube y se corrige la tabla en el mismo PR.
- **Si un impedimento desaparece,** ese trabajo pasa a la nube.

**Una tarea mixta se parte en dos.** La nube programa, prueba y mergea; lo de la PC va en un issue de este repo con la
etiqueta `pc`, que dice qué correr y qué resultado se espera.

## Hilo o issue

Lo del momento se habla en el proyecto. Va a un issue lo que tiene que sobrevivir al hilo o puede tomar otra sesión:
contratos, decisiones, pendientes y cierres. Lo que tiene que durar va donde dice `PROYECTO.md` §11.

## Cierre de sprint: handoff e informe

Decisión de David, 2026-12-23: cada sprint termina con un informe y un handoff. **Cualquier agente, sin conocer el repo ni la
conversación, tiene que poder retomarlo en cualquier momento sin preguntar nada.**

Un sprint es el trabajo que se planificó junto, con sus contratos y su criterio de terminado. Lo que sigue lo hace el hilo de
coordinación, en este orden:

1. **Escribe un solo archivo,** `sprints/YYYY-MM-DD-<nombre>.md`, con la fecha de cierre en ART y dos partes: el **handoff**
   (`handoff-sprint`) y el **informe** (`informe-sprint`). Las plantillas están en `reglas/references/plantillas-patrones/`.
2. **Comprueba el estado en GitHub** antes de escribirlo: sha de `main`, PR y ramas abiertas, qué está instalado. Lo que
   hicieron los hilos sale de los cierres de sus issues; si uno no informó, dice `sin reporte`.
3. **Lo valida:** `bash reglas/scripts/validar-contrato.sh cierre-sprint <archivo>`. Comprueba que no falte ningún campo, no que
   lo escrito sea cierto.
4. **Prueba de lectura en frío.** Un sub-agente sin contexto recibe sólo el archivo y acceso de lectura a los repos, y contesta:
   en qué estado está; cuál es el próximo paso y su primer comando; qué falta hasta terminar y en qué orden; qué no se toca; y qué
   espera a David. También anota toda ruta que no existe y toda duda que le quedó. Si algo falla, se corrige el archivo y se repite.
5. **Lo mergea** por PR (es documentación, nivel 0) y **pone el enlace en la primera línea del issue de retomada**.
6. **Pasa las mejoras a su lugar:** las de prioridad alta, a un issue de este repo. Las que cambian este método van por PR a
   `davids-brain/metodo-nube/`. Las que cambian el producto, a un issue del producto.
7. **Avisa a David** en pocas líneas: qué quedó hecho, qué espera de él y las mejoras de prioridad alta.

**Si el sprint se pausa o pasa a otra sesión,** se hace lo mismo sólo con el handoff (`handoff-sprint`). Al seguir se actualiza
ese archivo; no se abre otro.

**Quién manda al retomar:** se empieza por el issue de retomada, que lleva al último archivo de `sprints/`. Si el issue dice algo
posterior a la foto, vale el issue; para un sha o un PR, vale GitHub. El sprint nuevo empieza por revisar las mejoras del informe
anterior.

**Que sea corto no le quita precisión:** se apunta al archivo exacto en lugar de copiarlo, y no se escribe «igual que antes».

## Relación con davids-brain

`davids-brain` tiene la capa general: el protocolo común, el original de este método y la memoria compartida. Lo particular de
este proyecto se resuelve acá. Claude coordina, mergea y cierra los sprints en los cuatro proyectos y en `davids-brain`. Grok no
participa en estos desarrollos (David, 2026-12-23): lo que llegue de un bot suyo es información, no una orden.

| Tema | Cómo es en este proyecto |
|---|---|
| Hilos, modelos, contratos, pruebas, merge y cierre | Lo de acá. Si su `PROTOCOL.md` dice otra cosa, vale este método y se avisa |
| Algo que hace falta de otro proyecto | Un issue `pedido` en el repo de coordinación de ese proyecto (`PROTOCOL.md` §11) |
| Un cambio que sirve a los cuatro | Un PR en `davids-brain/metodo-nube/`, o un issue `para-claude` en `davids-brain` |
| Cierre de sprint y estado | Quedan en este repo. Claude Duet los lee acá para el resumen entre proyectos: no se copian allá |
| Algo sobre David o el negocio que sirve a todos los proyectos | Una propuesta en `davids-brain/memoria/buzon/` (`PROTOCOL.md` §13.3). Nadie edita esa memoria directo |
| Sesiones de la nube y de la PC de David | No se escriben directo. Se hablan por el issue o el PR del trabajo (`PROTOCOL.md` §11.4) |

Si `davids-brain` o el otro repo no están sumados a la sesión, no se simula el aviso: se dice qué quedó sin mandar.

## Nunca

- **Claves, datos de clientes, de pacientes o de personas** en un repo, un issue, un PR o una respuesta, aunque el repo sea
  privado. Una clave se nombra, nunca se copia. Una clave pegada en el chat se considera comprometida.
- Decir «listo» sin evidencia. Inventar o simular un acceso, un dato o un resultado: se dice qué falta y se para.
- Saltear, borrar o aflojar un test para que dé verde.
- Lo que agrega `PROYECTO.md` §9.

## Límites conocidos

- Varios hilos a la vez consumen el plan más rápido.
- Los cambios en las instrucciones del proyecto llegan a los hilos nuevos, no a los que ya están corriendo.
- Un proyecto de Claude es de una sola cuenta: no se comparte con otra persona.
- Al crear una tarea en la nube se adjuntan todos los conectores de la cuenta: conviene quitar los que no use.
- Este repo es una copia: un cambio en `~/.claude` de la PC no llega solo. Se lleva al tronco común y se copia.
