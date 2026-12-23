# Método de trabajo en la nube: versión maestra

Acá vive el original de cómo trabaja Claude en los cuatro proyectos. Cada repo de coordinación tiene una **copia idéntica**, porque los hilos de un proyecto leen su propio repo.

| Proyecto | Repo de coordinación (privado) | Producto |
| --- | --- | --- |
| Copiloto del Emprendedor | `copiloto-coordinacion` | `copiloto-emprendedor` (público) |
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

Lo propio de cada proyecto (roles, carpetas, modelos, pruebas, qué va en la PC, excepciones) **no está acá**: está en el `PROYECTO.md` de su repo, con las mismas 13 secciones en los cuatro.

## Cómo se detecta que una copia se desvió

```bash
python3 metodo-nube/comparar.py                    # lee los cuatro repos en GitHub
python3 metodo-nube/comparar.py --clones <carpeta> # usa clones locales
```

Compara archivo por archivo, más las secciones de `PROYECTO.md` y `README.md`, los bloques comunes de `INSTRUCCIONES-PROYECTO.md` y las etiquetas. Sale con 0 si todo es igual, con 1 si algo se desvió (y dice qué) y con 2 si no pudo leer un repo. No corre solo: se usa al cambiar el método y cuando haya una duda.

Una diferencia a propósito se declara en `proyectos.json`, con su motivo. Hoy hay una: en VXL el agente `mecanico` usa Sonnet, porque David no quiere Haiku en ese proyecto.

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
