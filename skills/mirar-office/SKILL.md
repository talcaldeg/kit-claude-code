---
name: mirar-office
description: mirar Excel, CSV, Word y PowerPoint con pocos tokens (mirar.py) y renderizar PDF, Office o HTML a PNG para revisarlos a ojo. Usar SIEMPRE que haya que leer, buscar o revisar un .xlsx, .csv, .docx o .pptx, o mirar cómo se ve un documento o página generada. NO aplica a crear o editar Office (skills docx, xlsx, pptx) ni a PDF/EPUB como texto (pdf-epub).
---

# Office con pocos tokens

Herramienta: `mirar.py`, en la misma carpeta que este archivo
(`~/.claude/skills/mirar-office/mirar.py`). Abajo, `mo` = `python "<esa ruta>"`.

**Nunca Read sobre un .xlsx, .docx o .pptx, ni volcar una planilla entera con pandas al
chat.** Primero la forma, después solo lo que interesa.

## Planillas (xlsx, xlsm, csv)

1. `mo planilla f.xlsx` - cada hoja con su tamaño, encabezados y 5 filas. Con esto se sabe qué columnas hay.
2. `mo planilla f.xlsx --hoja Ventas --cols "fecha|monto|cliente" --buscar "ACME"` - solo esas columnas y las filas que calzan.
3. Para cálculos (sumas, agrupaciones, cruces), escribir un `.py` con pandas que imprima **solo el resultado**, no el DataFrame.
4. Muchas filas para revisar: `--out f.tsv` y Grep sobre ese archivo.

Lee valores calculados, no fórmulas. Para ver fórmulas, openpyxl sin `data_only` en un script propio.

## Word y PowerPoint

- `mo word f.docx` - párrafos numerados (marca los títulos); `--buscar "regex"` para ubicar; `--parrafos 40-80` para un tramo; `--tablas` para las tablas.
- `mo pptx f.pptx --laminas 1-5 [--notas]` - texto y tablas de cada lámina.

## Mirar cómo se ve

`mo ver archivo [--paginas 1-6] [--dpi 60] [--hoja-contacto] [--dir carpeta]` y después Read del PNG.

- `--hoja-contacto` junta todas las páginas en una sola imagen: una sola lectura de imagen en vez de seis. Es lo más barato para revisar un documento completo.
- 50-70 dpi bastan para revisar diagramación; 120-150 solo para leer letra chica.
- Sirve para PDF, EPUB, Word, PowerPoint, Excel y HTML. Office necesita LibreOffice (o, en Windows, Microsoft Office + `pip install pywin32`). HTML necesita `pip install playwright` y `python -m playwright install chromium`.
- Antes de entregar un documento, una presentación o una página generada, mirarla así al menos una vez: los errores de diagramación (texto que se sale, láminas vacías, tablas cortadas) no se ven en el texto.

## Crear o editar

Para producir Word, Excel o PowerPoint con buen formato, las skills oficiales `docx`, `xlsx` y
`pptx` (plugin `document-skills` de Anthropic). Después de generar, revisar con `mo ver`.
