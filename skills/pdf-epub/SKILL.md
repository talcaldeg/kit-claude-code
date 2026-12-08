---
name: pdf-epub
description: leer, editar y crear PDF y EPUB gastando pocos tokens (pdfepub.py). Usar SIEMPRE que haya un .pdf o .epub de por medio - leer, buscar, resumir, citar, OCR, tablas, unir, partir, comprimir, reemplazar texto, formularios, metadatos, corregir un libro - o cuando pidan hacer un EPUB o libro digital desde un texto o Markdown. NO aplica a crear un PDF con diseño desde cero.
---

# PDF y EPUB con pocos tokens

Herramienta única: `pdfepub.py`, en la misma carpeta que este archivo
(`~/.claude/skills/pdf-epub/pdfepub.py`). Abajo, `pe` = `python "<esa ruta>"`. `pe -h` trae
todos los comandos. En EPUB la unidad es el capítulo (`--cap 2-4`); en PDF, la página
(`--paginas 1-3,7,10-`).

**Nunca usar la herramienta Read sobre un PDF o EPUB entero**: carga todas las páginas al
contexto y es lo que más tokens gasta. Siempre `pe`.

## Leer: ubicar primero, leer después

1. `pe info f` - tamaño, páginas o capítulos, metadatos; avisa las páginas sin texto (escaneado: ir a `ocr`).
2. `pe indice f` - tabla de contenidos con su página o capítulo. Con esto se elige el tramo.
3. `pe buscar f "patron" [-C 80] [--max 30] [--regex]` - una línea por coincidencia, con página o capítulo. Es lo más barato para "¿dónde dice X?".
4. `pe texto f --paginas 12-14` o `--cap 5` - solo el tramo. Corta en 6.000 caracteres y lo avisa.

Reglas:
- Nunca `texto` sin rango sobre un libro entero hacia el chat. Para resumir un libro completo: `pe texto f --out /tmp/libro.txt` y encargar el resumen a un subagente con modelo barato (Haiku o Sonnet), que lea el archivo por partes.
- Tablas: `pe tablas f --paginas 4` (salen en TSV). No reconstruirlas desde `texto`.
- Escaneado: `pe ocr f --paginas 1-3 [--idioma spa]`; `--buscable salida.pdf` deja un PDF con texto para después usar `buscar`.
- Mirar el diseño: `pe ver f --paginas 1,5 --dpi 70 --dir <carpeta>` y Read del PNG. 60-80 dpi basta para revisar; 150 solo para letra chica.

## Editar (siempre a un archivo de salida)

| Necesidad | Comando |
|---|---|
| Unir / extraer / borrar / rotar páginas | `pe unir out.pdf a.pdf b.pdf`, `pe extraer f out --paginas 1-3`, `pe borrar f out --paginas 2`, `pe rotar f out --paginas 1 --grados 90` |
| Bajar peso | `pe comprimir f out [--dpi 120]` |
| Metadatos (PDF o EPUB) | `pe meta f out --titulo --autor --idioma --asunto --editorial` |
| Reemplazar o censurar texto | `pe reemplazar f out "viejo" ["nuevo"] [--regex] [--simular]` |
| Formularios | `pe campos f`, después `pe llenar f out campo=valor ...` |
| EPUB: edición libre | `pe desarmar libro.epub carpeta`, editar con Grep/Edit, `pe armar carpeta out.epub`, `pe validar out.epub` |

- `reemplazar` en PDF es censura real (el texto viejo desaparece) y escribe el nuevo encima en Helvetica. No reacomoda la línea. Siempre `--simular` primero y después `ver` de una página afectada.
- `reemplazar` en EPUB toca solo texto, nunca etiquetas, y no cruza `<em>`: para eso, `desarmar` + Grep.
- `armar` escribe `mimetype` primero y sin comprimir; un zip hecho a mano rompe el EPUB.

## Crear un EPUB

`pe crear libro.epub texto.md --titulo "Título" --autor "Autor" [--portada portada.jpg] [--idioma es]`

- Entrada: uno o más `.md`/`.txt`, o una carpeta (los toma en orden alfabético).
- Cada `# Título` abre un capítulo y entra al índice. Acepta `##`, `###`, `**negrita**`, `*cursiva*`, `> cita`, listas y `---` como separador de escena.
- Desde Word o PDF: primero pasar a texto (`pe texto f --out libro.md`, o `pandoc libro.docx -t markdown -o libro.md` si pandoc está instalado), ordenar los `#` de capítulo con Edit y recién ahí `crear`.
- Al terminar: `pe validar libro.epub` y `pe ver libro.epub --paginas 1-3` para mirarlo.

## Si algo falla

- PDF cifrado o dañado: `qpdf --decrypt f out.pdf` o `qpdf f reparado.pdf` (si qpdf está instalado).
- Falta una librería: `pip install pymupdf lxml pdfplumber pytesseract pillow`. El OCR además necesita Tesseract con el idioma español instalado.
