---
name: project-archivos-descarga-show
description: "Sprint próximo (después del MVP): fábrica de shows .show con onPC en un servidor; issue #181 con la especificación de David"
metadata:
  type: project
---

Pedido de David del 2026-12-19, **para un sprint próximo, no para el MVP**: que el cliente descargue el archivo de su show. Está completo en el issue #181; la dirección vigente es el **segundo comentario**.

- **Dirección definida por David (2026-12-19):** una onPC siempre abierta en un servidor; una orden OSC dispara un script Lua que carga una plantilla maestra, importa el `.mvr`, llena los grupos, hace `Cook` y guarda el `.show`. El `.mvr` se entrega aparte, gratis. **Sin decidir: Linux con Wine y Docker, o Windows Server.**
- Importar un MVR por orden sí es posible, sin documentar: `Addon 'MVR' "MVRIMPORT file='…' /NC"` y `AddOn 'MVR' 'MVRIMPORTPSR'`, en los tests internos de la 2.5.1. Leído, no probado.
- onPC 2.5 pide Vulkan 1.3, no OpenGL 4.1. `Cook /Overwrite` borra los valores a mano. La licencia no nombra servidores: falta la consulta a MA.
- Capacidad estimada por David (10.000 o más shows por día): **sin medir**, en el tercer comentario; no decide nada hoy. Reiniciar onPC por noche o por memoria, y limpiar `shared/backups`.
- Ajustes para producción de David (2026-12-19, cuarto comentario): vigilancia con tiempo límite sí desde el día uno; disco en RAM opcional; limpiar con borrados NO por ahora (cuelgue vivido y riesgo de mezclar clientes); dos instancias exigen VM o contenedor, porque `ProgramData` es común a todos los usuarios.
- Primer paso: prueba en una PC con Windows y onPC, con un show descartable; después el servidor sin GPU; con eso se elige el sistema.

**Why:** hoy la programación de MA3 solo se carga por el MCP, no con un archivo que el cliente abra.
**How to apply:** no adelantarlo durante el sprint #165. Al abrirlo, partir del issue #181. Relacionado: [[project-plataforma-clientes]], [[project_ma3_import_mvr_lento]].
