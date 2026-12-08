# Kit para Claude Code

Hace que Claude Code gaste menos tokens y sepa trabajar con documentos: PDF, EPUB, Word,
Excel, PowerPoint y audio. Funciona en Windows, macOS y Linux.

## Cómo instalarlo

Abra Claude Code y pegue esto:

```text
Lee https://raw.githubusercontent.com/talcaldeg/kit-claude-code/main/INSTALAR.md y sigue esas instrucciones para instalar el kit.
```

Claude le pregunta una vez, instala todo y le avisa cuando termine. Después, cierre y vuelva a
abrir Claude Code.

## Qué trae

**Ahorro de tokens**
- Reglas en `CLAUDE.md`: leer por tramos, no volcar salidas grandes, subagentes con modelos baratos, `/clear` al cambiar de tema.
- Hooks: avisan antes de leer un archivo grande entero, bloquean releer lo que ya está en la conversación y obligan a elegir modelo para los subagentes.
- Línea de estado con el contexto que lleva la sesión.
- Skill `contar-tokens`: cuánto pesa un archivo, cuánto paga fijo en cada llamada y qué infló sus últimas sesiones.

**Documentos**
- `pdf-epub`: leer PDF y EPUB por partes, buscar, tablas, OCR de escaneados, unir, partir, comprimir, formularios, metadatos, reemplazar texto y crear EPUB desde un texto.
- `mirar-office`: leer Excel, CSV, Word y PowerPoint sin volcarlos enteros, y ver cómo se ve un documento o página (PNG).
- Plugin oficial `document-skills` de Anthropic: crear y editar Word, Excel, PowerPoint y PDF.
- `transcribir-audio`: transcripción local y gratuita de reuniones o notas de voz.

**Escritura y diseño**
- `escribir-como-humano`: que un informe no suene a IA.
- `escribir-para-modelos`: escribir buenos prompts, skills y CLAUDE.md.
- `disenar-paneles`: dashboards y paneles (Power BI, Excel, Looker, HTML).
- `gestion-cambio`: cambiar algo que otros ya usan sin que se pierdan.
- `portadas-libros` y `buscar-libros`: portadas, y libros legales en dominio público.

## Ejemplos

- «¿En qué página de este PDF habla de X?»
- «Haz un EPUB con este texto y esta portada»
- «¿Qué dice esta planilla sobre el cliente X?»
- «Transcribe esta grabación y saca los acuerdos»
- «¿Dónde se me van los tokens?»

## Instalación manual

```text
git clone https://github.com/talcaldeg/kit-claude-code
cd kit-claude-code
python instalar.py            # --simular para ver qué haría; --con-audio para transcribir
```
