---
name: librerias-de-luces
description: "Dónde está el material de luces de David en la PC, qué datos trae cada librería y cuál es legible (relevado 2026-12-19)"
metadata:
  type: reference
---

David (2026-12-19): «tengo bastante material para eso». Antes de pedirle modelos de luces, buscar acá:
- **MA2 instalada (la más grande):** `C:\ProgramData\MA Lighting Technologies\grandma\gma2_V_3.9.63\library`, 41.233 `.xmlp`
  (gzip, legibles), ~11.200 modelos de ~680 marcas; unos 7.300 sin movimiento. Canales, tipo y medidas. Sin consumo ni peso; haz 25° y 1° suelen ser el valor por defecto.
- **MA2 bajada:** `grandma2/fixture_types/Fixtures/` (índice propio; sus `.xmlp` sí están cifrados).
- **MA3 bajada:** `grandma3/Fixtures/*.zip`, 567 archivos únicos; solo 89 traen consumo, peso y haz, y hay valores raros.
- **MA3 instalada:** `gma3_2.5.1\shared\lib_fixture_types` (11.535 `.pxml` cifrados: solo los abre la consola; gobos y mallas 3D de escenario).
- **Índice del GDTF Share:** `lib_fixture_types\worldserver\fixture_cache.dat`: ~13.800 archivos, ~10.700 modelos. Es solo la lista (nombre, revisión e id);
  el `.gdtf` se baja con una cuenta del GDTF Share o desde la onPC. Ahí figuran Mini-B y Mini-B Spot, que al show de ejemplo le faltan.
- **Inventario de referencia:** `data/equipos/catalogo.json` (10 equipos con cantidad; casi todos sin peso ni consumo).

**How to apply:** de las librerías salen modelo y canales; consumo, peso y ángulo, de la ficha del fabricante. Ver [[menos-equipos-mas-criterio]].
