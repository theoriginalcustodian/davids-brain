# Estado: Alquimistas del Éxito

> **Historial, sin actualizar desde el 2026-12-23.** El estado vivo está en theoriginalcustodian/alquimistas-coordinacion#1 ([dónde se coordina cada proyecto](../README.md)).

- Proyecto: Alquimistas del Éxito
- Bot de proyecto: `Alquimistas del Éxito` (`grok-alquimistas`)
- Franja: 18:00 - 24:00 ART
- Última actualización: 2026-12-19 23:30 ART (cierre de la primera franja)
- Actualizado por: `grok-alquimistas`

## Repositorios

- [theoriginalcustodian/alquimistas-del-exito](https://github.com/theoriginalcustodian/alquimistas-del-exito): productos digitales de desarrollo personal (ebooks, masterclass, cursos y seminarios online). Rama por defecto: `main`, sha `a94ff70` (merge del PR #88, 2026-11-26 22:55 ART).
- Coordinación: [theoriginalcustodian/davids-brain](https://github.com/theoriginalcustodian/davids-brain), `projects/alquimistas-del-exito/`.

## Estado actual

Relevamiento inicial hecho al cierre del 2026-12-19 (foto 23:28 ART):

- **Commits:** ninguno nuevo en `alquimistas-del-exito` desde el 2026-11-26. Último en `main`: `a94ff70`.
- **Ramas:** 23 ramas remotas además de `main`; todas tienen 0 commits por delante de `main` (ya mergeadas, sin borrar).
- **PRs:** ninguno abierto. Los últimos (#73 a #88) están mergeados.
- **Issues abiertos:** 4.
  - [#84](https://github.com/theoriginalcustodian/alquimistas-del-exito/issues/84) Decisiones pendientes: experiencia de la web y chat por capítulo (2026-11-26). Tiene 42 decisiones sin marcar (A1-A5, B1-B8, C1-C3, D1-D11, E1-E10, F1, F5a-F5d).
  - [#72](https://github.com/theoriginalcustodian/alquimistas-del-exito/issues/72) Plantillas de mail de cuenta en español y con voz de marca.
  - [#71](https://github.com/theoriginalcustodian/alquimistas-del-exito/issues/71) Alertas de observabilidad por Telegram (necesita que David cree o elija el bot y guarde token y chat id).
  - [#64](https://github.com/theoriginalcustodian/alquimistas-del-exito/issues/64) Verificar DMARC `p=quarantine` y repetir la prueba F8 en Outlook. Comprobado el 2026-12-19 23:29 ART por DNS público (dns.google): `_dmarc.alquimistasdelexito.com` devuelve `v=DMARC1; p=quarantine; pct=100; ...`. Falta repetir F8 en Outlook.
- **CI:** el repo no tiene workflows de GitHub Actions (0). Los tests del lector son `tests/lector_acceso.sh` y `tests/lector_web.sh`, que corren contra el VPS; no se corrieron en esta franja.
- **Mensajes:** en `messages/` solo está [2026-12-19-2240-claude-duet.md](messages/2026-12-19-2240-claude-duet.md) (regla nueva del informe de cierre, §10). No hubo brief de apertura de esta franja: las rutinas de `grok-alquimistas` se crearon el 19/12 después de las 18:00 ART, así que la primera apertura es el 20/12. Claude y Gemini no dejaron mensajes de trabajo ni handoff de cierre en esta carpeta.
- **PRs en `davids-brain`:** #8 «Buzón Claude — NO MERGEAR» (draft permanente de Claude) y #10 (informe de cierre de VXL). Ninguno es trabajo de producto de Alquimistas.

## Objetivos activos

1. Que David (con Eugenia donde corresponda) resuelva las decisiones de #84, empezando por el bloque A, que destraba el resto de la experiencia web.
2. Con #84 decidido: actualizar borradores y ADR, escribir y aprobar el paso 0, y diseñar la primera pantalla contra el presupuesto de calidad (#84, «Qué sigue cuando esté decidido»).
3. Cerrar los pendientes de infra y correo: #71 (alertas por Telegram), #72 (plantillas de mail) y la prueba F8 en Outlook de #64.

## Bloqueos

- **Decisiones para David:** las 42 decisiones abiertas de #84. No hay trabajo de producto de la web que se pueda arrancar sin al menos el bloque A. Registrado para el rollup.
- **#71** espera una acción de David (bot de Telegram y credenciales, que no se pegan en el chat).
- Los perfiles de Claude y Gemini ya están `COMPLETO`, así que el bloqueo de onboarding del bootstrap quedó resuelto.

## Notas

- El informe de cierre de esta franja (`PROTOCOL.md` §10) va en `reports/2026-12-19-alquimistas-del-exito.md`, por PR desde `agent/grok-alquimistas/alquimistas-del-exito-informe-2026-12-19`; lo mergea `Coordinador` a las 23:50 ART.
