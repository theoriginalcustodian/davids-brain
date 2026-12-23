# Plantilla: informe de un error o de un conteo de errores

Cuándo: todo informe que traiga un conteo o una etiqueta de errores («N errores de tipo X») y lo presente como riesgo o proponga un mecanismo. Una ficha por clase de error. Técnica completa: `~/.claude/INL_METODOLOGIA.md`, «Técnica para resolver errores».

Copiar el bloque de abajo. «Nada» es una respuesta válida en «Intervención mínima».

<!-- plantilla: informe-error -->
- **Error:** qué se observó y cuántas veces, sobre qué total.
- **Origen:** en qué capa nace, y contra qué caso gemelo que salió bien se comparó.
- **Mecanismo:** qué pasó a qué, exactamente, y en qué contexto.
- **Clase de la causa:** si el origen es una lista (léxico, expresión regular, conjunto de valores admitidos): qué clase de la lengua o del dominio representa, cuántas formas tiene completa según una fuente externa (gramática, norma, catálogo) y cuántas faltan. La intervención completa la clase entera de una vez, nunca la forma del caso (P-17). Si el origen no es una lista: «no aplica».
- **Qué sostiene el resultado:** el elemento que de verdad decide, y si el error lo toca.
- **Casos:** en cuáles se parte y cuáles son inocuos.
- **Frecuencia real:** cuántas veces ocurre el caso dañino en el uso real.
- **Se delata solo:** si el resultado queda incoherente y dónde se vería.
- **Intervención mínima:** qué cubre el residuo.
- **Verificación:** con qué cosa existente se comprobó y cuánto marcaría de más.
<!-- fin plantilla -->
