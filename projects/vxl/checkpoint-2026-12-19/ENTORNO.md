# Entorno: variables, secretos y comandos en Linux

Solo nombres. **Ningún valor se escribe acá, en un repo ni en un chat.**

## 1. Entorno `vxl-lighting` de claude.ai/code

| Qué | Para qué | Estado |
|---|---|---|
| Secreto de red de `openrouter.ai` | diseño y guía del cliente (DeepSeek) | **cargado y probado** el 2026-12-19 |
| Secreto de red de `api.openai.com` | imágenes | **cargado y probado** el 2026-12-19 |
| `VXL_CLAVES` | ruta del archivo de claves que lee `agentes/proveedores.py`; en la nube, un archivo de relleno | **falta o no se guardó:** la sesión de prueba no la vio. David la revisa; mientras tanto se crea a mano ([README §5](README.md#5-comprobación-del-entorno-tarea-0)) |
| Clave de Anthropic | asistente del chat (`claude-sonnet-5-5`) | **no va a la nube:** los secretos de red no sirven para `api.anthropic.com` |
| Llave SSH del servidor | desplegar y probar a distancia | **no va a la nube:** la reemplaza theoriginalcustodian/vxl-plataforma#7 |

## 2. `vxl-lighting`

| Variable | Para qué | ¿Hace falta en la nube? |
|---|---|---|
| `VXL_CLAVES` | llamadas pagas | solo en corridas reales; los tests usan proveedores simulados |
| `VXL_CLIENTES_DIR` | expedientes de clientes reales | **no.** Esos datos no salen de la PC |
| `GMA3_INSTALL_DIR`, `ODA_FILE_CONVERTER`, `PROLYTE_DXF_DIR`, `MA2_*`, `GMA_*` | consolas y librerías 3D | no, solo en la PC |

```bash
git clone https://github.com/theoriginalcustodian/vxl-lighting.git && cd vxl-lighting
python3 -m venv .venv && . .venv/bin/activate          # Python 3.10 o más
pip install -r requirements.txt pymupdf markdown
make validate                                           # el spec, en segundos
python -m pytest -q tests/<archivo>.py                   # lo que se tocó
make all                                                # todo: valida, regenera y prueba. 20 min en la nube (2107 pasan, medido en la rama de #174)
git status --short                                      # derivados que cambiaron
```

La suite en paralelo, sin regenerar nada: `bash suite.sh`, desde la raíz ([scripts/suite.sh](scripts/suite.sh)). Esta versión para la nube **no se corrió**; la de la PC tarda unos 17 minutos.

**Windows contra Linux, en este repo:**
- **Planos DXF** (`reports/planta*.dxf`) y `grandma2/planta_fondo.png`: en Linux `make all` los reescribe con otro último decimal y después falla `tests/test_plan_dxf.py::test_plano_al_dia`. No es un error nuevo: restaurar esos archivos con `git checkout -- <archivo>` y no subirlos. Lo arregla la rama `claude/dxf-redondeo`.
- **Inclinación de los marcos:** un Linux dio 19° donde corresponde 29°. En el contenedor de la nube no se reprodujo. Lo arregla #203.
- **Fin de línea:** LF.

## 3. `vxl-plataforma`

Para los tests con base real, los valores los genera `scripts/probar_remoto.sh` y se borran al terminar. Para el servidor, los crea la coordinadora al desplegar. **David no tiene que cargar ninguno hoy.**

| Variables | Para qué |
|---|---|
| `VXL_MOTOR_REPO` | copia de `vxl-lighting` de donde salen los contratos |
| `VXL_PG_ADMIN`, `VXL_PG_WORKER` | conexión a la base en los tests y en el worker |
| `VXL_PG_PASSWORD`, `VXL_PG_PASSWORD_AUTH`, `VXL_PG_PASSWORD_STORAGE`, `VXL_PG_PASSWORD_WORKER` | contraseñas de cada rol de la base. **Secretas** |
| `VXL_JWT_SECRET`, `VXL_ANON_KEY`, `VXL_SERVICE_KEY` | sesión y archivos. **Secretas** |
| `VXL_JWT_ISSUER`, `VXL_JWT_ISS`, `VXL_JWT_AUD`, `VXL_URL_EXTERNA` | validación de la sesión |
| `VXL_ENLACES_SECRETO` (**secreta**), `VXL_ENLACES_BASE`, `VXL_ORIGENES`, `VXL_LIMITE_POR_MIN`, `VXL_MAX_*` | servicio web |
| `VXL_TEMPORAL`, `VXL_TEMPORAL_NAMESPACE`, `VXL_CARPETA_CASOS`, `VXL_APAGADO_GRACIA`, `VXL_ARCHIVO_DE_CLAVES` | worker |

```bash
git clone https://github.com/theoriginalcustodian/vxl-plataforma.git && cd vxl-plataforma
git checkout feat/almacen-motor                          # o feat/servicio-sesion
python3.12 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt
VXL_MOTOR_REPO=../vxl-lighting python scripts/traer_motor.py
python -m pytest -q tests/flujos -p no:cacheprovider      # sin base: pasan unos y se saltean los de Postgres
python -m pytest -q tests/servicio                        # en feat/servicio-sesion: 236 pasan
python -u tests/flujos/mutantes.py                        # fallas puestas a propósito
bash scripts/probar_remoto.sh --host <servidor> --flujo   # con base real; hoy, solo desde la PC
```
