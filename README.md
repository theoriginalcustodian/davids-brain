# David's Brain

La capa general de coordinación de los proyectos de David Huck: cómo se trabaja en todos, quién hace qué y dónde vive cada cosa. Lo particular de cada proyecto está en su propio repo de coordinación.

Principio rector: los proyectos avanzan de forma autónoma y dependen lo menos posible del trabajo de David ([PROTOCOL.md](PROTOCOL.md#principio-rector)).

Zona horaria: `America/Buenos_Aires` (ART, UTC-3).

## Quién hace qué

| Quién | Qué hace |
| --- | --- |
| **David** | Fija prioridades, dice «arrancá» y decide lo que toca una regla de freno |
| **Claude Duet** | Coordina entre proyectos y mantiene esta capa igual en todos |
| **Proyecto de Claude**, uno por proyecto | Planifica con David; su hilo de coordinación reparte, comprueba y cierra los sprints |
| **Hilos de Claude Code** | Construyen o auditan, y cada uno mergea lo suyo |

Grok no participa en estos desarrollos (David, 2026-12-23). Gemini entra solo si David lo pide para algo puntual. Detalle en [PROTOCOL.md](PROTOCOL.md) §1.

## Proyectos

| Proyecto | Coordinación (privado) | Producto |
| --- | --- | --- |
| VXL Lighting | [vxl-coordinacion](https://github.com/theoriginalcustodian/vxl-coordinacion) | [vxl-lighting](https://github.com/theoriginalcustodian/vxl-lighting), [vxl-plataforma](https://github.com/theoriginalcustodian/vxl-plataforma) |
| Copiloto del Emprendedor | [copiloto-coordinacion](https://github.com/theoriginalcustodian/copiloto-coordinacion) | [copiloto-emprendedor](https://github.com/theoriginalcustodian/copiloto-emprendedor) (público) |
| DocuMed | [documed-ops](https://github.com/theoriginalcustodian/documed-ops) | [documed](https://github.com/theoriginalcustodian/documed) |
| Alquimistas del Éxito | [alquimistas-coordinacion](https://github.com/theoriginalcustodian/alquimistas-coordinacion) | [alquimistas-del-exito](https://github.com/theoriginalcustodian/alquimistas-del-exito) |

Por dónde se retoma cada uno: [projects/README.md](projects/README.md).

## Por dónde empezar

| Venís a | Leé |
| --- | --- |
| Trabajar en un proyecto | En su repo de coordinación, el issue de retomada, `PROYECTO.md` y la sección de `METODO-NUBE.md` que toca la tarea. No hace falta leer este repo |
| Coordinar entre proyectos | [INDEX.md](INDEX.md), después [PROTOCOL.md](PROTOCOL.md) §1 a §3 y §9 |
| Cambiar cómo se trabaja en todos | [metodo-nube/README.md](metodo-nube/README.md) |
| Saber quién es David y cómo hablarle | [memoria/david.md](memoria/david.md) |

## Estructura

```text
davids-brain/
  INDEX.md        qué hay y cuándo leerlo
  PROTOCOL.md     reglas generales
  metodo-nube/    original del método que copian los cuatro repos, y el control de copias
  memoria/        lo que todos los agentes tienen que saber de David y del negocio
  agents/         perfiles
  projects/       dónde se coordina y se retoma cada proyecto; el resto es historial
  reports/        cierres de trabajos sin repo de coordinación, e informes viejos
  logs/           historial
```

## Regla corta

Un trabajo tiene un solo dueño. Cada hilo trabaja en su rama, abre un PR y lo mergea con las pruebas en verde y la auditoría aprobada cuando la lleva. Lo que toca producción, seguridad, dinero, clientes o rigging espera a David, con las excepciones escritas en el `PROYECTO.md` de cada proyecto. Nada está hecho sin evidencia.
