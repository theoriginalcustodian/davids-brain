---
name: project-show-ejemplo-clientes
description: "Show de ejemplo para clientes (E11 del plan autónomo): contenido pedido por David y fuentes de fixtures"
metadata:
  node_type: memory
  type: project
  originSessionId: 543f604c-32fd-49dc-94e8-ca072e92e06b
  modified: 2026-12-09T17:35:57.373Z
---

Última etapa del plan [[project-plan-autonomo-marcos-prerigging]] (pedido de David, 2026-12-08): un proyecto de
ejemplo aparte del show de prueba, para mostrar a clientes. Pre-rigging + dos círculos concéntricos de 3 motores con
vaivén opuesto + muchos cabezales móviles en los tramos, con secuencias de barridos, haces y gobos acordes al
movimiento; planos y reportes completos; y un **rider técnico para el venue** (sin información del lugar) con todo
lo necesario para montar y las referencias de seguridad.

- Cargarlo «bastante» de iluminación, con el peso real de cada cabezal y de todo lo instalado, respetando los
  máximos admisibles (revisar motores y puntos del techo; si no cumple, se ajusta el diseño).
- Fixtures: `data/gdtf/` y `grandma3/Fixtures/` (5 zips de tipos de MA3 que dejó David; sin versionar, no commitear).
  Inventario hecho el 2026-12-08: 567 tipos distintos, 256 cabezales móviles (128 con gobos), 230 archivos repetidos
  entre zips. El peso de esos XML (`PhysicalPropertiesData Weight`) lo cargó quien armó cada archivo: no es dato
  verificado y solo lo traen 112 de 256 cabezales → contrastar con la ficha del fabricante.

**Why:** material de venta; todo lo que sale hacia afuera lleva estado (calculado, supuesto, falta confirmar).
**How to apply:** no empezarlo antes de cerrar E10; detalle en la sección «Show de ejemplo (E11)» del plan.

**Librería en el show de MA3 (David, 2026-12-08):** el show nuevo de pruebas de grandMA3 se guarda como librería
de movimientos y diseños: todas las plantas (círculo, cuadrado de pantallas, círculos concéntricos, etc.) con sus
movimientos y su programación de luces ya cargados, para abrirlo y previsualizar directo. Las mismas plantas
quedan en el repositorio como diseños reutilizables. Va en las etapas E5 y E11 del plan.

**Criterio de David (2026-12-09):** el show de ejemplo es un **diseño genérico para probar las capacidades de la skill de diseño** ([[project_skill_diseno_iluminacion]]); los equipos NO tienen que ser del inventario de referencia: vale cualquier tipo de `grandma3/Fixtures/` (y `data/gdtf/`). No volver a plantear «equipos propios vs referencia» para este show.

**Estado (2026-12-09):** spec, rider (`docs/RIDER_VENUE.md`) y equipos en main (#68; el spec de main ES este show). MA3 bloqueado: hace falta un show propio (en «pruebas marcos inclinables» chocan FID y DMX) y `gma3_load_show` / `gma3_patch_remove` están en deny en settings.local.json; pasos para David en `docs/investigacion/2026-12-09_pendientes_david.md` §1. Plan de luces para el MCP: `grandma3/show_ejemplo_programacion.md` (#72, sin probar; Mini-B/Mini-B Spot sin GDTF se patchean a mano, no por el MVR). El MCP `gma3_patch_import_mvr` no importa los Truss (sin duplicados con el plan de estructura).

**Estado MA3 (2026-12-09 19:38):** el show «show ejemplo clientes» ya existe en onPC y se programa en la rama local
`design/show-ejemplo-ma3` (worktree wt-show, sin push). T4 cargado en dos pasadas (aros + BEAM/SPOT L/R/KEYE FR en la
SQ 104, cues 22-53); el 380IP se midió (cero 90°, sentido +1, commit 4173892 en `design/circulos-concentricos`).
Falta: que David vea la segunda pasada en el 3D, después T5 y el resto de los temas.

**Criterios de David (2026-12-09 20:15):** delegó la elección de gobos del Mini-B Spot (elegí GOD02B-003 campo de
puntos, DMX 31, y GOD02B-004 anillo de barras, DMX 40); ámbar del Mini-B Spot = Light Orange (DMX 52). Truss del
show en acabado negro y ambiente 3D en 18. Videos: corrida completa `Videos/2026-12-09 16-40-33.mp4` y clip de
30 s `Videos/2026-12-09 17-19-24.mp4`. Siguiente: T5 (SQ 105 «PICO»), después T1, T2, T3, T6 y presets base.

**Estado 2026-12-09 21:22:** show MA3 completo (T1-T6, busking página 1, especiales página 3, blackout 1.113, efectos
enlazados a speed masters), guardado 21:07. PR #85 mergeado en main (merge 4aa4acf), con tests verdes (714 passed).
Falta: probar LAMP ON BEAM con salida DMX real y el CTO del Mini-B. David pidió merge explícito de este PR.
