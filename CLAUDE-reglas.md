<!-- kit-claude-code:inicio -->
## Ahorro de tokens (kit-claude-code)

Cada llamada a la API relee todo el contexto: lo que entra al chat se paga muchas veces.

- Ubicar antes de leer: Grep o Glob primero; Read solo del tramo (`offset`/`limit`), no del archivo entero si es largo.
- No releer un archivo que ya está en la conversación, salvo que haya cambiado.
- Salidas largas (logs, listados, extracciones) a un archivo temporal; al chat, el resumen o las líneas que importan (`| head`, `| tail`, filtros).
- Llamadas independientes, en paralelo en un mismo mensaje; comandos que dependen uno de otro, encadenados en uno solo.
- Trabajo mecánico largo (leer muchos archivos, resumir un libro, buscar en todo un repo) a un subagente con modelo barato (`model: haiku` para ubicar, `sonnet` para lo mecánico); al contexto principal vuelve solo la conclusión.
- PDF y EPUB nunca con Read entero: skill `pdf-epub`. Excel, Word y PowerPoint: skill `mirar-office`.
- Para estimar tokens, medir (skill `contar-tokens`), no calcular de cabeza.
- Respuestas cortas: el resultado primero, sin repetir lo pedido ni narrar cada paso.
- Al cambiar de tema, sugerir `/clear`; si la conversación ya es larga y sigue el mismo tema, `/compact`.
- Este archivo se mantiene corto: lo que se lee en cada sesión cuesta en cada sesión.
<!-- kit-claude-code:fin -->
