# STACK.md — Convenciones del stack habitual

> Convenciones ligadas a tecnologías concretas. Aplican **cuando el proyecto usa ese stack**, no universalmente. El `CLAUDE.md` global es agnóstico; esto es la capa de stack común.
> Lo específico de un proyecto (nomenclatura, ADRs, constitución) vive en el `CLAUDE.md` del proyecto.

Stack habitual: **n8n + Supabase self-hosted + Next.js 14 + TypeScript**, con **Graphity** (drop-in replacement de Zep Cloud) para memoria semántica. Servicios autohospedados sobre **Hetzner Cloud + Ubuntu 24.04 + Docker + Caddy**.

---

## TypeScript / Node

- `strict: true` — no negociable. Sumar `noUncheckedIndexedAccess` y `exactOptionalPropertyTypes` cuando el proyecto lo permita.
- **ESM** por default en proyectos nuevos; CJS solo cuando legacy lo fuerce.
- **ESLint + Prettier** el Día 0, configuración compartida entre proyectos cuando sea posible.

## Testing (stack)

- **Vitest** (ESM-first, paralelo) para unidad/integración; **Playwright** para E2E.

## Logging (stack)

- **Pino** (JSON-first, alto throughput) preferido; Winston solo si legacy ya está montado.

## Deployment (stack)

- Scripts de deploy en `scripts/deploy-*.{sh,mjs}`, idempotentes (stop+rm+run con nombre fijo, `apt install` idempotente, etc.).
- **Cache differential en CDN/server estático:** `index.html` con `Cache-Control: no-cache, must-revalidate`; `/assets/*` con hash en filename → `Cache-Control: public, max-age=31536000, immutable`. Aplica a Caddy, Nginx, Cloudflare Pages, Vercel. Sin esto, se sirven HTMLs cacheados que referencian bundles obsoletos tras deploy.

---

## n8n

- Versiones de referencia: Postgres v2.6, HTTP Request v4.4, Execute Workflow v1.1.
- Auth de webhooks vía `httpHeaderAuth` a nivel de trigger (401 rápido, no consume unidades de ejecución).
- Preferir sub-workflows (`executeWorkflow`) sobre duplicar lógica.
- No XML/SOAP directo — siempre middleware o SDK encapsulado (patrón A-1).
- **Nunca confiar en los defaults de los nodos** — configurar explícitamente todo parámetro que controle comportamiento.

> Anti-patterns recurrentes de n8n + APIs externas (P-1..P-8) y el pre-flight checklist: viven en el `CLAUDE.md` del proyecto que los usa (p. ej. ARCA), por ser específicos de dominio.

## Frontend (Next.js)

- Desktop-first cuando los usuarios típicos trabajan en PC.
- `shadcn/ui` + `TanStack Table v8` + `Zod` (validación cliente antes de INSERT a DB).
- Realtime-first cuando el UX lo permite.
- Banners de homologación/dev prominentes cuando el entorno no es prod.

## Memoria semántica (Graphity / Zep)

- **Default: Graphity self-hosted** — drop-in replacement de Zep Cloud, API `/api/v2/*` 1:1. El SDK oficial Zep apunta cambiando solo `base_url`. Repo: `C:\Proyectos\Claude\Claude code\Graphity` · imagen `ghcr.io/<user>/graphity-memory:<semver>` · stack Graphiti + Neo4j 5.26 + Postgres 16 + FastAPI + Caddy.
- Zep/Graphity es infra cognitiva, no feature opcional — C-3 Exocórtex aplicado en todos los proyectos que usan memoria semántica.
- **Grafo bitemporal:** aislamiento estricto Standalone Graph (institucional) vs User Graph (operador humano).
- `david_brain` global como exocórtex personal transversal.
- Episodios con `user_id` y `group_id` explícitos.
- **Ingesta asíncrona** obligatoria (`waitForSubWorkflow: false` en n8n; `await` fire-and-forget en código) — event-driven.
- **Ontología declarada**, nunca implícita.
- Compliance metadata: solo escalares, cap ~10 keys, arrays → CSV.
- **Seguridad Graphity**: API keys hasheadas bcrypt en Postgres (key-per-tenant); rate limiting 4 capas (Caddy IP + Caddy auth + FastAPI per-key + FastAPI per-tenant); audit log retention 30d.

## Supabase

- **Default: self-hosted vía blueprint canónico.** Repo: `C:\Proyectos\Claude\Claude code\supabase-self-host-blueprint`. Bootstrap < 30 min wall desde `git clone` hasta smoke OK.
- **1 VPS = 1 proyecto.** Sin multi-tenant a nivel infra. Aisla blast radius, simplifica DNS y secrets, evita coupling cross-tenant.
- **Versiones pinneadas** en `docker/VERSIONS.lock` — nada de `:latest`. Target Postgres 17.6 (matchea cloud Supabase para evitar drift de comportamiento en migraciones).
- **Extensions canónicas**: `pg_net`, `vector` (pgvector), `supabase_vault`, `pgcrypto`, `uuid-ossp`. Extensions adicionales (`postgis`, etc.) van en migración del proyecto consumidor, no en el blueprint.
- **RLS obligatorio** en esquemas multi-tenant lógicos (`public`). Sin RLS → bloquear merge.
- **Studio NO expuesto público** — basic auth + IP whitelist en Caddy, o SSH tunnel.
- **Secretos**: passwords de terceros encriptados (`pgcrypto`), `VAULT_ENC_KEY` master nunca en `pg_dump`, JWT generado por proyecto.
- **Backups Day 0**: `pg_dump` diario → Hetzner Storage Box; restore probado mensualmente.
- **Triggers solo en tablas de entrada** (`*_solicitudes` o equivalente); nunca en tablas de salida (provoca bucles infinitos — patrón conocido como bug G6).
- **Tipos generados** con `supabase gen types typescript` en CI; commit del archivo + check de drift en PR.

---

## Self-hosted infra (Hetzner + Docker + Caddy)

Patrón cross-servicio aplicable a Supabase, Graphity y cualquier futuro stack autohospedado del operador.

- **Sustrato**: VPS Hetzner Cloud + Ubuntu 24.04 LTS + Docker Compose.
- **TLS automático**: Caddy + Let's Encrypt. Cero HTTP en producción, cero certs manuales.
- **Backups Day 0**: `pg_dump` / `neo4j-admin dump` + cifrado (`age` cuando aplique) → S3-compatible vía `rclone` (Hetzner Storage Box, Backblaze B2, etc.). Restore probado periódicamente.
- **Template-as-code**: `.env.template` versionado (placeholders) + scripts idempotentes (`provision.sh`, `bootstrap.sh`, `rotate-secrets.sh`, `backup.sh`, `restore.sh`, `smoke-test.sh`, `upgrade.sh`). Cero side effects acumulables al correr N veces.
- **Snapshots Hetzner OS-hardened** como atajo operativo: el repo es la fuente de verdad; el snapshot se regenera desde el repo, no al revés.
- **Variables tres niveles**: `.env.template` (repo) + `.env.<project>` (disco operador, gitignored) + `/opt/<service>/.env` (VPS).
- **CI gates obligatorios**: `shellcheck` en `scripts/`, `markdownlint` en `docs/`, `gitleaks` pre-commit, `docker compose config` validation.
- **Rollback plan documentado** para cada operación destructiva (upgrade stack, restore backup, rotate keys).

### Repos canónicos del operador (cuándo clonar cuál)

| Repo | Para qué |
|---|---|
| `C:\Proyectos\Claude\Claude code\supabase-self-host-blueprint` | Cuando un proyecto nuevo necesita Supabase autohospedado |
| `C:\Proyectos\Claude\Claude code\Graphity` | Cuando un proyecto necesita memoria semántica (Graphity / Zep) autohospedada |
