---
name: checkpoint
description: Escribe un snapshot ejecutivo del estado actual del trabajo a memory/checkpoints/ del proyecto activo. Triggers - "/checkpoint", "snapshot esto", "guardá el estado", "dejá registro", "pausemos", "voy a parar", "se me acaban los creditos", "antes de pausar guardá", "marcá un hito". Aplicar también AUTOMÁTICAMENTE tras cada wave en sprints multi-componente, hitos significativos en sesiones >2h, y SIEMPRE antes de invocar /programa-job para retomar trabajo. Lee el pattern canónico de ~/.claude/pattern_checkpoint_resume.md.
---

# /checkpoint — Snapshot del estado actual

> **En la nube:** los checkpoints van en la carpeta que dice `PROYECTO.md` §11. El protocolo está en
> `reglas/references/checkpoint-protocol.md` y `reglas/pattern_checkpoint_resume.md`. El registro entre sesiones de la PC
> (`breadcrumbs`) no existe: ese paso se saltea. Lo que pida `gh pr` o `gh issue` se hace con `gh api` (`BUZON.md`).
>
> **Un checkpoint es de una sesión.** Al cerrar o pausar un sprint se escribe además el archivo de `sprints/`
> (`METODO-NUBE.md` §«Cierre de sprint»), que es el que lee quien retoma.

Escribe un snapshot ejecutivo del trabajo actual en memory/checkpoints/ (o memoria/checkpoints/ si ese es el path del proyecto). Antes de ejecutar, leé `~/.claude/references/checkpoint-protocol.md` para el protocolo completo de 8 pasos, estructura del checkpoint, y comportamiento automático.
