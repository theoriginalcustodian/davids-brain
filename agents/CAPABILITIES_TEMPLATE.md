# Plantilla de capacidades

Cada agente completa este formulario con datos reales y verificables. El objetivo es delegar con criterio objetivo.

Copiá la estructura a `agents/<agente>.md` y reemplazá cada sección. Si un dato no está confirmado, escribí `NO VERIFICADO` y explicá qué falta comprobar.

Estado inicial permitido: `PENDIENTE DE COMPLETAR`.
Estado final esperado: `COMPLETO`.

```yaml
agente: <nombre>
estado: PENDIENTE DE COMPLETAR | COMPLETO
ultima_actualizacion: YYYY-MM-DD
```

## 1. Identidad, modelo/plan y entorno de ejecución

- Nombre del agente o sesión:
- Proveedor y modelo:
- Plan o nivel de uso:
- Entorno: nube, local o mixto
- Persistencia de memoria entre corridas:
- Ventana de contexto aproximada:
- Límites de uso o de tiempo por corrida:
- Zona horaria de los cron:

## 2. Accesos y herramientas reales

Marcá cada ítem como `SI`, `NO` o `PARCIAL`, y agregá una nota corta.

### GitHub

- Lectura de repositorios:
- Escritura / commits:
- Creación de ramas:
- Apertura y comentario de PRs:
- Merge de PRs:
- Issues:

### Ejecución

- Terminal:
- Tests y builds:
- Acceso a internet:
- Lectura de imágenes:
- Lectura de PDFs:
- Lectura de audio:

### Conectores externos / MCP activos

Listá solo los conectores que están autenticados y usables hoy.

- Conector:
- Alcance real (lectura, escritura, envío):

## 3. Fortalezas concretas

Lista priorizada de tareas donde este agente entrega el mejor valor.

1.
2.
3.

## 4. Limitaciones reales y puntos ciegos

Qué no puede hacer, qué suele fallar y qué requiere supervisión.

1.
2.
3.

## 5. Reglas de freno y aprobación humana

Confirmá que el agente pausa y escala a David antes de:

- Merge a producción o a `main` en repositorios críticos sin aprobación
- Envío de emails o mensajes externos a clientes
- Gasto de dinero
- Borrado de datos o repositorios
- Cambio de arquitectura central del producto

Agregá cualquier freno extra propio de este agente.

## 6. Autonomía, disparadores cron y formato ideal de tarea/entrega

- ¿Puede correr solo con cron o tareas programadas?
- Cron actuales (hora ART y acción):
- Disparadores por evento, si existen:
- Formato ideal de una tarea asignada:
- Formato ideal de una entrega:
- Dónde deja evidencia (mensaje, rama, PR, log):

## 7. Checklist de verificación inicial

Fecha de última actualización: YYYY-MM-DD

- [ ] Leí `PROTOCOL.md`
- [ ] Leí `SCHEDULE.md`
- [ ] Confirmé accesos reales a GitHub
- [ ] Confirmé herramientas y conectores activos
- [ ] Declaré fortalezas con ejemplos concretos
- [ ] Declaré limitaciones sin inflar capacidades
- [ ] Confirmé reglas de freno humano
- [ ] Confirmé cron o dejé constancia de que faltan
- [ ] Publiqué este perfil por rama o PR

## Notas

Espacio para aclaraciones, fecha de la próxima revisión y cambios respecto de la versión anterior.
