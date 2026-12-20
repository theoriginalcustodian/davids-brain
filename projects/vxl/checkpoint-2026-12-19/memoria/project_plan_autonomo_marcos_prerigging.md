---
name: project-plan-autonomo-marcos-prerigging
description: Plan vigente del trabajo autónomo (marcos inclinables + pre-rigging): dónde está, permisos y cómo retomarlo
metadata:
  type: project
---

Desde el 2026-12-08 Claude trabaja en modo autónomo hasta terminar marcos inclinables y pre-rigging.
**Plan y estado por etapa (E0 a E10):** `docs/investigacion/2026-12-08_plan_marcos_inclinables_y_pre_rigging.md`
(en `main` una vez mergeado; antes, rama `docs/investigacion-marcos-inclinables`). Leerlo antes de seguir: tiene
todas las decisiones de David, las condiciones de parada y la tabla «Estado».

Permisos que dio David para este trabajo (no generalizarlos a otros): mergear mis PR con validate y pytest en
verde, de a una etapa; tomar el siguiente ADR libre; probar en MA3 onPC solo en un show nuevo de pruebas; sumar
numpy y scipy. A MA2 no se envía nada.

Decisiones de dominio: [[project-marcos-inclinables]] y [[project-pre-rigging]] (pre-rigging: truss H52V/BOX-52V,
motores de 2000 kg, truss rectos independientes, show colgado con motores o eslingas, puntos del venue cargados o
propuestos, admite kinetics). Eléctrico: 380 V trifásica, térmicas curva C de 25 A, 4 motores por térmica en orden.

Show de pruebas de MA3 de este trabajo: **«pruebas marcos inclinables»** (copia de «pruebas truss prolyte»); es el
único que puedo tocar y guardar. Convención del MArker y trampas de la consola: `grandma3/notes.md` y
`docs/GUIA_MARCOS.md` §8. Estado al 2026-12-09: E0 a E10 y E12 hechas (#66, #67); E11 con spec y rider (#68, #69). Falta solo la programación MA3 de la E11, bloqueada por David (show nuevo: pasos en `docs/investigacion/2026-12-09_pendientes_david.md`, #71).

**Why:** David pidió definir todo de una vez para que el trabajo termine sin su intervención.
**How to apply:** al retomar, leer el plan, mirar la tabla «Estado» y seguir por la primera etapa no hecha.
