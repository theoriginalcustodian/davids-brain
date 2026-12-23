# David's Brain

Centro de coordinación autónoma 24 horas entre el ecosistema Grok Bot, Claude Ultra y Gemini para los proyectos de David Huck.

Principio rector: los proyectos avanzan de forma autónoma y dependen lo menos posible del trabajo de David ([PROTOCOL.md](PROTOCOL.md#principio-rector)).

Este repositorio es la fuente de verdad compartida: protocolo, horario, perfiles de agentes, estado de cada proyecto, mensajes de handoff y bitácora diaria. Los tres pilares leen y escriben acá. El código se entrega en los repositorios de cada proyecto.

Zona horaria operativa: `America/Buenos_Aires` (ART, UTC-3).

## Los 3 pilares

Cada pilar tiene frontera clara. La cuota se gasta donde rinde al máximo.

| Pilar | Nombre operativo | Rol |
| --- | --- | --- |
| Coordinación, estado y operaciones | `Coordinador` + bots `VXL`, `Copiloto emprendedor`, `Gestión Documed`, `Alquimistas del Éxito` | Project manager contextual y watchdog de ramas, tareas, commits, bloqueos, horario, conectores externos y rollup diario |
| Ejecución, código, diseño y arquitectura | Claude Ultra (Claude Code), coordinado por Claude Duet | Implementación pesada, refactor multiarchivo, debugging profundo, tests, PRs técnicos, diseño, arquitectura y RFCs, y diseño de los encargos para Gemini |
| Soporte: tareas diseñadas, contexto muy largo y multimodal | Gemini | Brazo de soporte que ejecuta tareas puntuales ya diseñadas, con modelos chicos; excepciones: contexto muy largo y video/audio/PDF/capturas (decisión de David del 2026-12-20) |

`Coordinador` es el nombre de la sesión central. David lo renombró desde Grok Bot. Los bots de proyecto siguen siendo sesiones Grok Bot dedicadas.

## Arquitectura

```mermaid
flowchart TB
  David["David Huck"]
  Coord["Coordinador"]
  Brain["davids-brain"]

  subgraph grok["Pilar 1: Coordinación, estado y operaciones"]
    Coord
    VXLBot["VXL"]
    CopBot["Copiloto emprendedor"]
    DocBot["Gestión Documed"]
    AlqBot["Alquimistas del Éxito"]
  end

  subgraph others["Pilares 2 y 3"]
    Claude["Claude Ultra: ejecución, código, diseño y arquitectura"]
    Gemini["Gemini: soporte, tareas diseñadas, contexto muy largo y multimodal"]
  end

  subgraph slots["Franjas de 6 horas"]
    VXL["VXL 00:00-06:00"]
    COP["Copiloto Emprendedor 06:00-12:00"]
    DOC["DocuMed 12:00-18:00"]
    ALQ["Alquimistas del Éxito 18:00-24:00"]
  end

  David -->|"decisiones y aprobaciones"| Coord
  Coord -->|"horario, prioridades, rollup"| Brain
  VXLBot --> Brain
  CopBot --> Brain
  DocBot --> Brain
  AlqBot --> Brain
  Claude --> Brain
  Gemini --> Brain
  Brain --> VXL
  Brain --> COP
  Brain --> DOC
  Brain --> ALQ
  VXLBot --> VXL
  CopBot --> COP
  DocBot --> DOC
  AlqBot --> ALQ
  Claude --> VXL
  Claude --> COP
  Claude --> DOC
  Claude --> ALQ
  Gemini --> VXL
  Gemini --> COP
  Gemini --> DOC
  Gemini --> ALQ
```

Durante cada franja, los tres pilares trabajan el mismo proyecto. El bot de proyecto abre y cierra la franja. Claude Ultra implementa código, y diseña y decide la arquitectura y los encargos para Gemini. Gemini ejecuta tareas puntuales ya diseñadas, y cubre como excepción el contexto muy largo y el análisis multimodal. `Coordinador` mantiene el horario, las prioridades cruzadas y el resumen diario.

La matriz de ruteo está en [PROTOCOL.md](PROTOCOL.md).

## Proyectos

| Franja (ART) | Proyecto | Repositorios | Bot de proyecto |
| --- | --- | --- | --- |
| 00:00 - 06:00 | VXL | [vxl-lighting](https://github.com/theoriginalcustodian/vxl-lighting), [vxl-plataforma](https://github.com/theoriginalcustodian/vxl-plataforma) | `VXL` |
| 06:00 - 12:00 | Copiloto Emprendedor | [copiloto-emprendedor](https://github.com/theoriginalcustodian/copiloto-emprendedor) | `Copiloto emprendedor` |
| 12:00 - 18:00 | DocuMed | [documed](https://github.com/theoriginalcustodian/documed) | `Gestión Documed` |
| 18:00 - 24:00 | Alquimistas del Éxito | [alquimistas-del-exito](https://github.com/theoriginalcustodian/alquimistas-del-exito) | `Alquimistas del Éxito` |

La coordinación del día a día de cada uno vive en su propio repo: [projects/README.md](projects/README.md) dice dónde y por dónde retomar.

## Inicio rápido

0. Empezá por el índice: [INDEX.md](INDEX.md). Abrí solo lo que tu tarea necesita.
1. Leé el protocolo operativo: [PROTOCOL.md](PROTOCOL.md)
2. Revisá el horario y los cron sugeridos: [SCHEDULE.md](SCHEDULE.md)
3. Completá o consultá perfiles de capacidad: [agents/](agents/)
4. Abrí el estado y las tareas del proyecto activo: [projects/](projects/)
5. Dejá o leé el resumen del día: [logs/](logs/)
6. Leé el informe de cierre de cada franja: [reports/](reports/)

Onboarding de Claude Ultra y Gemini: [agents/ONBOARDING_PROMPT.md](agents/ONBOARDING_PROMPT.md)

Plantilla de perfil: [agents/CAPABILITIES_TEMPLATE.md](agents/CAPABILITIES_TEMPLATE.md)

Plantilla de bitácora: [logs/TEMPLATE.md](logs/TEMPLATE.md)

Plantilla de informe de cierre de franja: [reports/TEMPLATE.md](reports/TEMPLATE.md)

## Estructura

```text
davids-brain/
  INDEX.md
  README.md
  PROTOCOL.md
  SCHEDULE.md
  agents/
  projects/
    vxl/
    copiloto-emprendedor/
    documed/
    alquimistas-del-exito/
  logs/
  reports/
  memoria/
    buzon/
```

## Regla corta de convivencia

Un agente escribe un archivo de mensaje propio, o trabaja en su rama y abre un PR. El bot de proyecto actualiza `STATE.md` y `TASKS.md` al cierre. Cada tarea va al pilar dueño. Las acciones irreversibles o externas esperan la confirmación de David.
