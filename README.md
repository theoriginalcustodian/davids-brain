# David's Brain

Centro de coordinación autónoma 24 horas entre Grok Bot, Claude y Gemini para los proyectos de David Huck.

Este repositorio es la fuente de verdad compartida: protocolo, horario, perfiles de agentes, estado de cada proyecto, mensajes de handoff y bitácora diaria. Los tres ecosistemas leen y escriben acá, y ejecutan el trabajo de código en los repositorios de cada proyecto.

Zona horaria operativa: `America/Buenos_Aires` (ART, UTC-3).

## Arquitectura

```mermaid
flowchart TB
  David["David Huck"]
  Coord["Grok Bot coordinador central"]
  Brain["davids-brain"]

  subgraph grok["Grok Bot"]
    Coord
    VXLBot["VXL"]
    CopBot["Copiloto emprendedor"]
    DocBot["Gestión Documed"]
    AlqBot["Alquimistas del Éxito"]
  end

  subgraph others["Otros ecosistemas"]
    Claude["Claude"]
    Gemini["Gemini"]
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

Durante cada franja, los tres ecosistemas trabajan el mismo proyecto. El bot de proyecto abre y cierra la franja. Claude y Gemini ejecutan tareas asignadas. El coordinador central de Grok Bot mantiene el horario, las prioridades cruzadas y el resumen diario.

## Proyectos

| Franja (ART) | Proyecto | Repositorios | Grok Bot dedicado |
| --- | --- | --- | --- |
| 00:00 - 06:00 | VXL | [vxl-lighting](https://github.com/theoriginalcustodian/vxl-lighting), [vxl-plataforma](https://github.com/theoriginalcustodian/vxl-plataforma) | `VXL` |
| 06:00 - 12:00 | Copiloto Emprendedor | [copiloto-emprendedor](https://github.com/theoriginalcustodian/copiloto-emprendedor) | `Copiloto emprendedor` |
| 12:00 - 18:00 | DocuMed | [documed](https://github.com/theoriginalcustodian/documed) | `Gestión Documed` |
| 18:00 - 24:00 | Alquimistas del Éxito | [alquimistas-del-exito](https://github.com/theoriginalcustodian/alquimistas-del-exito) | `Alquimistas del Éxito` |

## Inicio rápido

1. Leé el protocolo operativo: [PROTOCOL.md](PROTOCOL.md)
2. Revisá el horario y los cron sugeridos: [SCHEDULE.md](SCHEDULE.md)
3. Completá o consultá perfiles de capacidad: [agents/](agents/)
4. Abrí el estado y las tareas del proyecto activo: [projects/](projects/)
5. Dejá o leé el resumen del día: [logs/](logs/)

Onboarding de Claude y Gemini: [agents/ONBOARDING_PROMPT.md](agents/ONBOARDING_PROMPT.md)

Plantilla de perfil: [agents/CAPABILITIES_TEMPLATE.md](agents/CAPABILITIES_TEMPLATE.md)

Plantilla de bitácora: [logs/TEMPLATE.md](logs/TEMPLATE.md)

## Estructura

```text
davids-brain/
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
```

## Regla corta de convivencia

Un agente escribe un archivo de mensaje propio, o trabaja en su rama y abre un PR. El coordinador de la franja es quien actualiza `STATE.md` y `TASKS.md` al cierre. Las acciones irreversibles o externas esperan la confirmación de David.
