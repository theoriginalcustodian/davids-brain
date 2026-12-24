# Dónde se coordina cada proyecto

Desde el 2026-12-22 cada proyecto guarda su coordinación en GitHub, cerca de su código. Para saber en qué está un proyecto o qué se pidió, leé primero el lugar de esta tabla. `STATE.md`, `TASKS.md` y `messages/` de estas carpetas son historial y no se actualizan.

| Proyecto | Dónde se coordina | Punto para retomar | Cómo se trabaja en la nube |
| --- | --- | --- | --- |
| VXL | `vxl-coordinacion` (privado), por issues, para los dos repos | theoriginalcustodian/vxl-coordinacion#1. En pausa hasta la orden de David. Decisiones en el #2 | `METODO-NUBE.md`, `PROYECTO.md` y `COORDINACION.md` |
| Copiloto Emprendedor | `copiloto-coordinacion` (privado), por issues | theoriginalcustodian/copiloto-coordinacion#3. Decisiones en el #4 | `METODO-NUBE.md` y `PROYECTO.md` |
| DocuMed | `documed-ops` (privado), por issues | theoriginalcustodian/documed-ops#2. Decisiones en el #3 | `METODO-NUBE.md` y `PROYECTO.md` |
| Alquimistas del Éxito | `alquimistas-coordinacion` (privado), por issues | theoriginalcustodian/alquimistas-coordinacion#1. Decisiones en el #2 | `METODO-NUBE.md` y `PROYECTO.md` |

- **El cierre de cada sprint** (handoff e informe) está en `sprints/` del repo de coordinación, enlazado desde el punto para retomar ([PROTOCOL.md](../PROTOCOL.md) §10). Un proyecto que todavía no cerró un sprint con este formato se retoma por su issue.
- `copiloto-emprendedor` es público: nada de los repos privados se copia ahí.
- **Quién mergea:** cada hilo de Claude, lo suyo, con las pruebas en verde y la auditoría aprobada cuando el cambio la lleva. Producción, seguridad, dinero, clientes y rigging esperan a David (decisión del 2026-12-23, `PROTOCOL.md` §4.4). Copiloto y DocuMed despliegan sin preguntarle (`PROYECTO.md` §10 de cada uno).
- Los cuatro repos de coordinación comparten un **tronco común idéntico**. La versión maestra y el control de copias están en [`metodo-nube/`](../metodo-nube/README.md); lo propio de cada proyecto, en su `PROYECTO.md`.
