# Handoff de la sesión A (motor) — 2026-12-19

> **Nota de la coordinadora (2026-12-19, 22:00).** Este handoff lo escribió la sesión A. Dos datos que no tenía:
> - El show S, el script del foco y la respuesta real del diseñador están en [datos-sesion-a/](datos-sesion-a/). Los barridos de la auditoría, en [auditorias/pr197-scripts/](auditorias/pr197-scripts/); la versión vigente de `m5b` es `m5b_png.py`.
> - Duda sobre los nombres de grupos (`FRT_BEAM`…) en la hoja de programación: recomiendo tratarlos como internos y mostrar el tipo de luz, igual que se hizo con los marcos. Lo resuelve la coordinadora al mirar la hoja.

Repo: https://github.com/theoriginalcustodian/vxl-lighting · Plan general: issue #200 y `docs/investigacion/sprint_mvp/` (plan del #165, `COORDINACION.md` §4 = formato de entrega).
Todo lo de abajo está subido; las rutas son relativas al repo. Lo que hoy solo existe en la PC de David está en §8, con su reemplazo o dicho como bloqueo.

## 0. Arranque en 5 minutos (contenedor Linux limpio)

```bash
git clone https://github.com/theoriginalcustodian/vxl-lighting.git && cd vxl-lighting
git checkout feat/vistas-formulario-catalogo         # #197 (sha 7b454b6). Para A-T3e: feat/equipos-cliente-t3e (sha f12a7ae)
python3 -m venv .venv && . .venv/bin/activate        # Python 3.10+
pip install -r requirements.txt                      # jsonschema, pytest, ezdxf, numpy, scipy, anthropic, openai, Pillow, PyMuPDF
python scripts/propiedad.py A
python -m pytest tests/test_agentes_formulario_idiomas.py tests/test_agentes_vistas_auditoria.py -q -k "formulario or familia or recortado or leyenda or plural or singular"
```
Salida esperada (la de mi PC, mismo sha 7b454b6): `propiedad.py A` → `ok · sesión A · worktree … contra origin/main · 18 archivo(s) · 0 ajeno(s)`; pytest → `36 passed, 59 deselected` en ~2 s.
En la rama de A-T3e: `python -m pytest tests/test_agentes_vistas.py -q` → `33 passed` (~0,3 s); `propiedad.py A` → 29 archivos, 0 ajenos.
Si `propiedad.py` no encuentra `origin/main`: `git fetch origin main`. Si PyMuPDF falla al dibujar una hoja por una tipografía: las fuentes salen de `config/marca.json` vía `scripts/marca.py` (`marca.fuente("texto")`); en Linux hay que tener esos archivos o la hoja no se dibuja (el control de ese caso: `python -m pytest tests/test_vistas_previas.py -q -x`, no corrido todavía en Linux).
Suite larga (4–5 min): `python -m pytest tests/test_vistas_previas.py tests/test_agentes_vistas_auditoria.py tests/test_agentes_formulario_idiomas.py tests/test_onboarding.py tests/test_agentes_recorte.py tests/test_agentes_derivar.py tests/test_agentes_vistas.py tests/test_vista_ia.py -q` → en mi PC, sobre 7b454b6 (menos un archivo restaurado después, ver §5): 511 passed.

## 1. Encargo listo para pegar en una sesión nueva de la nube (continuar #197 y A-T3e)

> **Objetivo.** Terminar y dejar mergeables dos ramas del repo `theoriginalcustodian/vxl-lighting`: (1) PR de borrador #197, rama `feat/vistas-formulario-catalogo`, ya con los arreglos de la auditoría subidos (sha 7b454b6) — falta cerrar la ronda de mutantes y corregir lo que pida la re-auditoría; (2) rama `feat/equipos-cliente-t3e` (sha f12a7ae, sin PR) — falta abrir su PR cuando #197 esté en `main`. Después, A-T3 (e2e con las fichas S/M/otra), solo cuando las dos estén en `main`.
> **Rol.** Sesión A (motor). Agentes de IA del MVP de la plataforma, issue #165; coordinación en el issue #200.
> **Leer antes de tocar nada (en este orden):** `CLAUDE.md` (reglas del repo); `docs/investigacion/sprint_mvp/COORDINACION.md` §4 (formato de entrega), `inventario_A.md`; `contratos/README.md` y `contratos/plataforma.schema.json` (contrato 1.6.0; NO se edita); `scripts/vistas_previas.py` (cabecera de 1–20 y `documento`, `_hoja_que_entra`, `fugas`); `agentes/recorte.py`; este handoff completo.
> **Archivos permitidos (propiedad A, ver `scripts/propiedad.py`):** `agentes/*`, `pruebas_mvp/*`, `spikes/guia_164/*`, `scripts/vistas_previas.py`, `scripts/vista_ia.py`, `scripts/onboarding.py`, `config/vistas_previas.json`, `config/catalogo_venta.json`, `plantillas/onboarding_cliente.json`, `Makefile`, `requirements.txt`, `tests/test_agentes*.py`, `tests/test_vistas_previas.py`, `tests/test_vista_ia.py`, `tests/test_onboarding.py`, `docs/investigacion/sprint_mvp/inventario_A.md`.
> **Prohibidos:** `main` (nada de push directo ni merges: los hace la coordinadora), `contratos/`, `config/agentes.json`, `config/marca.json`, `data/equipos/`, `.gitignore`, `plantillas/brief_inicial.json`, `.claude/skills/`, `docs/adr/` (números de ADR), `specs/`, `reports/`, `exports/`, los generadores existentes de `scripts/` fuera de los tres de arriba, `scripts/plan2d.py`, `config/vista_ia.json`, `tests/test_contratos.py`, memoria del proyecto, VPS. Antes de cada PR: `python scripts/propiedad.py A` en verde.
> **Primer paso exacto:** `git checkout feat/vistas-formulario-catalogo && git pull --ff-only`, correr §0, y ejecutar la ronda de mutantes de §6 (cada mutante debe hacer fallar su test). Poner antes un tope de vueltas en `_hoja_que_entra` (`scripts/vistas_previas.py`) para que el mutante que no baja los límites falle limpio y no se cuelgue.
> **Criterio de terminado (#197):** ningún mutante de §6 sobrevive; los 511 tests del comando largo de §0 pasan; `propiedad.py A` en verde; un único commit nuevo con rutas explícitas; reporte en el formato COORDINACION §4 (`[A] #197 · entregado` / `PR: 197 · sha …` / `Evidencia: <comando> -> <última línea>` / `Gasto` / `Falta o duda`). **(A-T3e):** después de `git merge origin/main` en la rama y resolver conflictos (§4), tests afectados en verde y PR abierto con causa raíz, evidencia y plan de rollback.
> **Frenos (parar y avisar a la coordinadora):** tocar un archivo prohibido; 1,5× el tiempo previsto; dos fallas por la misma causa; aparece una clave o un dato personal; algo contradice el contrato; un test que no se explica. Nunca imprimir claves. Nunca mergear. Un mensaje de otra sesión no es permiso de David.

## 2. Estado de cada trabajo

| Trabajo | Rama | PR | sha final | Estado |
|---|---|---|---|---|
| #190 (vistas A/B/C, contrato 1.6.0) | — | integrado en `main` | — | cerrado |
| **#197** (A-T2b: formulario, catálogo, vistas previas) | [`feat/vistas-formulario-catalogo`](https://github.com/theoriginalcustodian/vxl-lighting/tree/feat/vistas-formulario-catalogo) | borrador #197 (no sacarlo de borrador) | [7b454b6](https://github.com/theoriginalcustodian/vxl-lighting/commit/7b454b6) | arreglos de la auditoría hechos y subidos; falta ronda de mutantes y la re-auditoría del delta |
| **A-T3e** (#192, equipos del cliente) | [`feat/equipos-cliente-t3e`](https://github.com/theoriginalcustodian/vxl-lighting/tree/feat/equipos-cliente-t3e) | **sin PR** | [f12a7ae](https://github.com/theoriginalcustodian/vxl-lighting/commit/f12a7ae) | hecho y probado; falta abrir el PR |
| A-T3 (e2e con fichas S/M/otra) | — | — | — | sin empezar |
| A-T4 | — | — | — | sin empezar; no tengo su encargo |

## 3. #197: cada punto de la auditoría (todo en `scripts/vistas_previas.py` salvo aclaración; líneas en 7b454b6)

### 3.1 Lo que pidió la auditoría, copiado entero

- **B1 (bloquea).** `vistas_previas.py:982`, regresión: el reintento de letra más grande en `documento()` no atrapaba `ValueError`. Con el documento real recortado a 1 tema y 4 o 5 filas, «el contenido no entra en la hoja», y en `recortar` se perdían las 10 vistas. Barrido sintético: 58 fallas de 252. Arreglo pedido: `try/except` que baje k y siga; y como último recurso, bajar filas hasta que entre, diciendo cuántas quedan (40 de 252 no entraban ni a 0,7). El barrido de 252 queda en 0 fallas. Aparte: que una hoja falle no puede tirar las otras nueve por un problema de espacio.
- **B2 (bloquea).** `vistas_previas.py:1200`: «permitidas \|= cifras de nombres» eximía el número en toda la hoja. Con modo «8 CH» y un 8 oculto real, pasaban «8 kg», «DMX 8» o una celda «8». Arreglo pedido: quitar del texto las líneas que son un nombre mostrado, enteras o cortadas con «…», y revisar el resto. El test tiene que usar el MISMO número que el nombre.
- **B3.** Lo mismo en `mvr` y `etiquetas`: un modelo con número suelto («PAR 64», «Source Four 750», «Quad 8») daba `FugaError` y mataba las 10 vistas. Con A-T3e el cliente escribe sus modelos, así que iba a pasar.
- **B4.** `vista_ia.py:796`: escribía `type` sin escapar, y un tipo desconocido salía crudo en la leyenda. Pedido: `html.escape(nombres.get(k, nombres["other"]))`.
- **B5.** Sobrevivían 3 mutantes: quitar `UNIDAD`, `MEDIDA` o `PAR_DMX` del control de la imagen. Pedido: parametrizar el test con números permitidos.
- **B6.** Limpieza del documento de diseño: ids y modelos sin distinguir mayúsculas («frt-01», «FRT 01», «spl-mhl-380ip»); frenar kg y HTML literal; y en todas las hojas, control de email y teléfono con el filtro que ya usa el motor (reutilizar, no escribir otro).
- **B7.** Formulario: «si/Si» sin tilde daba error y «TOUR/tour/GIRA» quedaba crudo: comparar sin mayúsculas ni tildes.
- **7 puntos visuales:** (1) título del MVR sin «Vectorworks»; (2) en el documento de diseño, en vez de «Familia 1/2/3» usar el rol con el tipo que ya muestra la planta («Wash móviles», «Spots móviles»…), si hay dos del mismo tipo sumar zona o número, «Familia N» solo si no se puede saber; (3) conteo de temas incoherente («y 4 temas más» vs «Del resto de los temas (6)», T4 salía dos veces): un solo número que coincida; (4) «usa 1 universos»; (5) «Arriba, una captura» → «Al lado» (la imagen está a la izquierda); (6) programación: CIRCULO-EXT / CIRCULO-INT son ids internos en la nota → estructuras numeradas; (7) «los 4 luces derechos»: el reemplazo del apodo rompía el género, agregar test.
- Acordado: `max_filas_tema` 5 → 12 (#165 §4: «el mapa completo del primer tema»).

### 3.2 Estado, dónde está y qué lo cubre

| Punto | Estado | Dónde | Test (en `tests/`) | Falta |
|---|---|---|---|---|
| B1 | hecho | `NoEntra` l.67; `documento` l.1064 (los dos bucles atrapan `NoEntra`); `_con_topes_menores` l.1387 (baja el mayor `max_*` un cuarto por vuelta, mínimo 1); `_hoja_que_entra` l.1400; `SinEspacio` l.777 (hoja omitida, motivo `sin_datos`); `png` usa `_hoja_que_entra` | `test_agentes_vistas_auditoria.py`: `test_el_documento_recortado_siempre_da_su_imagen`, `test_un_documento_muy_largo_baja_los_renglones_hasta_que_entra_y_lo_dice`, `test_una_hoja_que_no_entra_ni_con_un_renglon_se_omite_y_las_otras_nueve_salen`, `test_una_letra_mas_grande_que_no_entra_no_tira_la_hoja` | Tope de vueltas (ver §1). El barrido de la coordinadora llamaba a `contenido()`+`documento()` directo: esa ruta NO baja renglones a propósito (`test_con_los_limites_en_el_maximo_del_codigo_la_hoja_entra` la necesita); el barrido debe llamar `vp.png` o `vp._hoja_que_entra`. Con `png`: 252 combinaciones, 0 fallas |
| B2 | hecho | `_sin_nombres_mostrados` l.1332 usada en `_fugas_nuevas` l.1350 | `test_vistas_previas.py`: `test_el_numero_de_un_modo_no_exime_a_toda_la_hoja` (mismo número 8) | — |
| B3 | hecho | igual; `c["nombres"]` ahora también en mvr y etiquetas | `test_un_modelo_con_un_numero_que_el_show_tiene_oculto_no_mata_las_vistas`, `test_el_numero_del_modelo_solo_exime_el_renglon_del_modelo` | — |
| B4 | hecho | `scripts/vista_ia.py`: `rotulo` escapa con `html.escape`; leyenda con `nombres["other"]`; `_nombres_de_familia` también | `test_la_leyenda_de_la_planta_escapa_el_marcado_y_un_tipo_desconocido_sale_como_otras_luces`, `test_un_tipo_de_luz_desconocido_se_llama_otras_luces_y_no_sale_crudo` | Escapé en `rotulo` (cubre todos los rótulos), no solo en la leyenda |
| B5 | hecho (tests) | `_fugas_de_la_imagen` l.572 (ya sin exención por nombres) | `test_la_imagen_bloquea_unidades_medidas_pares_e_ids_aunque_sus_numeros_esten_permitidos`, `test_la_imagen_deja_pasar_solo_los_numeros_que_la_hoja_cuenta` | Correr los 3 mutantes (§6) |
| B6 | hecho | `_patron_interno` l.719; `_textos_ocultos` l.1268 → `(ocultos, nunca)`, `nunca` con `_aparece`; `PESO`/`MARCADO`; `_privacidad` l.1311 carga `agentes/privacidad.py` por ruta; `_fugas_de_todas_las_hojas` l.1321 (aplicada a las 10 en `fugas` l.1375) | `test_los_ids_y_los_modelos_se_quitan_sin_importar_mayusculas_ni_separador`, `test_un_id_en_minusculas_en_el_look_frena_la_hoja_si_se_cuela`, `test_el_documento_frena_pesos_marcado_emails_y_telefonos`, `test_cualquier_hoja_frena_un_email_o_un_telefono_en_su_texto`, `test_el_dimmer_en_porcentaje_y_los_numeros_de_un_show_normal_no_frenan_ninguna_hoja` | Falsos positivos del filtro de teléfono solo descartados con el show de ejemplo (es/en) y el show S |
| B7 | hecho | `scripts/onboarding.py` `_plegar` l.683, usado en `_convertir` (si_no, opcion, varias) | `test_agentes_formulario_idiomas.py` (3 tests nuevos al final) | — |
| V1 | hecho | `config/vistas_previas.json` l.156 | mirado en la imagen; sin test | — |
| V2 | hecho | `_glosario_de_apodos` l.651, `_tipo_del_modelo` l.659 (el modelo va al final: «Mini-B» ≠ «Mini-B Spot»), `_nombres_de_familia` l.669; `_internos_del_show` usa lo mismo | `test_los_apodos_de_familia_pasan_al_tipo_de_luz_que_muestra_la_planta`, `test_sin_glosario_o_con_un_modelo_que_el_show_no_tiene_la_familia_es_familia_n` | Decidí desambiguar por número, no por zona (FR/AE/AI son códigos del documento, no datos del spec) |
| V3 | hecho | `contenido_documento_de_diseno`: `mas` cuenta temas (T1…) sin ninguna fila visible; `texto_resto` sin número | `test_los_temas_se_cuentan_una_sola_vez_y_el_resto_no_trae_otro_numero` | — |
| V4 | hecho | `_fmt` l.102: sintaxis `<clave:singular\|plural>` en la config (todos los `texto_mas` y `texto_universos`, es/en) | `test_el_singular_y_el_plural_de_los_conteos` | `resumen` interno («en N universos») sigue sin singular: `tests/test_agentes_recorte.py` lo exige tal cual |
| V5 | hecho | `config/vistas_previas.json` l.168 («Al lado» / «Beside it») | mirado en la imagen | — |
| V6 | hecho | `_con_estructuras_numeradas` l.457 («Tanda 1: Estructura 11»; mismo orden que rigging/planta) | `test_vistas_previas.py::test_programacion_muestra_nombres_y_los_cues_de_la_primera_secuencia_sin_comandos` | Los nombres de **grupos** (FRT_BEAM…) siguen en la columna «Grupos»: nadie lo pidió; preguntar a la coordinadora si son internos |
| V7 | hecho | `_concordar_luces` l.710 → «las 4 luces derechas» | `test_un_modelo_que_pasa_a_luces_concuerda_en_genero_y_numero` | — |

### 3.3 Cómo reproducir cada hallazgo (sin los scripts de la PC)
- **B1:** en `tests/test_agentes_vistas_auditoria.py` están `_doc_con` (el documento real recortado a n filas de mapa y n temas de paleta) y `_doc_largo` (documentos sintéticos de 1–14 filas × 15–400 caracteres × 1–8 temas). Falla = `vp.png("documento_de_diseno", spec, cfg, {"diseno_md": md})` lanza `ValueError`. Con `spec = json.load(open("specs/rig_spec.json"))`, `cfg = vp.cargar_config()`.
- **B2:** spec con la luz `adj-12p-hex-ip` de `data/equipos/luces_diseno.json` (modo «8 CH»; helper `_con_la_luz_de_la_lista` en `tests/test_vistas_previas.py`); contenido de «capacidades» con una nota extra `"8 kg"`, `"DMX 8"`, `"8"`; esperado `FugaError`.
- **B3:** copiar `specs/rig_spec.json`, poner en las luces `moving_head_wash` `gdtf_fixture = "PAR 64"` (o «Source Four 750», «Quad 8», «Wash 7 FX»…) y llamar `vp.png("mvr"|"etiquetas", …)`; el número del modelo tiene que ser un valor oculto del show (potencia o peso de una luz).
- **B5/B6/B7:** los tests nuevos son el caso.

## 4. A-T3e (#192) — `feat/equipos-cliente-t3e`, sha f12a7ae

Hecho y probado: `agentes/equipos.py` (R2.36: primero lo del cliente; `definidos`/`una_parte`; `a_conseguir`; genérico declarado); `data/equipos/luces_diseno.json` (17 luces; ya está en `main`); menores del #190 en `agentes/disenador.py` (`_caja_del_brief` medida por medida, `_errores_de_apoyo_y_largo`, cantidades citadas); listas cerradas del brief en `scripts/onboarding.py` (`_listas_cerradas`, `_cerrar_listas`: un texto libre en un campo de lista cerrada → `null` y el texto queda en `brief["notas"]`); foco y figura en `scripts/vista_ia.py` y `agentes/apuntados.py` (apuntado a la altura del pecho; el foco compite solo entre cruces de los ejes de los haces; la figura se dibuja al final; **f12a7ae**: la figura va al centro de la mancha si ahí hay ≥90 % de la luz del mejor cruce, `TOLERANCIA_CENTRO` l.304, y su color lo definen las luces que le llegan del lado del público, `color_de_la_luz(..., de_frente=True)` l.436); `pruebas_mvp/corrida_equipos.py`.
Hallazgos de la coordinadora que originaron esos arreglos, con su causa medida:
1. Armar el brief con «no sé todavía» / «una parte la tenemos» en `equipos_disponibles.situacion` (lista cerrada) dejaba el brief inválido → ahora `null` + nota; vale para todo campo del brief que sea lista cerrada.
2. Vista A/B/C de la corrida real: figura corrida, luces apuntando al centro vacío, torres tapando. Causas: (a) `convergente`/`escenario` apuntaban 1–2 m sobre el escenario con luces a 3 m (haz casi horizontal, la mancha cae detrás); (b) la figura se ubicaba en el máximo de luz relativa 1/d², pegado a un equipo; (c) la figura se dibujaba antes que soportes y luces. Resultado con el mismo `spec_base.json`: A figura en (0,4) ámbar; C en (0,4) sobre el blanco; B sin figura (sus luces suben al aire: una dirección así con foco en escenario y sin humo vuelve al modelo como error de foco, que es lo que se quiere).
3. Torres del frente cerca de la cámara: la cámara es de `config/vista_ia.json` (no mío): se dejó como está.
Corrida real (única): talle S, 8 ETC ColorSource PAR + 4 Cameo PIXBAR 600 PRO, `deepseek/deepseek-v4.1-flash-1214` por OpenRouter, US$0,0169, spec con exactamente 12 luces, `a_conseguir` vacío, 3 direcciones.
Falta para abrir el PR: esperar que #197 esté en `main`; `git merge origin/main`; resolver; tests afectados; `python scripts/propiedad.py A`; abrir el PR.
**Choques esperables con #197:** `scripts/onboarding.py` (T3e: `_listas_cerradas`, `_cerrar_listas`, `armar_brief`; #197: `convertir_respuesta`, `_plegar`, `_validar_mostrar_si`, `import unicodedata`), `scripts/vista_ia.py` (T3e: mapa de luz, foco, color; #197: `import html`, `rotulo`, `planta_cliente`) y `tests/test_onboarding.py`. Son regiones distintas: el conflicto es de contexto, no de lógica.
**Control que pidió la coordinadora (foco antes/después en el show S y en uno con truss a 6 m, cinco apuntados cada uno):** el punto del foco es **idéntico antes y después** en las 10 vistas; solo `truss6m/abanico` queda sin figura, antes y después (los haces del abanico apuntan 5 m sobre el piso, al aire: es de diseño, no una regresión). Se reproduce con el script de §8 (`control_foco.py`, texto incluido ahí). Falta entregárselo a la coordinadora (no lo vio).

## 5. Resultados reales de pruebas

- #197, comando largo de §0, 8 archivos: **511 passed en 257 s**, con todos los arreglos, **antes** de la ronda de mutantes. Después de restaurar un archivo que había quedado mutado: solo `-k "muy_largo or no_entra_ni or letra_mas or recortado or familia"` → 16 passed. La suite completa del repo **NO corrida** (la corre la coordinadora).
- `propiedad.py A` en 7b454b6: ok, 18 archivos, 0 ajenos.
- A-T3e, sobre f12a7ae: `tests/test_agentes_vistas.py tests/test_vista_ia.py tests/test_agentes_diseno.py tests/test_agentes_imagen.py tests/test_agentes_paleta.py tests/test_agentes_direcciones.py tests/test_agentes_caso.py` → **311 passed en 198 s**. Sobre ccf3d89: 501 passed (vistas+vista_ia+onboarding+contratos+direcciones+caso+conversar+brief+equipos+derivar). Mutantes de f12a7ae: 4 de 4 atrapados.
- Mutantes del #197: **ronda cortada, no terminada**; único resultado visto: el mutante «no bajar los límites» (`nueva[entregable][k] = b[k]`) **cuelga** el test (bucle infinito) en vez de fallar limpio. Los demás: no conocidos.

## 6. Ronda de mutantes del #197 que falta (cada uno debe hacer fallar el test indicado; restaurar el archivo después de cada uno)

Archivo `scripts/vistas_previas.py`, tests en `tests/test_agentes_vistas_auditoria.py` (A) y `tests/test_vistas_previas.py` (P):
1. En `_fugas_nuevas`: `CIFRA_SUELTA.findall(_sin_nombres_mostrados(texto, c.get("nombres", [])))` → `CIFRA_SUELTA.findall("")` ⇒ P `test_el_numero_de_un_modo_no_exime_a_toda_la_hoja`; → `CIFRA_SUELTA.findall(texto)` ⇒ P `test_un_modelo_con_un_numero_que_el_show_tiene_oculto_no_mata_las_vistas`.
2. En `documento`, el `except NoEntra` del bucle de agrandar → otro tipo de excepción ⇒ A `test_una_letra_mas_grande_que_no_entra_no_tira_la_hoja`.
3. `raise SinEspacio` → `raise NoEntra` ⇒ A `test_una_hoja_que_no_entra_ni_con_un_renglon_se_omite_y_las_otras_nueve_salen`.
4. `_con_topes_menores`: no bajar el límite (el que cuelga) ⇒ A `test_un_documento_muy_largo_baja_los_renglones…` (después del tope de vueltas).
5. `fugas`: quitar `_fugas_de_todas_las_hojas` ⇒ A `test_cualquier_hoja_frena_un_email_o_un_telefono_en_su_texto`; quitar el `if MARCADO.search` ⇒ A `test_el_documento_frena_pesos_marcado_emails_y_telefonos`; `PESO` desactivado ⇒ ese mismo test.
6. `_sin_internos`: sacar `flags=re.I` ⇒ A `test_los_ids_y_los_modelos_se_quitan_…`; `_aparece` → `s in plano` ⇒ A `test_un_id_en_minusculas_en_el_look_frena_la_hoja_si_se_cuela`.
7. Sacar `_concordar_luces` de `_sin_internos` ⇒ A `test_un_modelo_que_pasa_a_luces_concuerda_en_genero_y_numero`.
8. `_nombres_de_familia`: no numerar; `m.endswith(g)` → `g in m`; `nombres.get(t, nombres["other"])` → `nombres.get(t, t)` ⇒ los tests de familias de A.
9. `mas=` de temas → `len(temas) - len(visibles)` ⇒ A `test_los_temas_se_cuentan_una_sola_vez…`; `_fmt` siempre plural ⇒ A `test_el_singular_y_el_plural_de_los_conteos`.
10. `numerar(...)` fuera de la nota de programación ⇒ P `test_programacion_muestra_nombres_y_los_cues…`.
11. `scripts/vista_ia.py` `html.escape(txt)` → `txt` ⇒ A `test_la_leyenda_de_la_planta_escapa_el_marcado…`.
12. `_fugas_de_la_imagen`: quitar `UNIDAD.search(t)`, luego `MEDIDA.search(t)`, luego `PAR_DMX.search(t)` ⇒ P `test_la_imagen_bloquea_unidades_medidas_pares_e_ids_…`.
13. `scripts/onboarding.py` `_plegar` → `return texto` ⇒ `tests/test_agentes_formulario_idiomas.py`.

## 7. Decisiones, descartados y trampas

- La reducción de renglones va en `png`/`_hoja_que_entra`, **no** en `contenido`: `test_con_los_limites_en_el_maximo_del_codigo_la_hoja_entra` necesita que `contenido`+`documento` sigan lanzando `NoEntra` con los límites al máximo. Descartado: reducir dentro de `contenido`.
- Privacidad: `agentes/privacidad.py` se carga por ruta con `importlib`, no con `import agentes` (ese `__init__` importa `vistas_previas`: ciclo).
- Un `FugaError` real sigue siendo falla cerrada (mata las 10 vistas, a propósito); lo que ya no las mata es el espacio (`SinEspacio` → omitido `sin_datos`).
- Familias: descartado numerar por zona.
- Trampa: `python scripts/vistas_previas.py <entregable>` por CLI borra los PNG de las demás hojas de la carpeta de salida; regenerar siempre con `todas`.
- Trampa: `agentes.direcciones` es la FUNCIÓN (el módulo se importa por ruta); `from agentes import direcciones` da la función.
- Trampa: `tests/test_contratos.py` se pone rojo si `equipos_disponibles.situacion` queda con texto libre (lo resuelve `_cerrar_listas`); en tests de brief hay que quitar las claves `_ayuda`.
- Trampa: un número oculto del show que coincida con el número de un modelo pasa ahora **solo** en el renglón del nombre.
- Trampa (Windows): archivos con CRLF; en Linux no hace falta convertir nada. Nunca usar `git add -A`, `--amend`, `rebase`, `reset`, `checkout` sobre archivos, `pull`, `stash`, `clean`; `git merge origin/main` en mis ramas sí.
- Reglas vigentes: solo la coordinadora mergea y toca `main`, `contratos/`, `config/agentes.json`, `data/equipos/`, `docs/adr/`, VPS y memoria; sin datos de clientes reales; cargas siempre PRELIMINARES; imágenes de IA «CONCEPTUAL / NO TÉCNICO»; nunca enviar nada a una consola.

## 8. Lo que hoy depende de la PC de David, y su reemplazo

| Qué | Para qué | En la nube |
|---|---|---|
| Archivo de claves (`VXL_CLAVES`) | llamadas reales | Reemplazo: un archivo de relleno de dos líneas por proveedor, nombre y clave que empiece con `sk-` (`openrouter` / `sk-relleno`, `openai` / `sk-relleno`; formato en `agentes/proveedores.py::claves`); el proxy pone la clave real. Anthropic directo: **no se puede** (§9) |
| `spec_S.json` (show S del #190) | pruebas de vistas | Se regenera: `from pruebas_mvp.diseno_prueba import spec_modelo` + `hoist_types`/`constraints` de `specs/rig_spec.json` (receta en el fixture `spec_s` de `tests/test_agentes_vistas_auditoria.py`) |
| Carpetas de vistas para mirar (`ejemplo_es`, `ejemplo_en`, `show_S`) | revisión visual | Se regeneran: `python scripts/vistas_previas.py todas --diseno brief/diseno_iluminacion.md --idioma es --out <carpeta>` (y `en`); show S con `--spec <spec_S.json>` sin `--diseno`. Hoy: ejemplo 10 hojas, show S 5 (omite 5 por `sin_datos`) |
| Respuesta del modelo de la corrida real de A-T3e y las imágenes A/B/C | reproducir la vista sin gastar | NO está en el repo. Reemplazo: `python pruebas_mvp/corrida_equipos.py --out <carpeta> --tope-usd 0.30` con claves reales de OpenRouter (US$0,017 aprox.); o no hace falta: los tests cubren el foco |
| Script `control_foco.py` (antes/después) | control de la auditoría | Texto abajo; usa `agentes.apuntados.construir` y `vista_ia.render`; «antes» = commit de `main` previo a T3e (rama `feat/agentes-vistas-abc`, sha 59b193e o el `main` actual), «después» = T3e |
| Barridos de la auditoría (m5b/m5g/a2c/a2d) | re-auditar | Sustituidos por los tests de §3.2 y las recetas de §3.3 |

`control_foco.py` (resumen del cuerpo): carga el show S, copia con los dos truss a z=6 y las luces a z=5,8065; para cada `apuntado` en `agentes.apuntados.APUNTADOS` (`escenario`, `aire_publico`, `abanico`, `convergente`, `mesas`) con colores `{"ESC_BEAM": "#FFB15A", "ESC_WASH": "#4FD8E8", "PUB_BEAM": "#FFFFFF"}` arma `apuntados.construir(base, {"colores":…, "prendidas": […], "apuntado": modo})` y `vista_ia.render(spec, cfg, haces=False, publico=True, persona=True, paleta=None)`, guarda el PNG y `info.get("foco")`. `cfg = rigspec.load_json(vista_ia.CONFIG)`.

## 9. Llamadas pagas

- **Se pueden hacer en la nube:** OpenRouter (`deepseek/deepseek-v4.1-flash-1214`: agente de diseño y dirección artística; `zdr: true`, `data_collection: deny`, ya en el código) y OpenAI (`gpt-image-2.6-sunburst`: imágenes), con el archivo de relleno de §8.
- **No se pueden:** Anthropic directo. Hoy `config/agentes.json` → `asistente.elegido` es `anthropic` / `claude-sonnet-5-5` (el asistente conversacional y `conversar`). En la nube eso queda **bloqueado**: para A-T3 usar proveedores simulados para el asistente (`pruebas_mvp/simulados.py`, `caso_simulado.py`, `cliente_simulado.py`); no verifiqué si el futuro `python pruebas_mvp/correr.py --proveedores reales` permite mezclar real y simulado: confirmarlo al escribirlo.
- **Gasto mío acumulado ≈ US$1,40** (la corrida real de A-T3e US$0,0169). Tope real US$12 (aviso al 80 %). Hoy no hice llamadas pagas después del reporte de A-T3e. Presupuesto de A-T3: 3 h y US$4; la imagen real única la dispara la coordinadora.

## 10. Próximos pasos, en orden

1. Ronda de mutantes del #197 (§6) y tope de vueltas en `_hoja_que_entra`. Terminado cuando ningún mutante sobrevive y los 511 tests pasan.
2. Atender la re-auditoría del delta del #197 (la hace la coordinadora; ella corre la suite completa y mergea).
3. Entregar a la coordinadora el control antes/después (§4).
4. Con #197 en `main`: `git merge origin/main` en `feat/equipos-cliente-t3e`, resolver los choques (§4), tests afectados, `propiedad.py A`, abrir el PR. Terminado: PR abierto con evidencia.
5. **A-T3** (con #197 y A-T3e en `main`; 3 h y US$4): preguntar consola/visualizador sin descartar a nadie (con otra consola, ofrecer lo que no depende de ella; la programación sigue siendo solo grandMA; no afirmar que nuestro MVR abre en un programa no probado); fotos en las fichas S y M (la tercera sin fotos; el asistente las pide una sola vez; `FUENTES.md` con origen y licencia; las fotos no se versionan; PNG/JPEG, WebP/PDF se convierten o se avisa; `direcciones` usa `fotos`); humo (3.7) texto libre y «sí» nunca cuenta como haze confirmado; ficha S parte de `spikes/piloto_e2e/fichas/P1.json` (la S ya está en `pruebas_mvp/fichas/S.json`); equipos en fichas: S definidos, M una parte, tercera propone. Comandos a crear: `python pruebas_mvp/correr.py --ficha <S|M|otra|todas> [--proveedores reales|simulados] [--tope-usd N] --out <carpeta>` y `make mvp-e2e`. Entrega: tabla de costo y tiempo por ficha + imágenes. Terminado: las tres fichas corren de punta a punta con proveedores simulados en verde; la corrida real (la dispara la coordinadora) queda dentro de US$4 y 3 h.
6. **A-T4:** no tengo el encargo; pedirlo a la coordinadora en el issue #200 antes de empezar.
