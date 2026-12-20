# Mensajería API: Claude Code y Gemini desde la computadora compartida

Servicio local mínimo para enviar y recibir mensajes con Claude Code (\`claude\`) y Gemini (\`agy\`) sin pasar por issues de GitHub, con una ficha breve de trazabilidad por conversación.

Pedido de David del 2026-12-20. Escucha **solo en \`127.0.0.1:8765\`**: no queda expuesto a internet.

## Archivos

| Archivo | Para qué |
| --- | --- |
| \`servidor.py\` | Servidor HTTP local: enviar, leer respuestas, cerrar conversaciones. |
| \`trazas.py\` | Arma la ficha de trazabilidad de una conversación (una sesión de Claude o Gemini, todos sus turnos). |
| \`publicar.py\` | Sube a \`davids-brain\` (rama \`main\`) solo la ficha cerrada. |

En la computadora compartida, el servicio corre desde \`/workspace/agent-api-prueba/\`. Ahí también quedan \`registros/\` (un JSON por mensaje, con la salida completa del CLI) y \`trazas/\` (las fichas). **\`registros/\` no se sube a GitHub**: contiene la transcripción completa.

## Arrancar

\`\`\`bash
cd /workspace/agent-api-prueba
nohup python3 servidor.py > servidor.log 2>&1 &
curl -s http://127.0.0.1:8765/salud
\`\`\`

\`/salud\` informa si la publicación en GitHub está activa (\`publicar_en_github\`).

## Endpoints

| Método y ruta | Qué hace |
| --- | --- |
| \`GET /salud\` | Estado del servicio. |
| \`POST /enviar\` | Manda un mensaje. Devuelve enseguida \`{"id", "estado": "en_curso"}\`; la llamada corre en segundo plano. |
| \`GET /mensajes/<id>\` | Estado y respuesta de ese mensaje, con el id de sesión, segundos e inicio y fin en ART. |
| \`POST /cerrar\` | Cierra una conversación: genera la ficha final (una llamada extra al mismo CLI para el resumen) y, si la publicación está activa, la sube a GitHub. |
| \`GET /cierres/<id>\` | Estado del cierre, archivo de la ficha y resultado de la publicación (commit y URL). |
| \`GET /trazas/<sesion>\` | Devuelve la ficha markdown de esa sesión (alcanzan los primeros caracteres). |

### Enviar

\`\`\`bash
curl -s -X POST http://127.0.0.1:8765/enviar -H 'Content-Type: application/json' \
  -d '{"destino":"gemini","mensaje":"...","de":"coordinador","proyecto":"general"}'
\`\`\`

- \`destino\`: \`claude\` o \`gemini\`.
- \`de\`: quién envía (opcional; por defecto, el coordinador).
- \`proyecto\`: \`vxl\`, \`copiloto-emprendedor\`, \`documed\`, \`alquimistas-del-exito\` o \`general\` (opcional).

### Leer la respuesta

\`\`\`bash
curl -s http://127.0.0.1:8765/mensajes/<id>
\`\`\`

Cuando \`estado\` es \`listo\`, \`respuesta\` trae el texto y \`sesion\` el id de la conversación.

### Retomar la conversación

Se manda otro \`POST /enviar\` con \`"sesion": "<id de sesión>"\`. Claude se retoma con \`--resume\` y Gemini con \`--conversation\`. El contexto se conserva.

### Cerrar

\`\`\`bash
curl -s -X POST http://127.0.0.1:8765/cerrar -H 'Content-Type: application/json' -d '{"sesion":"<id de sesión>"}'
curl -s http://127.0.0.1:8765/cierres/<id del cierre>
\`\`\`

Con \`"resumir": false\` la ficha se arma solo con los datos del registro, sin llamada a modelo.

## Ficha de trazabilidad

Una ficha por conversación, sin la transcripción completa. Incluye:

- id de sesión, participantes, inicio y fin en ART, cantidad de turnos y estado;
- tema, qué se pidió, qué se respondió o decidió, puntos abiertos y próximo paso, referencias;
- ids de los registros locales, para encontrar la transcripción completa si hiciera falta.

Los datos fijos (ids, horas, turnos, estado) salen del registro. El resumen de contenido lo escribe el mismo CLI en una llamada aparte al cerrar, y la ficha lo aclara.

Durante la conversación, cada turno actualiza una ficha preliminar local, sin llamada a modelo.

## Dónde se publican las fichas

- Conversaciones generales: \`conversaciones/<AAAA-MM>/<archivo>.md\`.
- Conversaciones de un proyecto: \`projects/<proyecto>/conversaciones/<AAAA-MM>/<archivo>.md\`.
- Nombre: \`AAAA-MM-DD-HHMM-<claude|gemini>-<8 primeros caracteres de la sesión>.md\`, con la hora ART de inicio.

## Publicación automática

- Se activa creando el archivo \`PUBLICAR_ACTIVO\` en la carpeta del servicio y se desactiva borrándolo.
- Al cerrar una conversación, \`publicar.py\` copia solo la ficha al clon \`repo-davids-brain/\`, hace \`git pull --rebase origin main\`, commit y push a \`main\`.
- No pisa un archivo existente de otra sesión. Si la misma conversación se vuelve a cerrar, actualiza su propia ficha.
- No publica si la ficha parece contener un secreto, ni si el clon tiene cambios sin commit.
- Si el push falla, el cierre igual queda \`listo\` y \`GET /cierres/<id>\` muestra el error en \`publicacion\`.

## Privacidad

No mandar por esta vía claves, datos de clientes ni datos de pacientes (DocuMed, Ley 25.326): las fichas se publican en GitHub.
