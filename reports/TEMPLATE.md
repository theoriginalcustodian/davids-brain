# Informe de cierre: <proyecto>, franja YYYY-MM-DD HH:MM-HH:MM ART

Copiá este archivo a `reports/YYYY-MM-DD-<project>.md` en la revisión de `T+05:20`. Reglas en `PROTOCOL.md` §10.

```yaml
project: vxl | copiloto-emprendedor | documed | alquimistas-del-exito
slot: "YYYY-MM-DD HH:MM-HH:MM ART"
author: grok-<proyecto>
cubre_desde: <informe anterior de este proyecto, o "inicio">
estado_franja: cerrada | incompleta
```

## 1. Resumen

Dos o tres líneas: qué avanzó, qué se trabó y qué necesita David.

## 2. Qué hizo cada agente

Una línea por entrega, con su evidencia. Lo que no tiene evidencia lleva `sin evidencia`. Si un agente no dejó mensaje de cierre, escribí `sin reporte`.

### Grok (bot de proyecto y `Coordinador`)

- Hecho: … (evidencia: …)

### Claude (Claude Code y Claude Duet)

- Hecho: … (evidencia: PR, prueba corrida y resultado)
- Fuera de franja: … (evidencia: …)

### Gemini

- Hecho: … (evidencia: …)

## 3. PRs de la franja

| PR | Repo | Autor | Estado | Quién mergeó | Prueba o evidencia |
| --- | --- | --- | --- | --- | --- |
| #… | … | … | abierto / mergeado / cerrado | … | … |

## 4. Bloqueos

- Bloqueo: … · dueño: … · qué lo destraba: …

Si no hay, escribí `Ninguno`.

## 5. Decisiones pendientes para David

- Decisión: … · por qué ahora: … · opciones: … · recomendación: …

Si no hay, escribí `Ninguna`. Registrar una decisión acá no la aprueba.

## 6. Handoff a la franja siguiente

- Próxima franja de este proyecto: YYYY-MM-DD HH:MM ART
- Queda abierto: …
- Primer paso sugerido y dueño: …

## 7. Comprobación

- [ ] Cada PR, commit o mensaje citado existe (enlace o ruta comprobada).
- [ ] Sin datos ni claves de clientes ni datos de pacientes.
- [ ] El PR del informe toca solo este archivo.
