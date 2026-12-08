# Instrucciones para Claude Code

Estas instrucciones son para ti, Claude Code. La persona que te pasó este enlace quiere
instalar este kit. Hazlo tú, sin pedirle que copie archivos a mano.

Repositorio: https://github.com/talcaldeg/kit-claude-code

## Qué instala

| Pieza | Qué hace |
|---|---|
| Reglas de ahorro de tokens | Un bloque al final de `~/.claude/CLAUDE.md`, entre marcas `kit-claude-code`. Lo que la persona ya tenía queda igual. |
| Hooks de ahorro | Avisan antes de leer un archivo grande entero, bloquean releer lo que ya está en el contexto y leer PDF/Office enteros, y piden `model` a los subagentes para que no hereden el modelo más caro. |
| Línea de estado | Carpeta, rama, modelo y cuánto contexto lleva la sesión (solo si no tiene una propia). |
| Skills | `pdf-epub`, `mirar-office`, `contar-tokens`, `transcribir-audio`, `escribir-para-modelos`, `escribir-como-humano`, `disenar-paneles`, `gestion-cambio`, `portadas-libros`, `buscar-libros`. |
| Plugin oficial de Anthropic | `document-skills`: crear y editar Word, Excel, PowerPoint y PDF. |
| Librerías de Python | Las que usan las skills (`requirements.txt`). |

## Pasos

1. **Avisar y pedir el visto bueno una sola vez.** Mostrar la tabla de arriba en pocas líneas
   y preguntar: (a) si instala todo, (b) si también quiere transcribir audio (baja ~1,6 GB la
   primera vez que se usa). No preguntar nada más.
2. **Python.** `python --version` (o `python3`): se necesita 3.9 o más nuevo. Si no está,
   indicar cómo instalarlo (Windows: `winget install Python.Python.3.12`; macOS:
   `brew install python`) y seguir cuando esté.
3. **Bajar el kit** a una carpeta temporal: `git clone --depth 1 https://github.com/talcaldeg/kit-claude-code`,
   o sin git, el zip `https://github.com/talcaldeg/kit-claude-code/archive/refs/heads/main.zip`.
4. **Instalar:** `python instalar.py` desde la carpeta del kit (con el mismo Python del paso 2).
   - Agregar `--con-audio` si quiso transcribir audio.
   - Si quiso solo una parte: `--sin-hooks`, `--sin-statusline`, `--sin-plugins` o `--sin-pip`.
   - `--simular` muestra qué haría sin tocar nada.
   - Es idempotente: si ya estaba instalado, actualiza. Una skill propia con el mismo nombre no
     se toca; settings.json se respalda antes de cambiarlo.
5. **Opcionales.** El instalador avisa cuáles faltan. Ofrecer instalarlos solo si la persona los
   va a usar:
   - OCR de PDF escaneados, Tesseract con español. Windows: `winget install UB-Mannheim.TesseractOCR`
     y copiar `https://github.com/tesseract-ocr/tessdata_fast/raw/main/spa.traineddata` a su
     carpeta `tessdata` (pide administrador). macOS: `brew install tesseract tesseract-lang`.
     Linux: `sudo apt install tesseract-ocr tesseract-ocr-spa`.
   - Transcribir audio: ffmpeg. Windows: `winget install Gyan.FFmpeg`; macOS: `brew install ffmpeg`;
     Linux: `sudo apt install ffmpeg`.
   - Renderizar Word y PowerPoint a imagen: LibreOffice (`winget install TheDocumentFoundation.LibreOffice`,
     `brew install --cask libreoffice`). En Windows con Microsoft Office instalado no hace falta.
6. **Probar** (desde la carpeta del kit):
   - `python ~/.claude/skills/pdf-epub/pdfepub.py crear prueba.epub prueba.md --titulo "Prueba"`
     y `python ~/.claude/skills/pdf-epub/pdfepub.py validar prueba.epub` debe decir `ok`.
   - `python ~/.claude/skills/contar-tokens/tokens.py fijo` debe mostrar el contexto fijo.
   - Borrar `prueba.epub` y la carpeta temporal del kit.
7. **Cerrar.** Decirle a la persona en pocas líneas qué quedó instalado, qué opcionales faltan y
   que cierre y vuelva a abrir Claude Code. Darle estos ejemplos:
   - "¿En qué página de este PDF habla de X?" / "Resume el capítulo 3 de este libro"
   - "Este PDF está escaneado, sácale el texto"
   - "Haz un EPUB con este texto y esta portada"
   - "¿Qué dice esta planilla sobre el cliente X?" / "Muéstrame cómo se ve esta presentación"
   - "Transcribe esta grabación y saca los acuerdos"
   - "¿Dónde se me van los tokens?" / "¿Cuánto pesa mi CLAUDE.md?"
   - "Revisa este informe para que no suene a IA"
   - "Hazme un Word / Excel / PowerPoint con..."

## Si algo falla

- `pip` falla por permisos: el instalador reintenta con `--user`. En Linux o macOS con Python
  del sistema, usar un entorno virtual y correr `instalar.py` con ese Python.
- El plugin oficial no se instala (sin el comando `claude` en el PATH): instalarlo desde
  Claude Code con `/plugin marketplace add anthropics/skills` y
  `/plugin install document-skills@anthropic-agent-skills`.
- Un hook molesta: se quita borrando su entrada en `~/.claude/settings.json` (las del kit
  apuntan a `~/.claude/kit-claude-code/`), o reinstalando con `--sin-hooks`.
- Desinstalar: borrar las carpetas de `~/.claude/skills` que tienen el archivo
  `.kit-claude-code`, la carpeta `~/.claude/kit-claude-code`, sus entradas en `settings.json`
  y el bloque entre marcas de `CLAUDE.md`.
