# Plantilla: informe de cierre de sprint

Cuándo: al terminar un sprint. Es la segunda parte del archivo del sprint, después del handoff (`handoff-sprint.md`, con las mismas reglas de escritura) y bajo el título `## Informe: qué se hizo y qué se mejora`. Sirve para que el sprint siguiente salga mejor: ningún campo queda vacío, y si no hay nada se dice por qué. El bloque se copia con sus dos marcas.

Una mejora que cambia el método, un horario o el producto no se aplica desde el informe: va por su propio PR o issue, y el informe lo enlaza. No sale del seguimiento hasta que se aplica o se descarta.

Se valida, junto con el handoff, con `bash reglas/scripts/validar-contrato.sh cierre-sprint <archivo>`.

<!-- plantilla: informe-sprint -->
- **Resultado:** el objetivo contra lo logrado, en tres líneas, con las fechas de inicio y de fin.
- **Entregado:** cada entrega con su PR, el sha del merge y la prueba que lo confirma.
- **Quedó afuera:** lo previsto que no entró, por qué y a qué issue pasó.
- **Eficiencia:** por hilo o agente, inicio y fin, modelo, sub-agentes, consumo con su fuente, vueltas de auditoría y trabajo perdido o repetido. Lo que no se midió dice `sin dato` y por qué; no se estima.
- **Qué funcionó:** lo que conviene repetir.
- **Qué trabó o costó tiempo:** cada traba con lo que costó.
- **Mejoras propuestas:** numeradas, cada una con su área (proceso, agentes, entorno o producto), dueño, prioridad (alta, media o baja), issue o PR donde se hace y cómo se sabrá que funcionó.
- **Seguimiento de las mejoras anteriores:** cada mejora del informe anterior como aplicada, en curso, pendiente o descartada con su motivo. En el primer informe, `No aplica: es el primero`.
- **Prueba de lectura en frío:** quién la hizo, qué respondió mal o tuvo que preguntar, y qué se corrigió.
<!-- fin plantilla -->
