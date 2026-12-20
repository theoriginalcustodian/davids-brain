---
name: project-plataforma-clientes
description: "Decisiones del 2026-12-18 — onboarding y diseño automatizados con agentes; «Asistente con IA» (declarado); chat web + email; plataforma con usuarios, formularios por show y carpeta de entregas"
metadata:
  node_type: memory
  type: project
  originSessionId: 9a0bb897-eeb2-4827-8313-cfd2d3344ffd
  modified: 2026-12-18T23:32:44.163Z
---

Decisiones de David del 2026-12-18 (cambian las del 2026-12-17 sobre Google Forms y el Drive):

- **Objetivo:** automatizar el onboarding y el diseño de punta a punta. Un agente acompaña al cliente en los primeros pasos del diseño; otro agente diseña el show a partir del brief. VXL solo revisa y pone su criterio.
- **El asistente se presenta como «Asistente con IA»** (sin «virtual»; decidido el 2026-12-18). David primero quería no decirlo; se le planteó el art. 50 del AI Act de la UE y el riesgo de confianza, y aceptó presentarlo como IA.
- **El lenguaje se adapta al perfil:** técnico (DMX, potencia, puntos) o artista/productor (momentos, emociones, referencias).
- **Canales:** chat en la web y email. WhatsApp queda para el futuro: issue #146.
- **El formulario se queda, pero en la web propia.** Google Forms ya no va.
- **Plataforma propia con registro de usuario**, que se construye de a poco:
  - formularios por show dentro de la web, con el perfil del cliente ya conocido;
  - una carpeta por usuario con los archivos terminados, que además se mandan por email.

**Captación (decidido el 2026-12-18):** el concepto se regala para captar clientes y el asistente también vende, como consejero, no como vendedor: ofrece variantes atadas a lo que el cliente quiere, respeta el no y no inventa necesidades.
- Una generación gratis = documento de concepto + planta simple. Cupo: 3 por usuario y por mes.
- Los gratis van siempre con la marca (nunca marca blanca). Se descargan como imagen aplanada (JPG de la hoja entera) con marca de agua; el visor web también lleva marca de agua y el rótulo con logo y datos.
- Propuesta en análisis: además, metadatos y una marca de agua invisible con el id del usuario. La leyenda oculta para IA se desaconsejó.

**Formulario y vistas previas (decidido el 2026-12-18):**
- El formulario web es dinámico y en tiempo real: casillas y opciones cerradas donde se pueda, y se adapta a cada respuesta (p. ej. marcar marca blanca cambia lo que sigue).
- Al terminarlo, el agente recibe todo, le muestra al cliente un resumen para corregir y arranca el diseño.
- De lo pago se muestra una vista previa parcial para que vea lo que obtiene si contrata: unos 10 renglones de patch, 10 etiquetas, resumen de rigging con las cargas en blanco, etc.
- Fotos del lugar (pedido de David, 2026-12-18): el cliente las sube y el agente las pide si faltan. Lo que se estima de ellas es `supuesto`, nunca medida de rigging. Campo 0.14 en el PR #154; prompts de la prueba en el PR #153.
- Talles: cupo 3 S + 1 M = 4 por mes (confirmado por David). Las pantallas LED no son servicio ni dimensión del talle: el video es un rubro aparte, a futuro (PR #156). 0.7 y 2.5 siguen como dato del lugar, pendiente de que David lo confirme.
- ADR-017 aceptado (2026-12-18). Imagen conceptual con IA desde el 3D: prueba en el issue #155.
- **Modelos (David, 2026-12-18):** el VPS corre los agentes y llama a los modelos por API, sin GPU propia.
  - Asistente: se comparan Haiku 5.5 y Sonnet 5.5 (API de Anthropic directa) con DeepSeek V4.1 Flash (vía OpenRouter).
  - Agente de diseño: Kimi K3.1 Pro y DeepSeek V4.1 Flash.
  - **Elegidos (David, 2026-12-18; PR #163, `config/agentes.json` y ADR-017):** asistente Sonnet 5.5, diseño DeepSeek V4.1 Flash e imagen GPT Image 2.6 por la API de OpenAI directa (tercer proveedor, decidido así). #155 cerrado.
  - Evidencia: `docs/investigacion/2026-12-18_modelos_llm_e_imagen.md`.
- **Alcance de esta etapa:** solo el diseño del show completo. La construcción en MA es otra etapa (después son scripts). En el VPS no hay onPC (no corre en Linux): la imagen base es el SVG desde el spec (#155).
- **Topes de costo (David, 2026-12-18; `config/agentes.json`, PR #158):**
  - 30 turnos del cliente por show;
  - 1 ajuste por propuesta gratis;
  - corte duro de US$5 por usuario y por mes, medido con el costo real;
  - 2 imágenes por propuesta (confirmado el 2026-12-18).
- **Pantallas:** no se diseñan, pero se preguntan (0.7 y 2.5) porque cambian la luz. El asistente explica por qué con `integracion.md`.
- **Piloto e2e corrido (2026-12-18, PR #159, US$1,83):** formulario → asistente → diseño → vista 3D (`scripts/vista_ia.py`) → imagen. La serie de 63 corridas (`spikes/asistente_ia/PLAN.md`) queda en pausa.

**MVP (David, 2026-12-18): issue #165.**
- Alcance: del onboarding a la propuesta con 2 imágenes 3D con IA y las vistas previas recortadas de cada entregable.
- Los precios quedan a definir: la infraestructura deja los puntos de venta listos, con el precio en null.
- Etapas M0–M4. M0 es el ADR de la plataforma más la prueba de la guía (#164).

**Why:** cero trabajo manual en el ingreso y el diseño; la atención personalizada sale del agente, no de un formulario frío.

**How to apply:**
- La plantilla `plantillas/onboarding_cliente.json` sigue siendo la lista de lo que hay que saber. El chat y los formularios son interfaces sobre ella.
- Los gates del operador no cambian: cotización, contrato, factura, entrega final y excepciones.
- La arquitectura de la plataforma es una decisión MAYOR: va con Plan v1 + v2 y ADR antes de construir.

Ver [[project-servicios-remotos]] y [[project-marca-vxl]].
