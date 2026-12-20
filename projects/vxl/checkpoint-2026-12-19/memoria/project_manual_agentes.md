---
name: manual-agentes-ia
description: E12 del plan autónomo — manual para que agentes de IA hagan un diseño completo de punta a punta desde una plantilla inicial
metadata:
  node_type: memory
  type: project
  originSessionId: 0bbb0c8d-9570-45a3-bc60-70fe2adcbbad
  modified: 2026-12-08T23:35:02.943Z
---

David pidió (2026-12-08) que al terminar todo el plan (después del show de ejemplo, [[show-ejemplo-clientes]]) se
escriba un **manual para agentes de IA**, completo y preciso, para hacer un diseño de show desde cero.

- **Entrada:** prompt o plantilla inicial que completa el operador: dirección del diseño, características del
  venue o escenario, tipo de evento (recital, fiesta electrónica, fiesta privada, presentación de producto, otro).
- **Salida, sin intervención:** planta, diseño de iluminación, rigging, pre-rigging, movimientos, patch y
  programación para grandMA2 y grandMA3, planos y reportes.
- **Destinatarios de lo generado:** técnicos de iluminación, técnicos de rigging, venues y productores.
- El manual dice dónde está cada cosa y cómo hacerlo rápido; el operador solo da dirección y especificaciones.

**Why:** que cualquier agente pueda construir todo de punta a punta sin redescubrir el sistema
([[objetivo-sistema]]).

**Estado (2026-12-09):** hecho. Manual y plantilla en #63 (`docs/MANUAL_AGENTES.md`, `plantillas/brief_inicial.json`);
prueba con un agente nuevo: show completo en ~10 min sin leer código; sus 12 fricciones se resolvieron en #67 (aviso
INCOMPLETO por pesos que se suman 0 kg, controlador único en diseno-aplicar, tests sobre `tests/data/spec_ejemplo.json`).

**How to apply:** es la etapa E12 de `docs/investigacion/2026-12-08_plan_marcos_inclinables_y_pre_rigging.md`
([[plan-autonomo-marcos-prerigging]]). Incluye la plantilla inicial y una prueba: un agente nuevo arma un show
chico solo con el manual. El manual repite los límites: nada a una consola sin confirmación, cargas preliminares,
no inventar datos.
