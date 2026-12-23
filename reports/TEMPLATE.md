# Plantilla del cierre de sprint

El informe por franja se reemplazó por el cierre de sprint (David, 2026-12-23). Reglas en [`PROTOCOL.md`](../PROTOCOL.md) §10.

El archivo del sprint tiene dos partes, y cada una sale de su plantilla:

1. **Handoff:** [`handoff-sprint.md`](../metodo-nube/tronco/reglas/references/plantillas-patrones/handoff-sprint.md)
2. **Informe:** [`informe-sprint.md`](../metodo-nube/tronco/reglas/references/plantillas-patrones/informe-sprint.md)

En los cuatro proyectos va en `sprints/YYYY-MM-DD-<nombre>.md` de su repo de coordinación. Un trabajo sin repo de coordinación va acá, en `reports/YYYY-MM-DD-<nombre>.md`.

Se valida desde la raíz de este repo:

```bash
bash metodo-nube/tronco/reglas/scripts/validar-contrato.sh cierre-sprint <archivo>
```
