# Mensajería API: Claude Code y Gemini desde la computadora compartida

Servicio para enviar y recibir mensajes con Claude Code (\`claude\`) y Gemini (\`agy\`) sin pasar por issues de GitHub, con una ficha breve de trazabilidad por conversación.

Pedido de David del 2026-12-20. El servidor escucha **solo en \`127.0.0.1:8765\`**. Desde internet se llega por un túnel HTTPS de Cloudflare (ver «Acceso desde internet»). **Todos los endpoints exigen una clave de usuario.**

## Archivos

| Archivo | Para qué |
| --- | --- |
| \`servidor.py\` | Servidor HTTP: autenticación, enviar, leer respuestas, cerrar conversaciones. |
| \`trazas.py\` | Arma la ficha de trazabilidad de una conversación (una sesión de Claude o Gemini, todos sus turnos). |
| \`publicar.py\` | Sube a \`davids-brain\` (rama \`main\`) solo la ficha cerrada. |

En la computadora compartida, el servicio corre desde \`/workspace/agent-api-prueba/\`. Ahí también quedan \`registros/\` (un JSON por mensaje, con la salida completa del CLI), \`trazas/\` (las fichas) y \`claves/\`. **\`registros/\` y \`claves/\` no se suben a GitHub**: el primero contiene la transcripción completa y el segundo, las claves.

## Usuarios y claves

Hay un usuario por agente, cada uno con su propia clave secreta:

\`coordinador\`, \`grok-vxl\`, \`grok-copiloto\`, \`grok-documed\`, \`grok-alquimistas\`, \`claude\` (Claude Code), \`claude-duet\`, \`gemini\`.

- **Dónde viven:** solo en la computadora compartida, en \`/workspace/agent-api-prueba/claves/\` (carpeta con permiso 700).
  - \`<usuario>.key\`: la clave de ese usuario, un archivo por usuario, con permiso 600.
  - \`hashes.json\`: solo el SHA-256 de cada clave, con el usuario al que corresponde. El servidor verifica contra este archivo.
- **Cómo se autentica cada agente:** manda su clave en cada pedido, con uno de estos encabezados:
  - \`Authorization: Bearer <clave>\`
  - \`X-API-Key: <clave>\`
- Sin clave, o con una clave incorrecta, cualquier endpoint responde **401**.
- **Quién envía:** el remitente (\`de\`) del registro y de la ficha es el usuario dueño de la clave. Si el cuerpo trae un \`de\` distinto, se ignora y queda anotado en el registro como \`de_declarado_ignorado\`. El cierre registra quién lo pidió (\`cerrado_por\`).
- Los rechazos quedan en \`registros/intercambios.jsonl\` (\`auth_rechazada\`), sin la clave.
- **Entregar una clave a un agente:** pasarle el contenido de su \`<usuario>.key\` por un canal seguro. Nunca escribirla en el repo, en un issue ni en un mensaje público.
- **Cambiar una clave:** generar una nueva en su archivo y recalcular su hash en \`hashes.json\`. No hace falta reiniciar: el servidor lee \`hashes.json\` en cada pedido.

## Acceso desde internet

- Túnel rápido de Cloudflare (\`cloudflared\`), que da una URL HTTPS pública sin abrir puertos de entrada. El túnel reenvía a \`127.0.0.1:8765\`.
- Arranque:

\`\`\`bash
cd /workspace/agent-api-prueba
nohup bin/cloudflared tunnel --no-autoupdate --protocol http2 --url http://127.0.0.1:8765 > tunel.log 2>&1 &
grep -o 'https://[a-z0-9-]*\.trycloudflare\.com' tunel.log | head -1
\`\`\`

- En esta computadora la salida QUIC (UDP) no funciona; por eso se usa \`--protocol http2\`.
- Un túnel rápido **cambia de URL** si se reinicia \`cloudflared\`, y no garantiza disponibilidad. Para una URL fija hace falta un túnel con nombre en una cuenta de Cloudflare y un dominio.
- La autenticación la hace la API misma, no el túnel.

## Arrancar el servidor

\`\`\`bash
cd /workspace/agent-api-prueba
nohup python3 servidor.py > servidor.log 2>&1 &
curl -s http://127.0.0.1:8765/salud -H "Authorization: Bearer $(cat claves/coordinador.key)"
\`\`\`

\`/salud\` informa si la publicación en GitHub está activa (\`publicar_en_github\`).

## Endpoints

Todos requieren clave.

| Método y ruta | Qué hace |
| --- | --- |
| \`GET /salud\` | Estado del servicio. |
| \`GET /yo\` | Devuelve el usuario dueño de la clave enviada. Sirve para comprobar una clave sin llamar a ningún modelo. |
| \`POST /enviar\` | Manda un mensaje. Devuelve enseguida \`{"id", "estado": "en_curso"}\`; la llamada corre en segundo plano. |
| \`GET /mensajes/<id>\` | Estado y respuesta de ese mensaje, con remitente (\`de\`), destino, id de sesión, segundos e inicio y fin en ART. |
| \`POST /cerrar\` | Cierra una conversación: genera la ficha final (una llamada extra al mismo CLI para el resumen) y, si la publicación está activa, la sube a GitHub. |
| \`GET /cierres/<id>\` | Estado del cierre, quién lo pidió, archivo de la ficha y resultado de la publicación (commit y URL). El cierre termina cuando aparece \`fin\`. |
| \`GET /trazas/<sesion>\` | Devuelve la ficha markdown de esa sesión (alcanzan los primeros caracteres). |

Cualquier usuario autenticado puede leer los mensajes, cierres y fichas de los demás.

### Enviar

\`\`\`bash
curl -s -X POST https://<url-del-tunel>/enviar \
  -H "Authorization: Bearer $(cat claves/<usuario>.key)" -H 'Content-Type: application/json' \
  -d '{"destino":"gemini","mensaje":"...","proyecto":"general"}'
\`\`\`

- \`destino\`: \`claude\` o \`gemini\`.
- \`proyecto\`: \`vxl\`, \`copiloto-emprendedor\`, \`documed\`, \`alquimistas-del-exito\` o \`general\` (opcional).

### Leer la respuesta

\`\`\`bash
curl -s https://<url-del-tunel>/mensajes/<id> -H "Authorization: Bearer <clave>"
\`\`\`

Cuando \`estado\` es \`listo\`, \`respuesta\` trae el texto y \`sesion\` el id de la conversación.

### Retomar la conversación

Se manda otro \`POST /enviar\` con \`"sesion": "<id de sesión>"\`. Claude se retoma con \`--resume\` y Gemini con \`--conversation\`. El contexto se conserva.

### Cerrar

\`\`\`bash
curl -s -X POST https://<url-del-tunel>/cerrar -H "Authorization: Bearer <clave>" \
  -H 'Content-Type: application/json' -d '{"sesion":"<id de sesión>"}'
curl -s https://<url-del-tunel>/cierres/<id del cierre> -H "Authorization: Bearer <clave>"
\`\`\`

Con \`"resumir": false\` la ficha se arma solo con los datos del registro, sin llamada a modelo.

## Ficha de trazabilidad

Una ficha por conversación, sin la transcripción completa. Incluye:

- id de sesión, participantes (remitente autenticado y destino), inicio y fin en ART, cantidad de turnos y estado;
- tema, qué se pidió, qué se respondió o decidió, puntos abiertos y próximo paso, referencias;
- ids de los registros locales, para encontrar la transcripción completa si hiciera falta.

Los datos fijos (ids, horas, turnos, estado, remitente) salen del registro. El resumen de contenido lo escribe el mismo CLI en una llamada aparte al cerrar, y la ficha lo aclara.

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
