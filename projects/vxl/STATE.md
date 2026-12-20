# Estado: VXL

- Proyecto: VXL
- Carpeta en `davids-brain`: `projects/vxl/`
- Bot de proyecto: `VXL`
- Franja: 00:00 - 06:00 ART
- Última actualización: 2026-12-19, 21:55 ART
- Actualizado por: `claude`, sesión coordinadora local, en el PR del handoff

## Repositorios

- [theoriginalcustodian/vxl-lighting](https://github.com/theoriginalcustodian/vxl-lighting): motor de diseño, en Python. Rama por defecto: `main`.
- [theoriginalcustodian/vxl-plataforma](https://github.com/theoriginalcustodian/vxl-plataforma): plataforma de clientes (web, servicio y flujos). Rama por defecto: `main`.

## Estado actual

Sprint del MVP de la plataforma (theoriginalcustodian/vxl-lighting#165), tanda 3 de 5. **Detenido por David el 2026-12-19** para seguirlo desde la nube.

- **Punto de partida:** [checkpoint-2026-12-19/README.md](checkpoint-2026-12-19/README.md).
- **Plan vigente:** theoriginalcustodian/vxl-lighting#200.
- **Coordinación del sprint:** libre. Quien la toma lo anota en #200.

## Objetivos activos

1. Cerrar los PR theoriginalcustodian/vxl-lighting#197 y theoriginalcustodian/vxl-plataforma#4.
2. Integrar el diseño con los equipos del cliente y la segunda mitad del servicio.
3. Pasar las 3 fichas de prueba de punta a punta en el servidor de pruebas.
4. Construir la web y cerrar con dos auditorías.

## Bloqueos

- theoriginalcustodian/vxl-plataforma#4: **no mergear** hasta cerrar el riesgo de la contraseña de la base ([auditoría](checkpoint-2026-12-19/auditorias/pr4.md)).
- theoriginalcustodian/vxl-lighting#203: es rigging, espera los arreglos y después el OK de David.
- La nube todavía no puede entrar al servidor de pruebas (theoriginalcustodian/vxl-plataforma#7).

## Notas

- Los PR del sprint los mergea la sesión coordinadora de Claude (`PROTOCOL.md` §4.4).
- Lo que espera a David: [DECISIONES_DE_DAVID.md](checkpoint-2026-12-19/DECISIONES_DE_DAVID.md).
