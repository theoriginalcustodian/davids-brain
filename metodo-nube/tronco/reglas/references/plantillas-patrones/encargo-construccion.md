# Plantilla: encargo de construcción semi resuelto

Cuándo: al encargar una construcción a una sesión o a un subagente cuyo modelo no es el de mayor capacidad del equipo. Quien encarga (el modelo de mayor capacidad) resuelve el diseño; quien construye implementa. Si un campo no se puede llenar, el diseño no está resuelto: se resuelve antes de encargar. Patrón P-16 del registro.

<!-- plantilla: encargo-construccion -->
- **Qué se construye:** una línea.
- **Punto exacto:** ruta:línea en el sha base, con el sha.
- **Firma:** la firma de lo nuevo o de lo que cambia (nombre, parámetros, retorno).
- **Qué no se toca:** archivos, comportamientos o perfiles que tienen que quedar igual, byte a byte si aplica.
- **Tests y resultado esperado:** cada caso con su entrada y su salida esperada.
- **Mutante que tiene que morir:** el cambio mínimo que los tests tienen que detectar.
- **Aceptación binaria:** la condición que se comprueba con un comando y da sí o no.
- **Decisiones ya tomadas:** lo que el encargo no deja abierto; si algo queda abierto, se nombra y se cierra por escrito antes del código.
<!-- fin plantilla -->
