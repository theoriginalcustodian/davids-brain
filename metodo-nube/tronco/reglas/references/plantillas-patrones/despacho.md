# Plantilla: despacho de una tarea o de una auditoría

Cuándo: antes de encargar cualquier trabajo a otra sesión o a un subagente (construir, auditar, re-auditar). El control se elige por lo que el cambio puede romper, no por costumbre. Patrón P-18 del registro.

El nivel lo calcula `~/.claude/scripts/nivel_riesgo.py` a partir de los archivos que toca el cambio:

| Nivel | Qué toca | Control que corresponde | Suite admitida |
|---|---|---|---|
| 0 | Documentación (`docs/`, `sprints/`, `README`, `CHANGELOG`) o sólo comentarios | Comprobación por código, sin auditor | `ninguna` o `afectados` |
| 1 | Tests, experimentos, herramientas y todo otro `.md` | Un auditor, alcance cerrado | `ninguna` o `afectados` |
| 2 | Código o configuración que corre, y prompts | Protocolo completo | cualquiera |

En una re-auditoría, la base del cambio es el sha ya auditado: el nivel y lo que se mira salen del delta, no del PR entero.

Se valida con `python -I -X utf8 ~/.claude/scripts/validar_despacho.py <archivo> [--repo DIR]`. Con `--repo`, el validador recalcula el nivel y rechaza si no coincide con el declarado o si «Cambio» no trae los sha. Pedir más control que el del nivel exige escribir el motivo en «Excepción al nivel».

«Ejecución» va igual en construcción y en auditoría: empieza con `Hilo: <modelo>` y no lleva sub-viñetas en negrita. Cada fila tiene un solo ejecutor, y «Quién» empieza con él. Una `|` dentro de una celda se escribe `\|`. Si no se delega nada, en lugar de la tabla va `Reparto: ninguno`; en un hilo Opus, `Reparto: ninguno: <motivo>`. Reparto de partida para una auditoría:

| Parte | Quién | Modelo | Cómo se comprueba |
|---|---|---|---|
| Leer el cambio, atacar el diseño y dar el veredicto | El hilo | Opus | Comentario en el PR |
| Correr suite y mutantes | Script | No lleva | Código de salida y registro |
| Escribir casos hostiles y bancos | Sub-agente | Sonnet | El auditor repite una muestra |

Al cerrar la tarea se informa el tiempo gastado contra el presupuesto. Al llegar a 1,5 veces el presupuesto: parada y una línea a quien decide.

<!-- plantilla: despacho -->
- **Tarea:** el id y una línea con lo que se pide.
- **Cambio:** `<sha base>..<sha head>`; en una re-auditoría, la base es el sha ya auditado. Si todavía no hay commits: los archivos que se prevé tocar.
- **Nivel de riesgo:** la primera línea que imprime `nivel_riesgo.py` sobre ese cambio («NIVEL n · …»).
- **Presupuesto:** el tiempo en minutos u horas, y la decisión o el valor que lo justifica.
- **Qué comprobar:** la lista cerrada de lo que se mira; nada fuera de ella.
- **Qué queda fuera:** lo que no se mira, y que lo que aparezca fuera de la lista va a un issue y no a otra vuelta.
- **Suite:** `ninguna`, `afectados` o `completa`, y qué la reemplaza si no es completa.
- **Excepción al nivel:** `ninguna`, o el motivo escrito de pedir más control que el del nivel.
- **Ejecución:** Hilo: <modelo y esfuerzo>; archivos permitidos: <rutas>; reparto:
  | Parte | Quién | Modelo | Cómo se comprueba |
  |---|---|---|---|
  | <qué se hace> | <script, sub-agente, mecanico o el hilo> | <modelo, o «No lleva» si es un script> | <comando, registro o muestra> |
- **Entrega:** un solo mensaje al terminar el lote, con qué trae; antes, sólo por un bloqueo o por algo que tenga que decidir quien encarga.
<!-- fin plantilla -->
