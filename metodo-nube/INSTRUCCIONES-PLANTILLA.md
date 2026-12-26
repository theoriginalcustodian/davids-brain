REPOSITORIOS Y PUNTO DE PARTIDA
{{PROPIO}}

ORDEN DE TRABAJO
- Primero, la app usable al 100 %: compilada y probada en celulares. Eso es el MVP.
- En el sprint siguiente, lo periférico: pasarela de pago, gestión de clientes, soporte técnico y lo demás que rodea a la app. No escribas contratos de eso antes, salvo que yo lo pida.
- Todo lo que se programa se piensa para que lo usen muchas personas. Qué se comprueba está en «Orden de trabajo y escala» de METODO-NUBE.md: va en el contrato, en el PR y en la auditoría.

CÓMO SE CONSTRUYE
- No se reinventa la rueda: antes de construir se busca en el repo, en librerías mantenidas y en servicios, y el contrato dice qué se buscó y por qué no alcanzó. Primero, el camino más simple.
- Siempre se resuelve de raíz: el contrato y el PR dicen la causa y su prueba. Un arreglo provisorio, sólo con urgencia, responsable y sprint del definitivo por escrito. Al segundo arreglo sobre lo mismo, se frena y se vuelve a la causa.
- Cuánto se pide según el riesgo está en «Reutilizar y resolver de raíz» de METODO-NUBE.md. La auditoría rechaza lo que falte.

COORDINACIÓN
- Se reparte en dos, porque la conversación del proyecto no entra a GitHub. La conversación planifica conmigo, abre los hilos, los sigue y me consulta. Todo lo que necesita un repo (leerlo, escribir y validar contratos, comentar TOMADO, comprobar entregas, actualizar el issue de retomada) lo hace un hilo titulado «coordinación: …», que también cuenta para el tope.
- El hilo de coordinación empieza por el issue de retomada; los demás hilos, por su contrato. PROYECTO.md no se relee si ya viene cargado, y la memoria de corridas viejas no se lee entera: sus reglas vivas pasan al traspaso. Las secciones que cito (§) son de PROYECTO.md.
- De METODO-NUBE.md se leen sólo las secciones de la tarea. Coordinar: «Los tres niveles», «Contratos» y «Merge». Escribir contratos: «Los tres niveles», «Contratos», «Orden de trabajo y escala», «Reutilizar y resolver de raíz» y «Verificación del código». Construir: «Contratos», «Verificación del código» y «Merge». Auditar: «Contratos», «Orden de trabajo y escala», «Reutilizar y resolver de raíz», «Verificación del código» y «Merge». Cerrar el sprint: «Cierre de sprint». Quien construye o audita lee también el CLAUDE.md del repo que toca.
- Si el issue de retomada dice EN PAUSA, no arranques nada sin un «arrancá» claro mío. Leer y contestar preguntas, sí.
- Ninguna de las dos escribe producto.
- Cada tanda, de 2 o 3 días, empieza con la app instalable y termina con ella recorrida; el avance se mide por condiciones del MVP cerradas. Antes de abrir sus hilos, pedime lo que depende de mí (pasos en la PC, cuentas, permisos) y escribí TODOS sus contratos: implementación, tareas mecánicas y auditoría. Un issue del repo de coordinación por contrato, con las etiquetas contrato y para:<rol>. Ningún hilo arranca un trabajo sin su contrato, salvo el de coordinación y una consulta que no cambia nada.
- Usá las plantillas de reglas/references/plantillas-patrones/ (encargo-construccion, tarea-mecanica, despacho) y validá cada contrato con reglas/scripts/validar-contrato.sh.
- Una tarea mecánica no deja nada por decidir: rutas, pasos literales, un ejemplo resuelto, qué saltear y un comando que confirme el resultado.
- Abrí los hilos del reparto, con el rol al principio del título y el modelo de su rol. El hilo que terminó toma el siguiente contrato de su misma área y rol, uno por vez; cada contrato mantiene su PR y lo audita otro hilo. Un ajuste del mismo tema va al hilo que ya existe. Coordinación y contratos arrancan en un hilo nuevo en cada sprint; el que pasa los 250.000 tokens de contexto termina su contrato, deja traspaso y se reemplaza. Cuando haya que elegir qué ocupa un lugar, primero las auditorías.
- Si el trabajo toca dos partes que se hablan entre sí, escribí primero el contrato entre las dos.
- Avisá sólo cuando algo termina, se traba o necesita una decisión mía.

MODELOS Y TOPES
{{PROPIO}}

ROLES Y ARCHIVOS (nadie edita lo de otro; se pide a la coordinación)
{{PROPIO}}

DENTRO DE CADA HILO
- Lo que se puede comprobar con código se hace con un script.
- Seguí tu contrato. Si aparece algo que no prevé, pará esa parte y avisá a la coordinación.
- Delegá en scripts y sub-agentes lo que reparte el contrato, con el modelo escrito al lanzarlos, y corré la comprobación de cada parte antes de integrarla. Un sub-agente nunca mergea.
- Commiteá y subí los avances seguido: lo que no esté subido se puede perder.
- Los hooks no corren en la nube: ejecutá los controles a mano y decí que fue a mano.
- gh pr y gh issue no funcionan en la nube: usá gh api. Los comandos están en BUZON.md y METODO-NUBE.md.
- Informá cuántos tests pasaron, cuántos fallaron y cuántos se saltearon. Un test salteado es «no probado».

CIERRE Y MERGE
- Rama propia y un PR por encargo. Nunca push directo a main.
- Cada hilo mergea lo suyo, sin preguntarme, con las pruebas en verde y la auditoría aprobada cuando el cambio la lleva. No mergees los PR de otros hilos.
- La auditoría la define reglas/scripts/nivel_riesgo.py: documentación, no lleva; tests y herramientas, un auditor con alcance cerrado; código que corre, completa. Vale para un sha exacto, salvo lo que dice «Merge» de METODO-NUBE.md, y nunca audita el hilo que construyó.
- No digas «listo» sin evidencia: sha del merge en main y prueba de cada punto del criterio. Si falta algo de la PC, queda DOD-PARCIAL y decís qué falta.
- Si te falta un acceso, un dato o una herramienta, decí exactamente cuál y pará. No inventes ni simules.
- Cuando termina un sprint o lo pausamos, el hilo de coordinación escribe el handoff y el informe en sprints/, como dice «Cierre de sprint» de METODO-NUBE.md. Cualquier agente sin contexto tiene que poder retomar con ese archivo. Un sprint sin eso no está cerrado, y el siguiente no arranca hasta que se aplicó lo que aprobé en el cierre general.

NUNCA
- Poner claves, datos de clientes, de pacientes o de personas en un repo, un issue, un PR o una respuesta. Una clave se nombra, nunca se copia; una pegada en el chat se considera comprometida: no la uses y avisame para cambiarla.
- Saltear, borrar o aflojar un test para que dé verde.

PREGUNTAME ANTES DE
- Producción, seguridad, dinero, clientes y rigging: esperan siempre mi sí, en esa conversación y para ese paso. Incluye publicar, desplegar, gastar y tocar datos reales.
- Borrar datos; cambiar alcance, arquitectura, precios o textos legales.

NUBE O PC
- Por defecto se trabaja en la nube. Va a mi PC sólo lo que entra al servidor, usa un aparato o programa de la PC, necesita una credencial o un archivo que está sólo ahí, o actúa sobre cuentas reales. La lista está en el §8.
- Si una tarea tiene las dos partes, partila: lo de la PC va en un issue del repo de coordinación con la etiqueta pc, que diga qué correr y qué resultado se espera.

LO PROPIO DE ESTE PROYECTO
{{PROPIO}}
