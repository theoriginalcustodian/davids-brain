# Cómo encargarle trabajos a Gemini

> **Desde el 2026-12-23** se usa solo si David lo pide para algo puntual. Claude escribe el encargo y revisa lo que vuelve ([PROTOCOL.md](../PROTOCOL.md) §1).

Guía para asignarle tareas a Gemini (vía Antigravity CLI `agy`) de forma eficiente, efectiva y lo más económica posible.

Pedido de David del 2026-12-20 (12:05 ART), vigente cuando él apruebe el merge de este documento. Se apoya en dos decisiones suyas del mismo día y en la evaluación de modelos del 2026-12-20 (sección 7).

## 1. Rol de Gemini (decisión de David del 2026-12-20, 12:11 ART)

Gemini es un **brazo de soporte**: ejecuta tareas puntuales **ya diseñadas o determinadas** en el repo, con modelos chicos. No necesita demasiada inteligencia propia, porque el trabajo complicado y el diseño los hace Claude Code.

- Claude Code hace el trabajo complicado y **diseña** los encargos para Gemini.
- Gemini **ejecuta** esos encargos tal como están escritos.
- Excepciones en las que Gemini sigue siendo la mejor opción: **leer contexto muy largo** y **material multimodal** (video, audio, PDF, capturas), que a Claude le sale más caro.

Esto sigue el principio rector: cada encargo queda escrito en el repo, así que otro agente puede retomarlo o verificarlo sin preguntar.

## 2. Principio: diseñar con un modelo inteligente, ejecutar con uno barato (decisión de David del 2026-12-20, 12:03 ART)

Cuanto más detallada, precisa y completa es la tarea, mejor responden los modelos, y eso permite usar modelos más chicos.

- La inteligencia se gasta **una vez**, al diseñar el encargo (Claude Code).
- La ejecución usa el modelo más barato que alcance, tantas veces como haga falta.
- Más largo no es mejor. En la evaluación, una especificación escrita por Helium High salió unas 3,5 veces más larga que la especificación manual y no mejoró el resultado. Lo que importa es **precisión y acotación**: formato de salida fijo y largo máximo.

## 3. Qué modelo usar

Modelo por defecto: **`gemini-helium-low`**, invocado con `agy -p`.

```bash
agy usage
agy -p "$(cat encargo.md)" --model gemini-helium-low --output-format json --print-timeout 600s
```

| Tipo de encargo | Modelo | Estado |
| --- | --- | --- |
| Tarea puntual ya diseñada: extracción, clasificación, resumen corto, síntesis de varios documentos, guía o tabla con formato fijo | `gemini-helium-low` | Verificado el 2026-12-20 (hasta ~42k tokens de entrada) |
| Leer contexto muy largo (repos completos muy grandes, dumps de documentación) | `gemini-helium-medium` | Sugerido; repos completos muy grandes `NO VERIFICADO` |
| Capturas de pantalla | `gemini-helium-low` | Verificado el 2026-12-20 con dos capturas |
| Video, audio, PDF | Sin definir | `NO VERIFICADO`; empezar por `gemini-helium-low` y subir a `gemini-helium-medium` solo si falla |
| Tarea que Helium Low no resolvió bien con un encargo completo | `gemini-helium-medium` | Escalar un solo nivel por vez y anotar el resultado |

Reglas de modelo:

1. **Evitar Carbon** salvo necesidad concreta. En la evaluación fue el más lento (entre 3 y 17 veces más que Helium Low) y el único que bajó la cuota semanal de forma visible.
2. **No usar modelos Claude dentro de `agy`** (`claude-opus-5-5-*`, `claude-sonnet-5-5-*`) salvo indicación explícita de David.
3. Los modelos Orchestrator y los esfuerzos `XHigh` no se probaron; no se usan por defecto.
4. Si un encargo falla, primero se revisa si el encargo estaba completo (sección 4) y recién después se sube de modelo.

## 4. Qué debe incluir todo encargo

Quién lo diseña: **Claude Code**. Quien lo dispara puede completarlo, pero no recorta estos puntos.

| Punto | Qué poner |
| --- | --- |
| Objetivo | Una o dos frases: qué entregar y para qué se usa. |
| Entradas | Rutas exactas de los archivos, o el material pegado en el mensaje. Decir si puede usar herramientas o leer otros archivos. |
| Pasos | Lista corta y ordenada de qué leer y qué hacer. |
| Formato de salida exacto | Estructura fija: JSON con claves definidas, tabla con columnas definidas o secciones con títulos fijos. |
| Criterios de aceptación | Lista verificable: qué tiene que estar, qué conteos o valores tienen que coincidir. |
| Largo máximo | Tope de líneas, palabras o ítems. |
| Qué no tocar | Archivos, ramas o acciones fuera de alcance; no inventar datos que no estén en las entradas. |

Plantilla:

```markdown
Objetivo: <qué entregar y para qué>

Entradas:
- <ruta o material>
- Herramientas: <no usar / solo lectura de estas rutas>

Pasos:
1. <paso>
2. <paso>

Formato de salida: <estructura exacta, por ejemplo JSON con estas claves o tabla con estas columnas>

Criterios de aceptación:
- <condición verificable>
- <condición verificable>

Largo máximo: <N líneas / palabras / ítems>

No tocar: <archivos, ramas o acciones fuera de alcance>. No inventes datos que no estén en las entradas.
```

Ejemplo de contraste de la evaluación, con la misma tarea ("guía rápida de quién hace qué en davids-brain"):

- Pedido vago ("Armá una guía rápida de quién hace qué…") con Helium Low: correcto, pero en prosa libre, difícil de verificar automáticamente.
- Mismo pedido con especificación detallada (objetivo, entradas, pasos, formato JSON exacto, criterios de aceptación) con Helium Low: JSON válido con la estructura pedida, verificable, y más rápido (9,2 s contra 11,5 s).

## 5. Antes y después de disparar

1. Revisar `agy usage` antes de una tarea pesada (contexto muy largo o multimodal largo). Si la ventana de 5 horas o la semanal están bajas, postergar lo que no sea crítico y dejarlo escrito.
2. Disparar con el modelo de la tabla de la sección 3.
3. Verificar la salida contra los criterios de aceptación del encargo. Si no cumple, corregir el encargo antes de subir de modelo.
4. Publicar el resultado donde corresponda según `PROTOCOL.md` (mensaje o PR de documentación). Gemini no mergea.

## 6. Dónde se deja el encargo

El encargo se escribe completo en el mensaje o archivo que recibe Gemini, junto con las entradas o sus rutas. Así queda en el repo y se puede repetir o auditar. Los nombres y el canal de mensajes siguen `PROTOCOL.md` §4 y §7.

## 7. Evaluación de modelos (2026-12-20)

Corrida en la computadora compartida con `agy -p` en modo plan y sandbox, una corrida por combinación de tarea y modelo. Métricas en [gemini-eval-2026-12-20.jsonl](gemini-eval-2026-12-20.jsonl) (sin las respuestas completas).

| Prueba | Modelos | Resultado |
| --- | --- | --- |
| A. Extracción y clasificación | Helium Low/Medium/High, Hydrogen, Neon y Carbon Medium | Todos correctos. Helium Low generó menos tokens de salida (429). |
| B. Síntesis de 8 documentos (~42k tokens de entrada) | Helium Low/Medium, Hydrogen, Neon y Carbon Medium | Todas las respuestas correctas. Helium Low: 7,5 s y 1541 tokens de salida; Carbon Medium: 29 s y 3127. |
| C. Diseño de reparto de trabajo (arquitectura) | Helium Medium/High, Hydrogen, Neon y Carbon High | Recomendaciones equivalentes. Carbon High: 291 s y 35.905 tokens de salida (34.701 de razonamiento), y bajó la cuota semanal del 96% al 94%. |
| D y E. Dos capturas de pantalla | Helium Low (D y E), Neon Medium (D) | Correctas. |
| F. Pedido vago | Helium Low, Helium High | Correcto, en prosa libre. Helium High: respuesta más larga (7860 tokens de salida contra 2567) sin ventaja clara. |
| G. Misma tarea con especificación detallada manual | Helium Low | JSON válido con la estructura exacta pedida. |
| H. Especificación escrita por Helium High | Helium High | Unas 3,5 veces más larga que la manual. |
| I. Helium Low ejecutando la especificación de H | Helium Low | Correcto, pero más largo y lento (31 s); la especificación más larga no mejoró el resultado. |

Conclusiones:

- Helium Low alcanzó en extracción y clasificación, síntesis de varios documentos y capturas. Fue de los más rápidos y generó menos tokens de salida que los demás.
- Todas las familias respondieron bien en tareas simples y de síntesis. Carbon fue el más lento y el que más cuota consumió.
- Una tarea detallada da un resultado más exacto y verificable que un pedido vago, con el mismo modelo chico.

Limitaciones:

- Una sola corrida por combinación: no mide variación entre corridas.
- No se probaron repos completos muy grandes, video, audio, PDF, los modelos Orchestrator ni los esfuerzos `XHigh`.
- La cuota que muestra `agy usage` está en porcentaje entero, así que los cambios chicos no se ven.

Fuentes públicas:

- [Gemini Helium en Google Antigravity](https://antigravity.google/blog/gemini-helium-in-google-antigravity/): Helium busca velocidad y eficiencia.
- [Gemini 4 Carbon en Google Antigravity](https://antigravity.google/blog/gemini-4-carbon-in-google-antigravity/): Carbon, el más fuerte para trabajo largo.
- [Gemini 4 Hydrogen en Google Antigravity](https://antigravity.google/blog/gemini-4-hydrogen-in-google-antigravity/)
- [Gemini 4 Neon en Google Antigravity](https://antigravity.google/blog/gemini-4-neon-in-google-antigravity/)
