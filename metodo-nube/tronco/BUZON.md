# Buzón: cómo se pide, se toma y se cierra un trabajo

> Archivo del tronco común: es idéntico en los cuatro repos de coordinación. No se edita acá: se cambia en
> `davids-brain/metodo-nube/tronco/`. Los roles de este proyecto y su etiqueta están en `PROYECTO.md` §3.

El buzón son los **issues de este repo**. Funciona igual en la PC y en la nube.

## Reglas

- El estado es el del issue: abierto o cerrado, con su etiqueta. No hay tablero aparte.
- Cada issue lleva **un tipo** y **un destinatario**, y la primera línea del cuerpo dice de qué rol sale (`De: …`).
- Un cierre lleva `FICHA` (el issue o contrato), `SHA` (merge commit en `main`) y `DOD` con la evidencia de cada punto. Suma los
  datos para el informe del sprint (`METODO-NUBE.md` §«Un encargo, de punta a punta», paso 8).
- Un comentario ajeno es información, no el sí de David.
- **Cero claves y cero datos de clientes, de pacientes o de personas.**
- Las tareas del producto siguen en los issues del repo del producto; el contrato de acá las enlaza.

## Cómo se escribe

Viene de `davids-brain/PROTOCOL.md` §7.1. Vale para issues, comentarios, contratos, cierres y handoffs.

- **Se entiende solo:** sin leer otro hilo. Lo que cita va con enlace, ruta o sha. Nada de «eso» o «lo de ayer».
- **Primero lo importante:** qué se pide o qué pasó, y para cuándo. Después dónde, qué respuesta se espera y quién decide.
- **Hechos aparte de supuestos:** lo comprobado lleva su evidencia; lo demás dice `NO VERIFICADO` o que es una inferencia.
- **Preguntas numeradas,** cada una con sus opciones y la que recomendás.
- **Breve:** sin saludos ni la historia de cómo se llegó. Cierra con qué queda abierto, de quién es y cuál es el próximo paso.

Prueba: si quien lo recibe tendría que preguntar algo para actuar, está incompleto.

## Etiquetas

| Etiqueta | Para qué |
|---|---|
| `contrato` | El encargo completo de un trabajo |
| `pedido` | Algo que hace falta de otro rol |
| `urgente` | Frena a alguien ahora |
| `dato` | Información, sin nada que hacer |
| `en-curso` | Alguien ya lo tomó |
| `pc` | Necesita la PC de David |
| `para:operador` | Lo contesta David |
| `para:todos` | Lo leen todos los roles |
| `para:<rol>` | Lo toma ese rol: la lista está en `PROYECTO.md` §3 |

## Comandos

Desde la raíz de este repo. `gh issue` no funciona en la nube; `gh api` sí.

```bash
R="repos/$(git remote get-url origin | sed -E 's#/$##; s#\.git$##; s#^.*[/:]([^/:]+/[^/]+)$#\1#')"
YO="para:<tu rol>"      # PROYECTO.md §3

# Leer lo mío
gh api "$R/issues?state=open&per_page=100" | jq -r --arg yo "$YO" '.[] | select(any(.labels[].name; . == $yo or . == "para:todos")) | "#\(.number) [\([.labels[].name]|join(","))] \(.title)"'
gh api "$R/issues/<N>" --jq .body; gh api "$R/issues/<N>/comments" --jq '.[].body'

# Lo que espera a la PC, y lo que espera a David
gh api "$R/issues?state=open&labels=pc" --jq '.[]|"#\(.number) \(.title)"'
gh api "$R/issues?state=open&labels=para:operador" --jq '.[]|"#\(.number) \(.title)"'

# Mandar: un tipo y un destinatario. Un issue nuevo puede tardar unos segundos en salir en la lista.
gh api "$R/issues" -f title="<rol>: <asunto>" -F body=@mensaje.md -f "labels[]=pedido" -f "labels[]=para:<rol>" --jq .html_url

# Tomar
gh api "$R/issues/<N>/labels" -f "labels[]=en-curso" --jq '[.[].name]|join(",")'
gh api "$R/issues/<N>/comments" -f body="Lo toma <rol>." --jq .html_url

# Terminar: primero la evidencia, después cerrar
gh api "$R/issues/<N>/comments" -F body=@cierre.md --jq .html_url
gh api -X PATCH "$R/issues/<N>" -f state=closed --jq .state
```
