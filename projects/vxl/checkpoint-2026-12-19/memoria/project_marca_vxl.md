---
name: project-marca-vxl
description: La marca es VXL — Visual Xperience Lighting (2026-12-17); el cliente original ya no es cliente; marca solo en config/marca.json; pendientes fuera del repo
metadata:
  node_type: memory
  type: project
  originSessionId: f82d20d1-6973-45e3-8dec-d48541238689
  modified: 2026-12-17T17:31:21.333Z
---

El 2026-12-17, David decidió sacar de todo el repo el nombre del cliente original, que dejó de estar interesado. El
sistema sigue como **servicio remoto para proveedores y productoras de otros países**. La marca nueva es **VXL —
Visual Xperience Lighting**. No se registra como marca por ahora: es un proyecto solo web.

**Why:** los desarrollos tienen que salir con la marca propia. El nombre del cliente original no puede aparecer en
nada nuevo. Los PDF viejos no se rehacen.

**How to apply:**
- La marca sale solo de `config/marca.json` (`nombre`, `slug`, `nombre_completo`) vía `scripts/marca.py`. Está en
  ADR-015 y en el PR #124 (skills de marca y plan de branding: PR #123).
- Los docs se escriben en neutro. Los datos del cliente viejo se llaman **«inventario de referencia»**. Un test frena
  que el nombre viejo vuelva a un archivo versionado.
- Repo de GitHub renombrado a `theoriginalcustodian/vxl-lighting` el 2026-12-17 (las URL viejas redirigen).
- Shows de la onPC copiados como `rig v2 truss.show` y `rig v1.show`; los originales siguen en su lugar.
- Carpeta local renombrada a `C:\Proyectos\vxl-lighting` el 2026-12-18 (worktrees, MCP de MA y memoria verificados). Quedan de
  respaldo la memoria vieja y `~/.claude.json.bak-20261218-213657`; limpieza pendiente en el issue #125.
- Branding por fases: `docs/negocio/2026-12-17_plan_branding_vxl.md`. La base de la marca está en
  `marca/brand-context.md`.
- Elección del nombre: `docs/negocio/2026-12-17_nombres_disponibilidad.md`. Los nombres de luz estaban todos
  tomados en el rubro (Lucent, Focus y otros), y VXL era la única sigla sin marca viva en las clases 41 y 42 en
  USPTO. EUIPO, WIPO e INPI no se pudieron consultar por bloqueo automático.
- Estado del branding: issue #130 (tablero F0–F7). F0–F2 mergeadas (PR #126). Decisiones de David del 2026-12-17:
  - F1 aprobada tal cual.
  - Tuteo neutro con clientes.
  - Precio de cliente fundador −15 % (no −25 %).
  - Variante de contrato de marca blanca para el diseñador que terceriza.
  - Cian `#2BD0F3` también en el logo claro.
  - Brillo del haz solo en pantalla grande.
  - Tagline «Show-ready, before you load in.».
  - Logo E · Haz, paleta neutra con cian, Geist (PR #136); marca de agua neutra para marca blanca.
- F5 (ADR-016), terminada: #141 y #143 (2026-12-17), #145 (2026-12-18).
  - Perfiles de marca en `config/marca.json`; el spec elige con `project.marca`. `neutra` es la marca blanca.
  - La marca blanca firma con `project.firma`: el spec guarda una clave y el nombre va en `config/clientes.local.json`,
    que está en gitignore. Se escribe con `marca.guardar_firma`. No confundir con `project.client`, que es el cliente
    del show.
  - Los tipos de MA2 y MA3 llevan el fabricante `Generic`, `generic@...`, sin la marca.
  - `make pdf` suma `portada_*.pdf`. Manual en `marca/f5_manual_de_marca.md`.
  - Contradicciones A1, A4–A10 aplicadas (#145): marca de agua con la E corta, pie de 7,5 pt (`doc_pdf.PIE_PT`), manual 0.2.
  - Sigue: F6 (dominios #125, web, handles), F7, prueba de tiempos #138.
- Oferta, precios y contrato los lleva otra sesión («Servicios de iluminación y programación»), en `docs/negocio/vxl/`.
  La marca le pasa los cambios por mensaje.
- Render fotorrealista (#127) y timecode (#128): no se ofrecen hasta cerrarlos.
- Relacionado: [[project-objetivo-sistema]], [[project-servicios-remotos]].
