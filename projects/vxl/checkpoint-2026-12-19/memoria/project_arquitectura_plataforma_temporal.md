---
name: project-arquitectura-plataforma-temporal
description: Decisiones de David del 2026-12-18 para el sprint del #165 — plan aprobado, Plan v1 + Temporal, un solo VPS en contenedores, IA con supervisión mínima, autohealing; ejecución empieza el 2026-12-19
metadata:
  type: project
---

David, 2026-12-18 («sí va con todo pero no arranques nada ahora»), sobre el plan `docs/investigacion/2026-12-18_plan_sprint_mvp_plataforma.md`:
- **Plan aprobado (G0)** y Plan v1 aceptado (Supabase self-host + Next.js + agentes en Python).
- **Autonomía:** mergear PR con tests en verde y desplegar al VPS de pruebas sin preguntar. **Tope de API US$20** en el sprint.
- **Cambio: Temporal como backend de los procesos agénticos** (robustez y trazabilidad). Dudaba de si hace falta; mi recomendación
  fue sumarlo, en lugar de la cola en Postgres.
- **Un solo VPS con todo en contenedores** en el MVP, armado para separar después en VPS individuales.
- **Plataforma basada en IA:** la IA hace la mayor parte del trabajo, con supervisión humana mínima.
- **Autohealing agéntico:** quiere sumar el sistema que ya tiene diseñado.
- **Arquitectura completa (David, 2026-12-19):** los blueprints que ya tiene más el frontend: `Temporal`,
  `supabase-self-host-blueprint`, `fleet-platform` y Graphity (graph RAG, repo `graphity-memory`). De `copiloto-emprendedor`
  solo se extrae lo ya construido que ahorre tiempo; no es la base.
- **RAG (revisado 2026-12-19):** el blueprint de Supabase instala la base (pgvector, búsqueda híbrida con RRF, RLS por cliente,
  `scripts/setup-rag.sh`). El «RAG fusion» completo (respuesta con citas, control de suficiencia y de invención, `corpus-kit`)
  está en otro repo, `supabase-mcp-rag-platform`, con los prompts escritos para el dominio fiscal: hay que adaptarlos.
- **Dos etapas, SIN Docker local (David, 2026-12-19, corrige lo anterior del mismo día):** el código se escribe en esta PC, se
  despliega y se prueba en los contenedores que ya existen en sus VPS. La infraestructura propia (VPS, dominio) es la segunda etapa.
- **Clave SSH del proyecto:** creada y cargada; vive solo en la PC de David.
- **VPS mirados el 2026-12-19 (solo lectura). Ninguno está en producción ni abierto a usuarios: todo es desarrollo (David, 2026-12-19):**
  - `unreal-copilot` (8 GB, ~4 disponibles, sin swap): Temporal 1.29. Corre el copiloto y DocuMed. Propuesta: namespace propio y
    nuestros contenedores con tope de memoria.
  - `fusion` (8 GB, ~4 disponibles, 16 GB de disco libres): Supabase del blueprint con el esquema `rag`. Lo usan el
    copiloto (`uc_factory`) y DocuMed (`documed`). Propuesta: esquema y buckets propios. Auth es una sola por instancia:
    no cambiar su configuración global.
  - `graphity` (se entra desde `unreal-copilot`; 8 GB, ~3,6 disponibles): Graphity sano. Propuesta: tenant propio, más adelante.
  - `alquimistas` (4 GB): sin lugar. No usar los de Arca.
- **Sprint INICIADO por David el 2026-12-19** («inicia»).
- **ADR-018 ACEPTADO por David el 2026-12-19 (G1, PR #171):** base, login y archivos propios y mínimos en `unreal-copilot`, sin usar
  `fusion` (allí el registro está desactivado para todo el servidor y la clave de archivos abre todos los proyectos). Chat por
  espera larga, sin streaming.

**Why:** la visión es una plataforma agéntica de diseño que opere casi sola.

**How to apply:** en el ADR-018 y los inventarios A y B (mergeados, #169 y #170) está lo vigente. Origen: 1) inventario de lo reusable de los cuatro blueprints y de `copiloto-emprendedor`
(agentes en Python sobre Temporal y autohealing: `docs/copiloto-emprendedor/Manejo de errores/` 04, 06 y 07, que según su doc del
2026-08-01 ya abrió un PR de punta a punta); 2) actualizar el plan; 3) ADR-018. El L3 SRE de Arca es anterior y está atado a n8n.
Los datos personales no van en el historial de Temporal: solo ids.
Ver [[project-plataforma-clientes]] y [[project-disenador-guia-cliente]].
