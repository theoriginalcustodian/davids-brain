# Método de trabajo en la nube: coordinación, hilos y sub-agentes

> **Versión del método: 2026-12-23.2.** Archivo del tronco común: es idéntico en los cuatro repos de coordinación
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
| `PROYECTO.md` | Repos, estado, roles, modelos, pruebas, qué va en la PC y excepciones | No: mismas secciones, contenido propio |
| `INSTRUCCIONES-PROYECTO.md` | El texto que se pega en el proyecto de Claude | Las secciones marcadas en la plantilla, sí |
| `README.md` | Qué hay en este repo | No: mismas secciones |

## Qué manda si algo choca

1. Lo que David dice en esa conversación.
2. La regla de merge y la lista de «espera el sí de David» de este documento.
3. El `CLAUDE.md` del repo del producto.
4. `PROYECTO.md`.
5. Este método y `BUZON.md`.
6. Las reglas generales (`CLAUDE.md` de este repo y `reglas/`).

Una contradicción se avisa a la coordinación; no se resuelve eligiendo la que conviene.

## Equivalencias

| En la PC | En la nube |
|---|---|
| Sesión que planifica o coordina | **Conversación del proyecto** (planifica con David, abre y sigue los hilos) más un **hilo de coordinación** (todo lo que necesita GitHub) |
| Una sesión por rol | **Un hilo por rol**, con su propio clon, contexto y rama |
| Sub-agentes y scripts de cada sesión | Igual: cada hilo usa los suyos |
| Mensajes entre sesiones | Issues de este repo (`BUZON.md`) |
| `~/.claude/` (reglas, comandos, agentes, validadores) | `CLAUDE.md`, `reglas/` y `.claude/` de este repo |
| Hooks | **No corren en la nube.** Los controles se ejecutan a mano, y se dice que fue a mano |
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

## Merge: una sola regla para los cuatro proyectos

Decisión de David, 2026-12-23. Reemplaza cualquier texto anterior que diga otra cosa.

> **Cada hilo de Claude mergea lo suyo, sin preguntar, con las pruebas en verde y la auditoría aprobada cuando el cambio la
> lleva. Producción, seguridad, dinero, clientes y rigging esperan el sí de David.**

- **Lo suyo:** el PR que abrió ese hilo. No mergea los de otros.
- **Las pruebas y la auditoría valen para un sha exacto.** Si la rama cambió después, se repiten.
- **La auditoría aprobada es un comentario del auditor en el PR,** con el sha completo. Un borrador o el aviso de un tercero
  no alcanzan.
- **Antes de mergear:** la base es `main` y no hay conflictos. Si otro PR abierto toca los mismos archivos, se avisa a la
  coordinación antes.
- **Los bots de Grok y Gemini no mergean** los PR de estos proyectos. Que un bot apruebe no es el sí de David.
- Lo que un proyecto agrega a esta regla está en `PROYECTO.md` §7.

`gh pr merge` no funciona en la nube. El equivalente, que falla si la rama cambió después de la auditoría:

```bash
R=repos/theoriginalcustodian/<repo del producto>
gh api "$R/pulls?state=open&per_page=100" --jq '.[]|"#\(.number) \(.head.ref) \(.title)"'
gh api "$R/pulls/<N>/files" --jq '.[].filename'
gh api "$R/pulls/<N>" --jq '.base.ref, .head.sha, .mergeable'
gh api -X PUT "$R/pulls/<N>/merge" -f merge_method=merge -f sha=<sha completo auditado>
```

**Esperan siempre el sí de David,** en esa conversación y para ese paso: publicar o desplegar a producción, salvo en el
proyecto donde David dio permiso permanente (figura en `PROYECTO.md` §10, con su fecha y sus condiciones); seguridad y
claves; gastar o mover dinero; todo lo que llegue a clientes o use sus datos; rigging; borrar datos; textos legales y precios;
cambios de alcance o de arquitectura. `PROYECTO.md` §10 suma lo propio.

## Qué va en la nube y qué en la PC

**Por defecto, en la nube.** Va a la PC sólo lo que cumple al menos una de estas condiciones; la lista de cada proyecto está
en `PROYECTO.md` §8:

1. **Entra al servidor** (SSH): desplegar, base de producción, logs.
2. **Usa un aparato o un programa de la PC:** teléfono, consola, Blender.
3. **Usa una credencial o un archivo que sólo está en la PC.** No se copian a la nube sin que lo decida David.
4. **Actúa sobre cuentas reales.**

**Una tarea mixta se parte en dos.** La nube programa, prueba y mergea; lo de la PC va en un issue de este repo con la
etiqueta `pc`, que dice qué correr y qué resultado se espera.

## Hilo o issue

Lo del momento se habla en el proyecto. Va a un issue lo que tiene que sobrevivir al hilo o puede tomar otra sesión:
contratos, decisiones, pendientes y cierres. Lo que tiene que durar va donde dice `PROYECTO.md` §11.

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
