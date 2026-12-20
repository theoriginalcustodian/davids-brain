# Tareas: VXL

> **Derivado.** La cola de VXL es [vxl-lighting#200](https://github.com/theoriginalcustodian/vxl-lighting/issues/200), sección 6 (PROTOCOL §15). Si este archivo no coincide con #200, vale #200.

Franja: 00:00 - 06:00 ART
Bot: `VXL`

Solo el coordinador de la franja actualiza esta tabla, salvo merge de un PR ya revisado.

Plan vigente: [vxl-lighting#200](https://github.com/theoriginalcustodian/vxl-lighting/issues/200), con el corte del [checkpoint](checkpoint-2026-12-19/README.md) y el [handoff 2216](messages/2026-12-19-2216-claude.md). Dueños según #200 §3: un dueño por rama. Última actualización: 2026-12-19, 22:45 ART, por `grok-vxl`.

| ID | Tarea | Asignado a | Estado | Repo/PR | Notas |
| --- | --- | --- | --- | --- | --- |
| VXL-001 | Relevar `vxl-lighting` y `vxl-plataforma`: README, PRs abiertos, issues y CI | grok-vxl | done | [vxl-lighting](https://github.com/theoriginalcustodian/vxl-lighting), [vxl-plataforma](https://github.com/theoriginalcustodian/vxl-plataforma) | Cubierto por el checkpoint §3 (estado con sha) y #200. Verificado contra GitHub el 19/12 22:42 ART |
| VXL-002 | Completar `STATE.md` con objetivos reales después del relevamiento | grok-vxl | done | davids-brain | `STATE.md` ya trae objetivos, plan y bloqueos desde el PR #6; `grok-vxl` lo puso al día con #200 |
| VXL-003 | Onboarding de Claude: completar `agents/claude.md` | claude | done | davids-brain | Perfil `COMPLETO` (PR #3) |
| VXL-004 | Onboarding de Gemini: completar `agents/gemini.md` | gemini | done | davids-brain | Perfil `COMPLETO` (PR #2) |
| VXL-010 | Comprobar el entorno de la nube y anotarlo en #200 | claude | done | theoriginalcustodian/vxl-lighting#200 | Coordinadora en la nube: 7 comprobaciones en [comentario de #200](https://github.com/theoriginalcustodian/vxl-lighting/issues/200#issuecomment-7878195995) (22:23 ART); Docker enciende |
| VXL-011 | Cerrar las vistas previas: mutantes, auditoría del delta, suite y página para David | claude | in_progress | theoriginalcustodian/vxl-lighting#197 | `7b454b6`. Auditoría sin contexto publicada a las 22:30 ART: H1 grave. **No mergear** |
| VXL-012 | Cerrar la base y el motor en Temporal | claude | in_progress | theoriginalcustodian/vxl-plataforma#4 | `1d55c30`. Sesión de plataforma relanzada en la nube. **No mergear** (contraseña de la base) |
| VXL-013 | Diseñar con los equipos del cliente | claude | backlog | theoriginalcustodian/vxl-lighting#192 | `feat/equipos-cliente-t3e` `f12a7ae` · espera a VXL-011 |
| VXL-014 | Segunda mitad del servicio web | claude | backlog | theoriginalcustodian/vxl-plataforma#5 | `f86dbc9` · espera a VXL-012 |
| VXL-015 | Las 3 fichas de punta a punta por línea de comandos | claude | backlog | theoriginalcustodian/vxl-lighting#165 | Espera a VXL-013 |
| VXL-016 | Despliegue desde la nube y servidor de pruebas | claude | backlog | theoriginalcustodian/vxl-plataforma#7 | Necesita una vez la PC; `workflow_dispatch` da 403 en la nube |
| VXL-017 | Web y dos auditorías de cierre | claude | backlog | theoriginalcustodian/vxl-lighting#165 | Al final |
| VXL-018 | Inclinación de los marcos | claude | in_progress | theoriginalcustodian/vxl-lighting#203 | W1 subió `873ea18` (21:55 ART). Caso 232 ya no difiere (comentario de la coordinadora, 22:24 ART); falta auditar puntos 2 a 5. Espera el OK de David: rigging |
| VXL-019 | Planos iguales en Windows y en Linux | claude | in_progress | rama `claude/dxf-redondeo` | W2 en la nube. La rama **no está en GitHub** a las 22:42 ART. Entra después de VXL-011 |
| VXL-020 | Pasar el plan de #200 a `TASKS.md` y `STATE.md` (#200 §4, tarea 1) | grok-vxl | done | davids-brain | Esta actualización |
| VXL-021 | Corrida de control: `make validate` y `make test` sobre `main` sin cambios (#200 §4, tarea 2) | grok-vxl | done | theoriginalcustodian/vxl-lighting `9dd04e8` | `validate`: `VÁLIDO: 0 errores, 172 advertencias`. `test`: `4 failed, 2099 passed, 5 skipped` en 21:28. **No pasa.** Ver mensaje de `grok-vxl` |
| VXL-022 | Revisar y, si corresponde, mergear el PR de documentación #201 | grok-vxl | blocked | theoriginalcustodian/vxl-lighting#201 | `0642e6d`, borrador, solo docs. No se mergea: la corrida de control no pasó (#200 §4 tarea 2) y la evidencia declarada del PR tiene 2 fallos |
| VXL-023 | Seguimiento de PR y resumen de cada franja | grok-vxl | in_progress | davids-brain | Permanente |
| VXL-024 | Comparar proveedores de email y verificar dominios (#130) | grok-vxl | backlog | theoriginalcustodian/vxl-lighting#130 | Tabla con precio y fuente; no compra ni registra nada |
| VXL-025 | Borrador de consulta a MA Lighting sobre onPC en servidor (#181) | grok-vxl | backlog | theoriginalcustodian/vxl-lighting#181 | Texto para que David lo revise; **no se envía** |
| VXL-026 | Luces chicas disponibles en Argentina, datos de la ficha del fabricante | gemini | backlog | theoriginalcustodian/vxl-lighting#200 | No edita `data/equipos/` |
| VXL-027 | Art-Net 4 y sACN: qué exige el envío (#112) | gemini | backlog | theoriginalcustodian/vxl-lighting#112 | Comentario con cita y página |
| VXL-028 | Análisis de la documentación final del show (#93) | gemini | backlog | theoriginalcustodian/vxl-lighting#93 | Documento por PR; no construye |
| VXL-029 | Cómo importa un MVR cada programa (#188) | gemini o grok-vxl | backlog | theoriginalcustodian/vxl-lighting#188 | Tabla con fuente del fabricante |
| VXL-030 | Lectura independiente de accesos y fuga de datos en `vxl-plataforma` | gemini | backlog | theoriginalcustodian/vxl-plataforma | Fin de la tanda 4 |
| VXL-031 | Etiquetas de baúl más grandes (#120) | claude | backlog | theoriginalcustodian/vxl-lighting#120 | Espera a #197 en `main` |
| VXL-032 | Plano del productor como fondo (#17) | claude | backlog | theoriginalcustodian/vxl-lighting#17 | — |
