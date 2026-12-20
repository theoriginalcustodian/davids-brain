---
name: project-foco-por-momento
description: "Criterio de David — cada momento del show define foco, qué se esconde y qué atracción o distracción se genera; issue #160"
metadata:
  node_type: memory
  type: project
  originSessionId: 9a0bb897-eeb2-4827-8313-cfd2d3344ffd
  modified: 2026-12-18T23:11:18.474Z
---

David (2026-12-18): en cada momento de cada show, ambiente o evento hay que decidir dónde va la mirada del público, qué
se resalta, qué se esconde y qué atracción o distracción se genera. Es lo que hace que lo artístico sea coherente con lo
técnico y con lo particular de cada show.

**Why:** el piloto e2e (#159) pidió solo la figura del momento clave. La skill `diseno-iluminacion` lo trata en reglas
sueltas, y ni la plantilla del documento ni el onboarding lo piden.

**How to apply:**
- Hecho y cerrado el 2026-12-18 (#160): skill y onboarding (PR #161, preguntas 3.10 `foco` y 3.11 `a_esconder`) y vista e imagen (PR #162).
- Probado con una corrida de US$0,14 que salió coherente.
- Todo diseño de un agente o de la skill lleva un mapa de foco por momento.
- El plan por capas está en el issue #160: skill, plantilla, onboarding y diseñador/vista.
- Relacionado: [[project-plataforma-clientes]], [[project-skill-diseno-iluminacion]].
