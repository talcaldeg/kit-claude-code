---
name: contar-tokens
description: medir tokens y dónde se va el gasto de Claude Code (tokens.py) - tamaño de un archivo o texto, contexto fijo (CLAUDE.md, memorias, skills), consumo de las últimas sesiones y qué resultados pesaron más. Usar cuando pregunten cuántos tokens pesa algo, por qué se gasta tanto, cómo ahorrar o si conviene acortar un CLAUDE.md o una skill. NO aplica a precios de la API.
---

# Contar tokens

Herramienta: `tokens.py`, en la misma carpeta que este archivo
(`~/.claude/skills/contar-tokens/tokens.py`). Abajo, `tk` = `python "<esa ruta>"`.

Nunca estimar tokens de cabeza: se mide.

| Pregunta | Comando |
|---|---|
| ¿Cuánto pesa este archivo o texto? | `tk archivo f.md [--secciones]` |
| ¿Cuánto pago fijo en cada llamada? | `tk fijo` (CLAUDE.md, MEMORY.md, descripciones de skills) |
| ¿Cuánto gastaron mis últimas sesiones? | `tk sesiones --n 10` |
| ¿Qué infló esta sesión? | `tk sesion ultima` (los resultados de herramientas más pesados) |

## Cómo leer los números

- En Claude Code el gasto grande no es lo que se escribe sino **lo que se relee**: en cada llamada a la API va todo el contexto de nuevo (desde caché, más barato, pero acumulado). Un archivo de 10k tokens leído al principio de una sesión de 80 llamadas se paga 80 veces.
- `lee caché` alto con `ctx máx` alto = sesión demasiado larga. Remedio: `/clear` al cambiar de tema, `/compact` si sigue el mismo tema.
- `tk sesion` muestra qué entró al contexto: lecturas enteras de archivos grandes, salidas de comandos sin filtrar, páginas web completas. Esos son los hábitos que corregir.
- El contexto fijo (`tk fijo`) se paga en todas las llamadas de todas las sesiones: un CLAUDE.md de 3k tokens cuesta más al mes que casi cualquier tarea. Mantenerlo corto; lo que se usa rara vez va a una skill (su cuerpo se paga solo al invocarla, la descripción siempre).

## Para acortar un texto que lee el modelo

1. `tk archivo f --secciones` para ver qué sección pesa.
2. Sacar lo que el modelo ya hace por defecto, los ejemplos repetidos y las explicaciones históricas.
3. Volver a medir.
