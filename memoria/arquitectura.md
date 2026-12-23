# Arquitectura habitual

Punto de partida de lo que David desarrolla. Leelo antes de elegir la arquitectura de una app nueva o de cambiar la de una existente.

**No es una regla sin excepciones.** David dijo «suelo trabajar» y «por lo general». Apartarse es una decisión de arquitectura: se le presenta con el motivo antes de hacerlo (`PROTOCOL.md` §6). Lo que una app hace distinto se anota en su propio repo.

## Los cuatro pilares

Según David, todo lo que desarrolla tiene estos cuatro. [David, 2026-12-23]

| Pilar | Qué se usa | Blueprint |
| --- | --- | --- |
| Base de datos | Un Supabase self-hosted | [supabase-self-host-blueprint](https://github.com/theoriginalcustodian/supabase-self-host-blueprint) |
| Backend | Uno, con Temporal | [Temporal](https://github.com/theoriginalcustodian/Temporal) |
| Graph RAG | Uno. **Motor por defecto sin confirmar:** Graphity o Zep | [graphity-memory](https://github.com/theoriginalcustodian/graphity-memory), si es Graphity |
| Frontend | Uno | Sin identificar |

## Infraestructura

- **Servidores:** por lo general, Hetzner. [David, 2026-12-23]
- **Backups:** Backblaze. [David, 2026-12-23]
- **Capa común** (observabilidad, backups, manejo de secretos, controles): [fleet-platform](https://github.com/theoriginalcustodian/fleet-platform). Los otros blueprints llevan una copia en `platform/`, que no se edita ahí: se cambia en el original. [README de `fleet-platform`, leído el 2026-12-23]

## Cómo se usa

1. Una app nueva parte de los blueprints; no se arma de cero lo que ya resuelven. David dijo que todos están en GitHub. [David, 2026-12-23]
2. Versiones, comandos y configuración se leen en cada blueprint. No se copian acá, porque cambian allá.
3. Antes de dar por hecho el backup de una app se comprueba a dónde va. Los blueprints admiten Backblaze, pero no todos sus scripts apuntan ahí: `backup/backup.sh` de `fleet-platform` (versión 1.7.0) sube a Hetzner Storage Box. [Leído el 2026-12-23]
4. Acá no van claves, direcciones de servidores ni datos de clientes.

## Sin confirmar por David

- Si el motor de graph RAG por defecto es Graphity o Zep. `memoria/negocio.md` nombra a Zep para la memoria de agentes; `metodo-nube/tronco/reglas/STACK.md` pone a Graphity como estándar.
- Cuál es el blueprint de frontend, si existe.
- Que los cuatro repos enlazados sean los que considera sus blueprints. Se identificaron por su contenido y por lo que ya citaba este repo.

Fuente de las líneas marcadas «David, 2026-12-23»: mensaje suyo en el proyecto David Brain, 19:07 ART.
