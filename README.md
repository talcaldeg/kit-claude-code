# Kit para Claude Code

Le enseña a Claude Code a gastar menos tokens y a trabajar bien con PDF y EPUB: leerlos por
partes en vez de enteros, buscar dentro, sacar tablas, leer escaneados (OCR), unir, partir,
comprimir, llenar formularios y crear libros EPUB desde un texto.

## Cómo instalarlo

Abra Claude Code y pegue esto:

```text
Lee https://raw.githubusercontent.com/talcaldeg/kit-claude-code/main/INSTALAR.md y sigue esas instrucciones para instalar el kit.
```

Claude hace el resto y le avisa cuando termine. Después, cierre y vuelva a abrir Claude Code.

## Qué trae

| Archivo | Para qué |
|---|---|
| `skills/pdf-epub/` | La skill y su script `pdfepub.py` |
| `CLAUDE-reglas.md` | Reglas de ahorro de tokens que se agregan a sus instrucciones globales |
| `INSTALAR.md` | Los pasos que sigue Claude Code |

## Ejemplos de uso

- «Resume el capítulo 3 de este PDF»
- «¿En qué página de este libro habla de X?»
- «Este PDF está escaneado, sácale el texto»
- «Haz un EPUB con este texto y esta portada»
- «Une estos tres PDF y comprime el resultado»

Requiere Python 3.9 o más nuevo. Funciona en Windows, macOS y Linux.
