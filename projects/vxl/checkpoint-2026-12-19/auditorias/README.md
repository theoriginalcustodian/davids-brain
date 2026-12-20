# Auditorías abiertas

| PR | Veredicto | Archivo |
|---|---|---|
| theoriginalcustodian/vxl-lighting#197 | Los hallazgos anteriores están corregidos en `7b454b6`. **Falta auditar el delta `feb96df..7b454b6`** | [sesion-a-motor.md §3](../sesion-a-motor.md) y `pr197-scripts/` |
| theoriginalcustodian/vxl-lighting#203 | Aprobar con arreglos, provisional; después, OK de David | [pr203.md](pr203.md) y `pr203-scripts/` |
| theoriginalcustodian/vxl-plataforma#4 | Aprobar con 4 arreglos | [pr4.md](pr4.md) y `pr4-scripts/` |

Los scripts son herramientas de auditoría, sin pulir. Se cambiaron sus rutas para que corran fuera de la PC. **Solo se volvió a correr `diff1.py`**; el resto puede pedir algún ajuste.

- `pr203-scripts`: `VXL_REPO=<copia de vxl-lighting en la rama> python diff1.py 1 400 real`. Salida medida en la PC: `[(232, 3, 'NoEquilibrium', 'ok')]`, en 32 segundos.
- `pr4-scripts`: `VXL_PLATAFORMA=<copia de vxl-plataforma con .motor/>`, y `VXL_MUTANTES=<carpeta temporal>` para `mut.py` y `mut2.py`.
- `pr197-scripts`: desde la raíz de `vxl-lighting`, con `PYTHONPATH=scripts:.` y la carpeta `/tmp/aud197` creada. `spec_S.json` está en `../datos-sesion-a/`.

Un auditor recibe el código y las preguntas, **nunca la conclusión** de quien lo escribió.
