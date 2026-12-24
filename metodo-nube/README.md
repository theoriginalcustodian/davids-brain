# Método de trabajo en la nube: versión maestra

Acá vive el original de cómo trabaja Claude en los cuatro proyectos. Cada repo de coordinación tiene una **copia idéntica**, porque los hilos de un proyecto leen su propio repo.

| Proyecto | Repo de coordinación (privado) | Producto |
| --- | --- | --- |
| Copiloto del Emprendedor | `copiloto-coordinacion` | `copiloto-emprendedor` |
| DocuMed | `documed-ops` | `documed` |
| Alquimistas del Éxito | `alquimistas-coordinacion` | `alquimistas-del-exito` |
| VXL Lighting | `vxl-coordinacion` | `vxl-lighting`, `vxl-plataforma` |

## Qué hay acá

| Archivo | Qué es |
| --- | --- |
| `tronco/` | Los archivos idénticos en los cuatro: `METODO-NUBE.md`, `BUZON.md`, `CLAUDE.md`, `reglas/` y `.claude/` |
| `INSTRUCCIONES-PLANTILLA.md` | Las secciones comunes del texto que David pega en cada proyecto de Claude. Donde dice `{{PROPIO}}` va lo de cada uno |
| `proyectos.json` | Los cuatro repos, las etiquetas comunes, las secciones obligatorias y las excepciones declaradas |
| `comparar.py` | Compara los cuatro repos con esta versión |
| `pruebas_controles.py` | Pruebas de los controles de merge. No se copia. Se corre al cambiar `tronco/reglas/scripts/` o `niveles_riesgo.json` |

Lo propio de cada proyecto (roles, carpetas, modelos, pruebas, qué va en la nube y qué en la PC, excepciones) **no está acá**: está en el `PROYECTO.md` de su repo, con las mismas 13 secciones en los cuatro.

## Qué hereda cada repo de `PROTOCOL.md`

| Regla de `PROTOCOL.md` | Dónde está en los cuatro repos |
| --- | --- |
| §4.4 quién mergea | `METODO-NUBE.md` §«Merge» |
| §6 qué espera a David | `METODO-NUBE.md` §«Merge» y `PROYECTO.md` §10 |
| §7.1 cómo se escribe | `BUZON.md` §«Cómo se escribe» |
| §10 cierre de sprint, handoff y mejora continua | `METODO-NUBE.md` §«Cierre de sprint» y las plantillas `handoff-sprint` e `informe-sprint` |
| §11 pedidos entre proyectos y sesiones de la PC | `METODO-NUBE.md` §«Relación con davids-brain» |
| §12 verificación del código | `METODO-NUBE.md` §«Verificación del código» |
| §13 memoria compartida | `METODO-NUBE.md` §«Relación con davids-brain» |
| §14 trabajo en paralelo | `METODO-NUBE.md` §«Los tres niveles» y `PROYECTO.md` §4, que mandan si difieren |
| §15 reglas macro | `METODO-NUBE.md` §«Reglas macro», `CLAUDE.md` y `reglas/INL_METODOLOGIA.md` |
| §16 nube y PC | `METODO-NUBE.md` §«Qué va en la nube y qué en la PC» y `PROYECTO.md` §8 |
| §17 orden de trabajo y escala | `METODO-NUBE.md` §«Orden de trabajo y escala», los campos «Etapa» y «Escala» de `encargo-construccion` y el bloque «Orden de trabajo» de las instrucciones |
| §18 reutilizar y resolver de raíz | `METODO-NUBE.md` §«Reutilizar y resolver de raíz», los campos «Qué se buscó antes» y «Causa raíz» de `encargo-construccion` y el bloque «Cómo se construye» de las instrucciones |
| §1, §2, §3, §8 y §9: roles generales, niveles, ruteo, perfiles y estado de todos | No se copian: son de la coordinación entre proyectos. Dentro de cada uno, los roles y modelos están en `PROYECTO.md` §3 y §4 |
| §5 ciclo de trabajo | `METODO-NUBE.md`, del contrato al cierre |

Quien cambia una de esas reglas en `PROTOCOL.md` actualiza el tronco en el mismo PR, y al revés.

## Cómo se detecta que una copia se desvió

```bash
python3 metodo-nube/comparar.py                    # lee los cuatro repos en GitHub
python3 metodo-nube/comparar.py --clones <carpeta> # usa clones locales
```

Compara archivo por archivo, más las secciones de `PROYECTO.md` y `README.md`, los bloques comunes de `INSTRUCCIONES-PROYECTO.md` y las etiquetas. Sale con 0 si todo es igual, con 1 si algo se desvió (y dice qué) y con 2 si no pudo leer un repo. No corre solo: se usa al cambiar el método y cuando haya una duda.

Una diferencia a propósito se declara en `proyectos.json`, con su motivo. Hoy hay una, pendiente de alinear: en VXL el agente `mecanico` de `vxl-coordinacion` sigue en Sonnet. Decisión de David del 2026-12-20, 12:55 ART, confirmada el 2026-12-24: los barridos van por Haiku, también en VXL (`PROTOCOL.md` §14.1).

## Cómo se cambia el método

1. Se edita `tronco/` (o la plantilla) en una rama de este repo, y se actualiza la versión en `METODO-NUBE.md` y en `proyectos.json`.
2. `python3 metodo-nube/comparar.py --clones <carpeta> --copiar` lleva los archivos del tronco a los cuatro clones. La plantilla de instrucciones no se copia sola: el script señala el bloque que cambió y se corrige a mano.
3. Un PR por repo, y el de `davids-brain` al final.
4. `python3 metodo-nube/comparar.py` tiene que salir con 0.
5. Si cambiaron las instrucciones, David las vuelve a pegar en el proyecto de Claude. Llegan a los hilos nuevos.

Nunca se edita una copia directamente: el próximo cambio la pisaría.

## Decisiones de David que lo sostienen

- 2026-12-23: las instrucciones y los protocolos quedan iguales y coherentes en los cuatro repos, y `davids-brain` coordina a todos.
- 2026-12-23: cada hilo de Claude mergea lo suyo, con las pruebas en verde y la auditoría aprobada cuando el cambio la lleva. Producción, seguridad, dinero, clientes y rigging esperan su sí.
- 2026-12-23: Copiloto y DocuMed despliegan sin preguntarle. Está en el §10 de su `PROYECTO.md`, con las condiciones. VXL y Alquimistas siguen esperando su sí.
- 2026-12-23: los cuatro heredan los protocolos de `davids-brain`, y el informe de cierre es por sprint, con un handoff que cualquier agente pueda retomar sin conocer el repo. Reemplaza al informe por franja.
- 2026-12-23, 10:45 ART: `davids-brain` queda en coherencia con los cuatro repos y solo con la capa general. Los merges los hace Claude, también en `davids-brain`. Grok queda fuera de estos desarrollos. Lo particular de cada repo se ve en cada repo.
- 2026-12-23, 11:07 ART: se suman las reglas macro de la configuración global de la PC y la tabla de nube y PC, y quedan en pausa las franjas y el informe en página. Lo que se pueda hacer en la nube se hace en la nube.
- 2026-12-23, 13:09 ART: en todos los repos, primero la app usable al 100 %, compilada y probada en celulares; lo periférico (pagos, gestión de clientes, soporte técnico) pasa al sprint siguiente, y todo se programa pensado para escalar. Reemplaza lo que había dicho a las 13:03, con pagos y gestión de clientes dentro del MVP.
- 2026-12-23, 13:13 ART: no reinventar la rueda y resolver siempre de raíz pasan a los protocolos y a las instrucciones. Ya estaban como regla general, traídas de la configuración de la PC, pero nada las comprobaba: ahora van en el contrato, en el PR y en la auditoría.
