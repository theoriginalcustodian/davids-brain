# Negocio: H&C AI Automation

Misma regla que `memoria/david.md`: solo lo dicho o confirmado por David, con fuente y fecha. Sin nombres de clientes, montos ni datos de pacientes.

## La agencia

- Agencia de orquestación de IA que desarrolla con Claude Code y agentes especializados. [David a Claude, al 2026-12-19]
- Tiene un piloto con un estudio contable y más estudios en conversación. [David a Claude, al 2026-12-19]

## Stack

Cómo se combinan estas piezas en una app: `memoria/arquitectura.md`.

- Claude Code como interfaz principal de desarrollo. [David a Claude, al 2026-12-19]
- n8n para automatizaciones, Supabase como backend principal, Temporal para orquestación de agentes. [David a Claude, al 2026-12-19]
- Graphity para memoria de agentes (graph RAG). Reemplaza a Zep, que figuraba acá. [David a Claude, 2026-12-23]
- ElevenLabs para agentes de voz. [David a Claude, al 2026-12-19]
- Hetzner para infraestructura propia. [David a Claude, al 2026-12-19]

## Productos

- ARCA: gestión fiscal para estudios contables argentinos, integrada con AFIP. Producto insignia. [David a Claude, al 2026-12-19]
- Graphity: memoria en grafo bitemporal, propia. La usan `documed` y `copiloto-emprendedor`. [David a Claude, al 2026-12-19]
- Plantillas de infraestructura propia multi-tenant, clonables por cliente. [David a Claude, al 2026-12-19]
- Proyectos coordinados en este repo: VXL, Copiloto Emprendedor, DocuMed y Alquimistas del Éxito (ver `INDEX.md`).

## Prioridades vigentes

- Las tres prioridades de código (diciembre de 2026): DocuMed, VXL y Copiloto Emprendedor. [David a Claude Duet, 2026-12-19]
- Pasar la operación a la nube de a poco, delegando la coordinación en Claude Duet, empezando por esos tres. [David a Claude Duet, 2026-12-19]
- Claude coordina y mergea en los cuatro proyectos y en `davids-brain`. Grok queda fuera de estos desarrollos. [David a Claude, 2026-12-23]
