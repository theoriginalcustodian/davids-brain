---
name: leccion-a-regla
description: Convierte una intervención del operador, una lección o un error repetido en un patrón ejecutable (disparador observable + producto obligatorio + nivel de exigencia + prueba contra el caso raíz) y lo da de alta en el registro de patrones. Triggers - "/leccion-a-regla", "convertí esto en regla", "que esto no dependa de mí", "hacelo patrón", "que el sistema lo haga solo", "cierre de jornada con lecciones", "qué intervenciones mías cambiaron el rumbo". Aplicar también al CIERRE de una jornada o de un sprint en que el operador corrigió el rumbo al menos una vez. NO usar para preferencias de estilo ni para hechos de un solo proyecto que no se repiten (eso va a la memoria del proyecto).
---

# /leccion-a-regla — De intervención a patrón ejecutable

Método completo: `~/.claude/INL_METODOLOGIA.md`, sección «De intervención a patrón ejecutable». Plantillas, registro y validador: `~/.claude/references/plantillas-patrones/` y `~/.claude/scripts/validar_plantilla.py`.

No llama a ningún modelo ni lanza sub-agentes: es trabajo de la sesión que lo invoca.

## Pasos

1. **Listar las intervenciones.** Releer la jornada (o el sprint) y anotar cada vez que el operador cambió el rumbo: una pregunta que achicó el problema, un criterio nuevo, un «esto no se hace», una corrección de método. Una línea por intervención, con su frase textual.
2. **Filtrar.** Para cada una: ¿se puede repetir en otro contexto? Si es un hecho de un solo proyecto, va a la memoria del proyecto o a su archivo de criterios (`criterio-operador`), no al registro.
3. **Buscar si ya existe.** Leer `REGISTRO_PATRONES.md`. Si un patrón existente la cubre y no se disparó, el problema es su nivel de exigencia: subirlo un nivel, no crear otro patrón.
4. **Escribir la ficha** con la plantilla `ficha-patron`. El disparador tiene que ser un evento que un script o una sesión detecten sin juicio propio. Si no se encuentra un disparador observable, decirlo: queda como texto y se anota como límite.
5. **Elegir el nivel de exigencia más fuerte que sea barato:** 1 texto · 2 plantilla con campos obligatorios · 3 validador · 4 bloqueo automático (hook). Un hook nuevo es una decisión del operador y obliga a actualizar `~/.claude/HARNESS.md` en la misma operación.
6. **Probar contra el caso raíz.** Correr el mecanismo sobre el material original del caso y pegar el resultado en la ficha. Si no lo habría atrapado, rehacer el disparador o descartar el patrón.
7. **Dar de alta y validar:**
   ```
   python -I -X utf8 ~/.claude/scripts/validar_plantilla.py ~/.claude/references/plantillas-patrones/REGISTRO_PATRONES.md
   ```
8. **Informar al operador** en una tabla corta: intervención → patrón → nivel → resultado de la prueba. Incluir las que no se convirtieron y por qué.

## Reglas

- **Capas:** lo genérico va al registro global; lo de dominio o de cliente, al proyecto. Nunca nombres de clientes ni datos de un proyecto en el registro global.
- **Sin inflar:** un patrón que no se dispara en dos sprints seguidos se revisa y, si no sirve, pasa a «retirado» (no se borra).
- **Cambios al `CLAUDE.md` global:** sólo con orden del operador; una línea con su disparador; el caso raíz y el detalle van en `INL_METODOLOGIA.md`.
- **Medida general:** cuántas veces por sprint el operador tuvo que hacer la pregunta que achica el problema. Anotarla al cierre.
