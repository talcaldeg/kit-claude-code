# Instrucciones para Claude Code

Estas instrucciones son para ti, Claude Code. La persona que te pasó este enlace quiere que
instales este kit. Hazlo tú, paso a paso, sin pedirle que copie archivos a mano. Antes de
modificar algo suyo, muéstrale en dos líneas qué vas a cambiar y pídele el visto bueno una
sola vez para todo.

Repositorio: https://github.com/talcaldeg/kit-claude-code

## Qué instala

1. La skill `pdf-epub` en `~/.claude/skills/pdf-epub/` (en Windows,
   `%USERPROFILE%\.claude\skills\pdf-epub\`): leer PDF y EPUB por tramos, buscar, OCR,
   tablas, unir, partir, comprimir, formularios, metadatos y crear EPUB desde Markdown.
2. Un bloque de reglas de ahorro de tokens al final de `~/.claude/CLAUDE.md` (sus
   instrucciones globales), entre las marcas `<!-- kit-claude-code:inicio -->` y
   `<!-- kit-claude-code:fin -->`.
3. Las librerías de Python que usa la skill.

## Pasos

1. **Bajar el kit.** Si hay `git`: `git clone --depth 1 https://github.com/talcaldeg/kit-claude-code`
   en una carpeta temporal. Si no, bajar el zip
   `https://github.com/talcaldeg/kit-claude-code/archive/refs/heads/main.zip` y descomprimirlo.
2. **Revisar Python.** `python --version` (o `python3`). Se necesita 3.9 o más nuevo. Si no
   está, decirle a la persona cómo instalarlo según su sistema (en Windows,
   `winget install Python.Python.3.12`) y seguir cuando esté.
3. **Librerías.** `python -m pip install --user -r requirements.txt` desde la carpeta del kit.
4. **Skill.** Copiar la carpeta `skills/pdf-epub` completa a `~/.claude/skills/pdf-epub`
   (crear `~/.claude/skills` si no existe). Si ya había una `pdf-epub`, preguntar antes de
   reemplazarla.
5. **Reglas.** Si `~/.claude/CLAUDE.md` no existe, crearlo con el contenido de
   `CLAUDE-reglas.md`. Si existe y ya tiene las marcas `kit-claude-code`, reemplazar solo lo
   que está entre ellas. Si existe sin las marcas, agregar el bloque al final, sin tocar nada
   de lo que la persona ya tenía.
6. **OCR (opcional).** Solo hace falta para PDF escaneados. Revisar `tesseract --version` y
   `tesseract --list-langs` (debe aparecer `spa`). Si falta, ofrecer instalarlo:
   - Windows: `winget install UB-Mannheim.TesseractOCR`; el idioma español se baja de
     `https://github.com/tesseract-ocr/tessdata_fast/raw/main/spa.traineddata` a la carpeta
     `tessdata` de la instalación (suele ser `C:\Program Files\Tesseract-OCR\tessdata`, pide
     permisos de administrador).
   - macOS: `brew install tesseract tesseract-lang`.
   - Linux: `sudo apt install tesseract-ocr tesseract-ocr-spa`.
7. **Probar.** Con la skill ya copiada:
   - `python ~/.claude/skills/pdf-epub/pdfepub.py -h` debe listar los comandos.
   - Crear un EPUB de prueba desde `prueba.md` del kit:
     `python ~/.claude/skills/pdf-epub/pdfepub.py crear prueba.epub prueba.md --titulo "Prueba"`,
     y después `... validar prueba.epub` debe decir `ok`. Borrar `prueba.epub` y la carpeta
     temporal del kit al terminar.
8. **Avisar.** Decirle a la persona, en pocas líneas, qué quedó instalado y que reinicie
   Claude Code (o abra una sesión nueva) para que tome la skill y las reglas. Ejemplos de uso
   para darle:
   - "Resume el capítulo 3 de este PDF: <ruta>"
   - "¿En qué página de este libro habla de X?"
   - "Este PDF está escaneado, sácale el texto"
   - "Haz un EPUB con este texto, con esta portada"
   - "Une estos tres PDF y comprime el resultado"

## Si algo falla

- `pip` falla por permisos: repetir con `--user`; en Linux o macOS con Python del sistema,
  usar un entorno virtual o `pipx`.
- `import fitz` falla: `python -m pip install --user --upgrade pymupdf`.
- No reinventar la herramienta: si un comando de `pdfepub.py` da error, leer el mensaje y
  corregir la llamada; solo modificar el script si el error es del script.
