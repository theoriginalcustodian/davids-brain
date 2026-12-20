---
name: project-disenador-guia-cliente
description: "Criterio de David — el agente de diseño también guía al cliente hacia un diseño de calidad y personalizado; issue #164"
metadata:
  node_type: memory
  type: project
  originSessionId: 9a0bb897-eeb2-4827-8313-cfd2d3344ffd
  modified: 2026-12-18T23:59:04.395Z
---

David (2026-12-18): la función del agente de diseño también es guiar al usuario para construir un diseño de calidad,
personalizado a cada caso. No alcanza con diseñar solo a partir del brief: conversa con el cliente como un diseñador
senior. Pregunta lo artístico, propone direcciones con su porqué y lo lleva hacia lo que funciona sin imponer.

**Why:** en el piloto e2e el diseñador trabajó sin hablar con el cliente, y el asistente solo relevó datos.

**How to apply:**
- Se tiene en cuenta en el ADR de la plataforma.
- Decidido por David (2026-12-18, #164):
  - una sola conversación con dos modos (relevamiento → dirección artística), con el modelo de diseño detrás;
  - en lo gratis, 2 o 3 direcciones para elegir; la co-creación a fondo va en lo pago;
  - antes de fijar el modelo de la guía, se prueba DeepSeek contra Sonnet.
- Hay que corregir el ADR-017, que dice que el diseñador nunca habla con el cliente.
- **Decidido por David el 2026-12-19: DeepSeek guía al cliente** (prueba A-T1a, PR #175: parejo con Sonnet, US$0,03-0,05 por charla contra 0,65-0,80).
- Relacionado: [[project-plataforma-clientes]], [[project-foco-por-momento]].
