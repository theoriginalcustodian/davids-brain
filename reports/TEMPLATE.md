# Informe de cierre y handoff: <proyecto>, franja YYYY-MM-DD HH:MM-HH:MM ART

Copiá este archivo a `reports/YYYY-MM-DD-<project>.md` en la revisión de `T+05:20`. Reglas en `PROTOCOL.md` §10.

Este informe es el handoff completo para la próxima sesión. Tiene que alcanzar solo, sin chat ni memoria, para retomar sin preguntar nada y llegar hasta el final. Estándar de profundidad: `projects/vxl/checkpoint-2026-12-19/README.md`. Una sección que no aplica dice `No aplica` y por qué; no se borra.

```yaml
project: vxl | copiloto-emprendedor | documed | alquimistas-del-exito
slot: "YYYY-MM-DD HH:MM-HH:MM ART"
author: grok-<proyecto>
foto: "YYYY-MM-DD HH:MM ART"          # momento en que se comprobó el estado
cubre_desde: <informe anterior de este proyecto, o "inicio">
estado_franja: cerrada | incompleta
proxima_franja: "YYYY-MM-DD HH:MM ART"
```

## 0. Resumen

Tres líneas como máximo: qué avanzó, qué se trabó, qué necesita David y cuál es el próximo paso.

## 1. Cómo retomar

- Sesión a abrir y quién coordina: …
- Repos (con rama por defecto) y entorno: …
- Qué leer primero, en orden: este informe → …
- Regla para no arrancar dos a la vez (si aplica): …

## 2. Objetivo y criterio de terminado

Objetivo vigente: …

Está terminado cuando se cumplen todas:

- [ ] …
- [x] … (cumplida: evidencia)

## 3. Estado exacto

`main` de cada repo: `<repo>`: `<sha>` · `<repo>`: `<sha>`

| PR o rama | Rama y sha | Qué es | Estado y por qué | Qué falta para mergear |
| --- | --- | --- | --- | --- |
| owner/repo#… | `rama` · `sha` | … | abierto / en auditoría / bloqueado (motivo) | … |

Mergeado en esta franja:

| PR | sha del merge | Quién mergeó | Evidencia |
| --- | --- | --- | --- |
| … | … | … | … |

Entornos: servidor de pruebas, despliegues, datos de prueba: …

Gasto de API o servicios pagos en la franja: … (o `Ninguno`)

## 4. Qué hizo cada agente

Una línea por entrega, con evidencia (PR, commit, comando y su última línea, mensaje). Sin evidencia: `sin evidencia`. Sin mensaje de cierre: `sin reporte`.

### Grok (bot de proyecto y `Coordinador`)

- …

### Claude (Claude Code y Claude Duet)

- …
- Fuera de franja: …

### Gemini

- …

## 5. Plan hasta terminar

Todos los pasos pendientes hasta el criterio de §2, en orden. El paso 1 queda listo para arrancar.

| # | Paso | Dueño (matriz §3) | Depende de | Terminado cuando |
| --- | --- | --- | --- | --- |
| 1 | … | … | — | … |
| 2 | … | … | 1 | … |

En paralelo, sin frenar lo anterior: …

## 6. Comandos

```bash
# clonar e instalar
…
# probar (lo que se tocó y la suite completa)
…
# comprobar estado
…
```

Último resultado conocido: `<comando>` → `<última línea>` sobre `<sha>`, `<fecha y hora>`.

## 7. Entorno y secretos (solo nombres)

| Nombre | Para qué | Dónde se carga | Estado |
| --- | --- | --- | --- |
| `VARIABLE` | … | … | cargado y probado / falta / sin verificar |

## 8. No tocar y no duplicar

- Ramas, archivos o issues con dueño: …
- Sesiones que siguen corriendo y qué hacen: …
- PRs que no se mergean y por qué: …

## 9. Riesgos y bloqueos

- Riesgo o bloqueo: … · impacto: … · quién lo destraba: … · cómo: …

Si no hay, escribí `Ninguno`.

## 10. Decisiones

Pendientes para David (registrarlas acá no las aprueba):

- Decisión: … · por qué ahora: … · opciones: … · recomendación: …

Ya tomadas, no se vuelven a preguntar:

- … (fecha y dónde quedó escrita)

## 11. Eficiencia y mejora continua

Obligatoria (`PROTOCOL.md` §10.6). Si no hay nada en un punto, escribí por qué.

### Eficiencia (datos reales; lo que no se mide dice `sin dato` y por qué)

| Sesión o agente | Inicio y fin (ART) | Consumo y fuente | Entregas verificadas | Trabajo perdido o repetido |
| --- | --- | --- | --- | --- |
| … | … | … | … | … |

### Qué funcionó

- …

### Qué trabó o costó tiempo

- … · cuánto costó: …

### Mejoras propuestas

| # | Mejora | Área (proceso / multiagente / entorno / producto) | Dueño | Prioridad | Cómo sabremos que funcionó |
| --- | --- | --- | --- | --- | --- |
| 1 | … | … | … | alta / media / baja | … |

### Seguimiento de las mejoras del informe anterior

| Mejora (informe y #) | Estado | Nota |
| --- | --- | --- |
| … | aplicada / en curso / descartada (motivo) / pendiente | … |

## 12. Comprobación antes de abrir el PR

- [ ] Cada sha, PR, commit y mensaje citado existe en GitHub.
- [ ] Una sesión nueva, con solo este informe, puede arrancar el paso 1 sin preguntar (`PROTOCOL.md` §10.1).
- [ ] El plan llega hasta el criterio de terminado de §2.
- [ ] La sección 11 tiene datos de eficiencia, mejoras con dueño y prioridad, y el seguimiento del informe anterior.
- [ ] Ningún valor de clave, dato de cliente ni dato de paciente.
- [ ] El PR toca solo este archivo.
