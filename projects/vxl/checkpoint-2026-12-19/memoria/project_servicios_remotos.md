---
name: project-servicios-remotos
description: Línea de negocio de servicios de iluminación vendidos 100 % por internet desde casa; catálogo e investigación de precios por región en docs/negocio
metadata:
  node_type: memory
  type: project
  originSessionId: 9a0bb897-eeb2-4827-8313-cfd2d3344ffd
  modified: 2026-12-17T17:53:43.549Z
---

El operador quiere vender servicios por internet desde su casa: sin equipos ni operación del show. La logística (plan de carga, etiquetas) queda como opcional. Decidido el 2026-12-17.

- Catálogo: `docs/negocio/2026-12-17_catalogo_servicios_remotos.md` (8 servicios, paquetes S/M/L).
- Precios por región: `docs/negocio/2026-12-17_investigacion_precios_servicios_remotos.md`.

**Política de precios (decidida el 2026-12-17)** — detalle en §6.5 del documento de investigación, PR #122:
- Precio de lista: 15 % por debajo del tarifario de referencia.
- Lanzamiento: 25 % de descuento (cambiado a 15 % en PR #135, ver abajo) en el primer trabajo de cada cliente nuevo, solo para los primeros 5 clientes, a cambio de portfolio y una recomendación.
- Recargo del 20–30 % si el cliente pide entrega urgente.

**Cambios del 2026-12-17 (PR #132):**
- El lanzamiento se presenta como «Programa de clientes fundadores: 5 lugares», sin tachar el precio de lista, porque la marca es premium. Los números no cambian.
- La hoja para clientes principal es la de inglés. La española queda para Latinoamérica y España.
- Los servicios sueltos siguen «a cotizar».
- El contrato marco en español e inglés está en `docs/negocio/vxl/`, sujeto a revisión de un abogado. Los PDF se generan con `generar_pdfs.py`.

**Identidad F3 en las hojas y el contrato: PR #137** (Geist incrustada desde `docs/negocio/vxl/fuentes/`, logo E · Haz, tagline solo en las hojas de clientes).

**Cambios de David del 2026-12-17 (PR #135, mergeado):** precio fundador **−15 %** (ya no −25 %), redondeado a los US$50 inferiores (internacional S 3.200 / M 7.800 / L 17.900 / XL 36.700); la hoja en español va en tuteo neutro; el contrato suma el **Anexo G de marca blanca** para el diseñador que terceriza.

**Onboarding de clientes (2026-12-17, PR #133, plan sin construir):** `docs/negocio/2026-12-17_onboarding_cliente_plan.md`, en 4 etapas (cotización, contratación, insumos, dirección artística) con una matriz por paquete. Decisiones del operador:
- Canal mixto: formulario web (Tally o Google Forms) para la cotización; PDF con lista de control y carpeta compartida para los insumos.
- **Los datos fiscales y personales del cliente nunca van al repo**: el repo guarda el show con un código de cliente.

V1 construida (PR #139): `plantillas/onboarding_cliente.json` + `scripts/onboarding.py` (nuevo, dato, estado, pedido, avanzar con gates, brief, lista) + skill `onboarding-cliente`. Expediente en `VXL_CLIENTES_DIR`, fuera del repo. Decidido el 2026-12-17: una carpeta sincronizada de un Drive propio (el operador pasa la ruta más adelante) y **Google Forms** para la cotización (`formulario` genera el Apps Script; `importar` lee el CSV; falta probarlo con un export real). **Reemplazado el 2026-12-18: Google Forms y el Drive salen; ver [[project-plataforma-clientes]].** V1.5: spike del formulario, `importar`, `cotizar`, `contrato`, y el Anexo D y «What we need» generados desde la plantilla.

**Why:** aprovechar todo lo que ya genera el repo (diseño, planos, previz MA3, programación offline, rigging y cableado preliminares) como servicio exportable.

**How to apply:**
- Rigging y cableado se venden solo como pre-diseño, para que lo firme alguien local.
- Pendientes que frenan la venta:
  - medir las horas de un show S/M/L hecho de punta a punta;
  - importador MVR/Vectorworks del cliente hacia el spec (no existe);
  - entregables en inglés y en unidades imperiales;
  - portfolio publicable.
- La marca es **VXL — Visual Xperience Lighting** (2026-12-17). Ver [[project-marca-vxl]] y [[project-objetivo-sistema]].
