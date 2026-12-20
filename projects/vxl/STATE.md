# Estado: VXL

> **Derivado.** La cola de VXL es [vxl-lighting#200](https://github.com/theoriginalcustodian/vxl-lighting/issues/200), sección 6 (PROTOCOL §15). Si este archivo no coincide con #200, vale #200.

- Proyecto: VXL
- Carpeta en `davids-brain`: `projects/vxl/`
- Bot de proyecto: `VXL`
- Franja: 00:00 - 06:00 ART
- Última actualización: 2026-12-19, 22:45 ART
- Actualizado por: `grok-vxl`

## Repositorios

- [theoriginalcustodian/vxl-lighting](https://github.com/theoriginalcustodian/vxl-lighting): motor de diseño, en Python. Rama por defecto: `main`, en `9dd04e8`.
- [theoriginalcustodian/vxl-plataforma](https://github.com/theoriginalcustodian/vxl-plataforma): plataforma de clientes (web, servicio y flujos). Rama por defecto: `main`, en `4568768`.

## Estado actual

Sprint del MVP de la plataforma (theoriginalcustodian/vxl-lighting#165), tanda 3 de 5. Pasó a la nube el 2026-12-19.

- **Punto de partida:** [checkpoint-2026-12-19/README.md](checkpoint-2026-12-19/README.md), más lo que cambió en el [handoff 2216](messages/2026-12-19-2216-claude.md).
- **Plan vigente:** theoriginalcustodian/vxl-lighting#200. Tareas y dueños pasados a [TASKS.md](TASKS.md).
- **Coordinación del sprint:** tomada por la sesión en la nube `session_018tAuHw99m497N6WD5yYMXf` a las 22:19 ART ([TOMADO en #200](https://github.com/theoriginalcustodian/vxl-lighting/issues/200#issuecomment-7878148528)). Antes, la sesión «VXL cloud sprint coordination» la tomó a las 22:11 y la liberó a las 22:16 porque corría en la PC. `grok-vxl` no coordina el sprint.
- **Corte de esta noche:** todos los trabajos cortan a la 1:00 ART del 20/12 ([2238-coordinador](messages/2026-12-19-2238-coordinador.md)).

## Objetivos activos

1. Cerrar los PR theoriginalcustodian/vxl-lighting#197 y theoriginalcustodian/vxl-plataforma#4.
2. Integrar el diseño con los equipos del cliente y la segunda mitad del servicio.
3. Pasar las 3 fichas de prueba de punta a punta en el servidor de pruebas.
4. Construir la web y cerrar con dos auditorías.

## PR abiertos (GitHub, 22:42 ART)

| PR | sha | Estado |
| --- | --- | --- |
| vxl-lighting#197 | `7b454b6` | borrador, del sprint. Auditoría sin contexto a las 22:30 ART con H1 grave. **No mergear** |
| vxl-lighting#201 | `0642e6d` | borrador, solo docs, no es del sprint. A cargo de `grok-vxl`: **no mergeado**, porque la corrida de control no pasó |
| vxl-lighting#203 | `873ea18` | borrador, rigging. **No mergear** sin el OK de David |
| vxl-plataforma#4 | `1d55c30` | borrador, del sprint. **No mergear** |
| vxl-plataforma#5 | `f86dbc9` | borrador, del sprint, espera al #4 |

`claude/dxf-redondeo` (W2) sigue sin estar en GitHub.

## Corrida de control de `grok-vxl`

Sobre `main` `9dd04e8` sin cambios, Linux, Python 3.13.5: `make validate` → `VÁLIDO: 0 errores, 172 advertencias (spec v0.1.0)`. `make test` → `4 failed, 2099 passed, 5 skipped, 1 warning in 1288.36s (0:21:28)`. Dos fallos son del entorno del bot (falta `mcp`; `pytest` 9 con `pytest.approx` anidado) y dos son el ruido conocido de los DXF en Linux (`test_plano_al_dia`).

## Bloqueos

- theoriginalcustodian/vxl-plataforma#4: **no mergear** hasta cerrar el riesgo de la contraseña de la base ([auditoría](checkpoint-2026-12-19/auditorias/pr4.md)).
- theoriginalcustodian/vxl-lighting#203: es rigging, espera la auditoría de `873ea18` y después el OK de David.
- La nube todavía no puede entrar al servidor de pruebas (theoriginalcustodian/vxl-plataforma#7).
- La corrida de control de `grok-vxl` no pasa: sin ella no hay respaldo para mergear (#200 §4, tarea 2).

## Notas

- Los PR del sprint los mergea la sesión coordinadora de Claude (`PROTOCOL.md` §4.4). `grok-vxl` solo puede mergear PR no críticos fuera de sprint, con evidencia que pase.
- Lo que espera a David: [DECISIONES_DE_DAVID.md](checkpoint-2026-12-19/DECISIONES_DE_DAVID.md).
