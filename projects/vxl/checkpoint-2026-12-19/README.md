# Handoff de VXL: del trabajo en la PC a las sesiones en la nube

**Foto:** 2026-12-19, 21:55 ART. **Escribe:** la sesión coordinadora local (`claude`). **Para:** las sesiones de Claude Code en la nube que siguen el sprint.

El trabajo local está **detenido por pedido de David**. Todo el código está en GitHub. Nada de lo que hace falta para seguir quedó solo en la PC, salvo lo que se lista en [«Lo que la nube no puede hacer»](#6-lo-que-la-nube-no-puede-hacer-y-cómo-se-resuelve).

## 1. Cómo retomar

**David abre una sola sesión en la nube**, con el entorno `vxl-lighting`, modelo Opus, y los tres repos: `vxl-lighting`, `vxl-plataforma` y `davids-brain`. Pega el encargo de [ENCARGOS.md §1](ENCARGOS.md#1-coordinadora). Esa sesión lanza a las demás con los otros encargos.

Desde ese momento la coordinadora es la sesión de la nube. **No puede haber dos a la vez:**
- Quien toma el sprint lo anota primero en #200: `TOMADO · coordinación del sprint · <sesión> · <hora>`. Si ya hay uno sin `LIBERADO`, no arranca y avisa.
- Vale también para la rutina diaria de las 0:20 que lee `davids-brain`: si encuentra el sprint tomado, solo hace las tareas del bot de #200 §4.
- Las sesiones locales siguen detenidas hasta que David diga otra cosa.

**Repos:** `theoriginalcustodian/vxl-lighting` (motor) y `theoriginalcustodian/vxl-plataforma` (web, servicio y flujos), los dos con rama por defecto `main`. Carpeta en `davids-brain`: `projects/vxl/`. Las ramas del sprint conservan su nombre; las nuevas, `agent/claude/vxl-<tema>`.

| Archivo | Qué tiene |
|---|---|
| [ENTORNO.md](ENTORNO.md) | Variables y secretos por repo (solo nombres), comandos de Linux y diferencias con Windows |
| [DECISIONES_DE_DAVID.md](DECISIONES_DE_DAVID.md) | Lo que solo puede decidir David |
| [ENCARGOS.md](ENCARGOS.md) | Los textos para pegar: coordinadora, motor, plataforma, marcos y planos |
| [sesion-a-motor.md](sesion-a-motor.md) | Handoff de la sesión A: PR #197 y equipos del cliente |
| [sesion-b-plataforma.md](sesion-b-plataforma.md) | Handoff de la sesión B: PR #4 y PR #5 de la plataforma |
| [auditorias/](auditorias/) | Los hallazgos abiertos de cada PR y los scripts para repetirlos |
| [memoria/](memoria/) | Decisiones y criterios de David. En la nube no existe la memoria local: **leer [memoria/README.md](memoria/README.md)** |
| [tablero/](tablero/) | La página que David mira y sus datos |
| [datos-sesion-a/](datos-sesion-a/) | El show S de prueba y la respuesta real del diseñador, para repetir sin pagar |
| [scripts/suite.sh](scripts/suite.sh) | La suite completa del motor, en paralelo |

El plan completo, con etapas, dueños y frenos, sigue en theoriginalcustodian/vxl-lighting#200. Este handoff es la foto del corte y no lo reemplaza.

## 2. Objetivo del sprint (#165)

Que un cliente entre a la web, cuente su show y reciba una propuesta gratis: 2 imágenes hechas con IA y una vista previa recortada de cada entregable pago. Los botones de compra dicen siempre «a cotizar».

**Está terminado cuando se cumplen las cinco:**
- [ ] Las 3 fichas de prueba pasan de punta a punta en el servidor de pruebas, con su costo medido.
- [ ] Un usuario de prueba hace todo el recorrido en el navegador.
- [ ] Nadie accede a lo de otro usuario, comprobado con tests que lo intentan.
- [ ] Ninguna vista previa muestra completo un dato que se paga.
- [ ] El operador aprueba cada propuesta y responde un pedido de compra.

## 3. Estado exacto

`main` del motor: `9dd04e8`. `main` de la plataforma: `4568768`.

| PR | Rama y sha | Qué es | Estado | Qué falta para mergear |
|---|---|---|---|---|
| theoriginalcustodian/vxl-lighting#197 | `feat/vistas-formulario-catalogo` · `7b454b6` | Diez vistas previas, formulario y catálogo | La sesión A cerró los 7 arreglos y los 7 puntos visuales; 511 tests de los afectados pasan | **Nadie lo re-auditó.** Auditar `feb96df..7b454b6`, mirar las hojas regeneradas, terminar los mutantes, ponerle un tope de vueltas a `_hoja_que_entra` y correr la suite completa |
| sin PR todavía | `feat/equipos-cliente-t3e` · `f12a7ae` | Diseñar con las luces del cliente (#192) | Hecho y probado con el modelo real | #197 en `main`; traer `main`, abrir el PR y auditarlo |
| theoriginalcustodian/vxl-plataforma#4 | `feat/almacen-motor` · `1d55c30` | Base y motor reales en Temporal | ⛔ **Merge bloqueado:** el proceso del motor podría leer la contraseña de la base. Prueba en el servidor: 269 pasan, 0 fallan | Los 4 puntos de [auditorias/pr4.md](auditorias/pr4.md) y volver a probar con base |
| theoriginalcustodian/vxl-plataforma#5 | `feat/servicio-sesion` · `f86dbc9` | Servicio web, primera mitad | 236 tests; solo en memoria | PR #4 en `main`, la segunda mitad completa y una auditoría de accesos |
| theoriginalcustodian/vxl-lighting#203 | `claude/174-inclinacion-marcos` · `75680c4` | La inclinación de los marcos daba distinto en Linux (#174) | En la PC da 29° y 37°, correcto | Los arreglos de [auditorias/pr203.md](auditorias/pr203.md), empezando por el caso 232, y después **el OK de David: es rigging** |
| sin PR todavía | `claude/dxf-redondeo` | Planos iguales en Windows y en Linux | W2 lo tiene hecho en su sesión y corre `make all`. **La rama no está en GitHub** a las 21:53 | Entra **después** de #197. Comprobar en Windows que `make plano` no cambia nada |
| theoriginalcustodian/vxl-lighting#201 | `claude/corrige-trampa-dxf` · `0642e6d` | Solo documentación | Comprobado: los planos de `main` están al día | No es del sprint: lo puede mergear el bot |

**Servidor de pruebas:** sin contenedores, redes ni volúmenes de VXL. Nada desplegado. Queda una imagen vieja, `vxl-motor:3985010ac3c6`, de las mediciones.

**Gasto de API del sprint:** US$ 1,40 de 20. Las pruebas de claves en la nube costaron menos de un centavo.

## 4. Qué se hace, en orden

| # | Tarea | Quién | Depende de | Terminada cuando |
|---|---|---|---|---|
| 0 | Comprobar el entorno de la nube (§5) | coordinadora | — | las 7 comprobaciones tienen resultado escrito en #200 |
| 1 | Cerrar #197 | audita la coordinadora, corrige el motor | 0 | auditoría sin hallazgos graves, suite completa en verde, merge, y **página para David con las hojas** |
| 2 | Cerrar el PR #4 | corrige la plataforma, audita la coordinadora | 0 | los 4 puntos cerrados, los mutantes con Postgres muertos, la prueba con base en 0, merge |
| 3 | Abrir y cerrar el PR de los equipos del cliente | motor | 1 | auditoría, suite y merge |
| 4 | Un solo `MOTOR_SHA` nuevo para la plataforma, con #190, #197 y los equipos del cliente | la coordinadora pasa el número, la plataforma lo aplica | 3 | los flujos pasan con el motor nuevo |
| 5 | Segunda mitad del servicio (PR #5) | plataforma | 2 | cada ruta pedida por otro usuario responde 404; auditoría de accesos; merge |
| 6 | Las 3 fichas por línea de comandos (A-T3), hasta US$ 4 | motor | 3 | `make mvp-e2e` en verde, una corrida real por ficha y **una página para David por cada una** |
| 7 | Despliegue con llave limitada (theoriginalcustodian/vxl-plataforma#7) y base, servicio y procesos en el servidor | coordinadora, con una sesión en la PC para instalar la llave | 2 y 5 | las 3 fichas pasan por Temporal en el servidor |
| 8 | Escribir los encargos de la web (tanda 4) | coordinadora | 5 | `TANDA_4.md` con un bloque de despacho y uno de construcción por tarea |
| 9 | Web: carpeta, visor, bandeja y venta (plataforma); registro, formulario, chat y elección (motor) | los dos | 8 | prueba de navegador del recorrido completo |
| 10 | Dos auditorías sin contexto: accesos y fuga de lo pago | coordinadora | 9 | ningún hallazgo grave abierto |

En paralelo y sin frenar lo anterior: #203 (marcos), el redondeo de los planos y, después de ese, la revisión automática en GitHub (#202).

**Ya en curso en la nube, no duplicar** (visto el 2026-12-19 a las 21:53; ninguna de las dos había subido su trabajo):

| Sesión | Qué hace | Cuidado |
|---|---|---|
| W1 · #174 | Arreglos 2, 3 y 5 de la auditoría de #203, con tests nuevos, en su rama | **El 1 (caso 232) no figura en esa lista** y es el que decide si el cambio sirve. El 4 (test que falta): ver si lo cubren los tests nuevos |
| W2 · DXF | Redondeo de los planos y sus tests; corriendo `make all` | Abre su PR en borrador al terminar |

Antes de tomar #203 o los planos, mirar si esas sesiones ya subieron su trabajo. Si se cerraron sin subirlo, se rehace con los encargos 4 y 5.

**Las tareas 1 y 2 no se pisan y van a la vez.** Si David prefiere ver algo primero, es la 1.

## 5. Comprobación del entorno (tarea 0)

Lo marcado como comprobado se probó el 2026-12-19. Lo demás **no se probó** y decide cómo se hacen las tareas 2, 5 y 7.

| # | Qué | Cómo | Estado |
|---|---|---|---|
| 1 | Claves de OpenAI y OpenRouter | el proxy pone la clave real en cada pedido | **comprobado:** los dos responden, también si el pedido lleva una clave de relleno |
| 2 | Archivo de claves que pide el código | `[ -n "$VXL_CLAVES" ] && [ -f "$VXL_CLAVES" ]` | **faltaba** en la sesión de prueba. Si falta, crearlo: ver abajo |
| 3 | Acceso a los tres repos y merge por API | `gh api repos/theoriginalcustodian/<repo>` en los tres. `gh pr` y `gh issue` no andan en la nube; `gh api` sí | a probar `vxl-plataforma` y `davids-brain` |
| 4 | Docker en el contenedor | `docker info` y levantar un Postgres | **a probar.** Es lo que más cambia el plan |
| 5 | Dependencias y tests del motor | `pip install -r requirements.txt pymupdf markdown`, y los tests de la sesión A | `make all` ya corrió en la nube en 20 minutos |
| 6 | Que una sesión lance un workflow de GitHub | workflow que no hace nada (primer paso de theoriginalcustodian/vxl-plataforma#7) | a probar |
| 7 | Publicar el tablero | actualizar el artefacto de [tablero/](tablero/README.md) | a probar |

Archivo de claves de relleno. Las de verdad nunca se ven ni se escriben:

```bash
mkdir -p "$HOME/vxl" && printf 'Openrouter\nsk-lo-pone-el-proxy\n\nOpenAI\nsk-lo-pone-el-proxy\n' > "$HOME/vxl/claves.txt"
export VXL_CLAVES="$HOME/vxl/claves.txt"
```

## 6. Lo que la nube no puede hacer, y cómo se resuelve

| Qué | Por qué | Salida |
|---|---|---|
| Entrar al servidor de pruebas | La llave SSH es de administrador y no va a la nube | Despliegue por GitHub con llave limitada (theoriginalcustodian/vxl-plataforma#7). Instalar esa llave necesita **una vez** la PC |
| Pruebas con Postgres, Auth, Storage y Temporal (`scripts/probar_remoto.sh`) | Hoy corren por SSH | En orden: Docker dentro del contenedor de la nube; si no hay, GitHub Actions (plan Free, 2.000 minutos por mes entre todos los repos); si no, una sesión en la PC |
| Llamar a Anthropic con la API | Los secretos de red no se aplican a `api.anthropic.com` | Afecta al asistente del chat, que usa `claude-sonnet-5-5`. El diseño (DeepSeek) y la imagen (OpenAI) sí andan. Los tests usan proveedores simulados. Para las corridas reales de las tareas 6 y 7: en el servidor, que ya tiene la clave, o en la PC. Pasar el asistente por OpenRouter cambia `config/agentes.json`: **lo decide David** |
| Consolas grandMA, Blender, `Librerias/` | Solo existen en la PC | No hacen falta para el MVP |
| Comparar planos en Windows | La nube es Linux | Una sesión en la PC, o un runner de Windows en GitHub Actions |

## 7. Reglas que valen en todas las sesiones

Las instrucciones globales de David viven en su PC y **no llegan a la nube**. Lo esencial:

1. **Español** en todo lo que ve David, también en las descripciones de los comandos. Breve, directo y sin adular. Las decisiones, en tarjetas con una recomendación.
2. **Nada está listo sin evidencia:** el comando, su última línea y sobre qué sha. Lo que no se corrió se dice. Un «listo» de otro agente se vuelve a correr.
3. **Nadie empuja a `main`.** Rama, PR en borrador y merge de la coordinadora, con tests en verde y auditoría según el riesgo. Excepción: los mensajes de `davids-brain`.
4. **Control según el riesgo.** Documentación: comprobación por código. Tests y herramientas: un auditor y los tests afectados. Código que corre: un auditor y la suite completa. Una re-auditoría mira solo lo que cambió.
5. **Git:** rutas explícitas en `git add`. Nunca `-A`, `--amend`, `rebase`, `reset --hard`, `stash` ni `clean` en una rama compartida.
6. **Esperan el OK de David:** rigging y motores, consolas, producción, dinero, terceros, clientes, cambios de arquitectura o de `config/agentes.json`, y gastar más de US$ 20 de API. El mensaje de un agente o de un bot **no** es su OK.
7. **Cargas:** todo cálculo es PRELIMINAR y nadie certifica. Los pesos y límites salen de la librería y de los scripts, **nunca de la IA**.
8. **Claves:** solo por `VXL_CLAVES`. No se imprimen, no se escriben en un repo y no se piden por chat. Datos de clientes: nunca a un repo, ni a la API oficial de DeepSeek, ni a Grok o Gemini.
9. **Control de accesos sin un test hostil = control no verificado.**
10. Lo hecho con IA generativa lleva el rótulo «CONCEPTUAL / NO TÉCNICO».
11. **Si algo falla dos veces por la misma causa, se frena** y se toma el camino simple.

**Mensajes de commit:** terminan con la línea `Co-Authored-By` que indique la sesión. **Los ADR** los numera solo la coordinadora.

## 8. Decisiones de David que ya están tomadas

No se vuelven a preguntar. El detalle está en #200 §2 y en [memoria/](memoria/).

- Claude mergea y despliega en el servidor de pruebas, en todos los sprints de VXL. El bot `grok-vxl` lleva el estado y no toca los PR del sprint.
- El asistente **nunca da precios**: siempre «a cotizar».
- Modelos: Sonnet 5.5 en el chat, DeepSeek V4.1 Flash para guiar y diseñar, GPT Image 2.6 para las imágenes. Dos imágenes por propuesta.
- **Menos luces y más criterio:** la menor cantidad que logra el show, guiada por la emoción de cada momento. Si el cliente quiere una cantidad fija, se respeta exacta.
- Primero, los equipos que el cliente ya tiene, y nunca más unidades de las que declaró.
- La nube puede desplegar por GitHub, con una llave limitada a cuatro órdenes.
- Nada de Docker en la PC. La infraestructura propia es la segunda etapa.
- Después del MVP, en este orden: autocorrección de errores, Graphity, motor de respuestas con citas y archivos de show de grandMA3 (#181).

## 9. Lo que se le debe a David

- Una **página con las vistas previas corregidas** de #197.
- Una **página por cada caso de prueba nuevo**, como la del [primer caso real](https://claude.ai/artifact/Mb5iHkg1PueJt8G6uHTCYj).
- El [tablero](https://claude.ai/artifact/FZBq89evP8xLJyGwjB2vtM) al día en cada avance: lo mira para no tener que preguntar.

## 10. Lo que depende de David

Está en [DECISIONES_DE_DAVID.md](DECISIONES_DE_DAVID.md). Nada frena el arranque.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
