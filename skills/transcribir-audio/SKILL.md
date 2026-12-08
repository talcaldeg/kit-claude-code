---
name: transcribir-audio
description: transcribir en local un audio o video (reunión, entrevista, clase, nota de voz) con faster-whisper, sin API ni costo, y leerlo con pocos tokens. Usar cuando pasen una grabación o pidan transcribirla, resumirla o sacar acuerdos de ella. NO aplica a transcripciones que ya vienen hechas (Teams, Zoom, Word).
---

# Transcribir audio con pocos tokens

Herramienta: `transcribir.py`, en la misma carpeta que este archivo
(`~/.claude/skills/transcribir-audio/transcribir.py`):

`python "<ruta>/transcribir.py" <audio> [<audio> ...] --salida <carpeta> [--glosario "..."] [--idioma es]`

Local: el audio no sale del equipo. Usa GPU NVIDIA si hay; si no, CPU.

## Pasos

1. **Requisitos.** `ffmpeg` en el PATH y `pip install faster-whisper`. La primera vez baja el modelo (`turbo`, ~1,6 GB). Equipo con poca RAM (8 GB o menos) o apuro: `--modelo small`.
2. **Glosario.** Nombres de los participantes, siglas, marcas y lugares propios del tema, con `--glosario "Ana Pérez, ACME, KPI, Valparaíso"`. Sin glosario, Whisper escribe mal los nombres propios.
3. **Tiempo.** En CPU, entre 0,5x y 1,5x la duración del audio (una reunión de 1 h toma ~1 h). Medir la duración real con `ffprobe` y avisar la estimación. Más de 10 minutos: correrlo en segundo plano (`run_in_background`), todos los audios en una sola llamada (el modelo se carga una vez; en paralelo no gana). Es incremental: lo ya transcrito se salta; `--forzar` lo rehace. `--desde/--hasta` (segundos) para probar un tramo.
4. **Leer barato.** El `.txt` trae un párrafo por minuto con su marca `[mm:ss]`. Una reunión de 1 h son ~12-15k tokens. Hasta ~25k se lee en la conversación; más que eso, un subagente con `model: sonnet` por grabación que devuelva hechos, acuerdos y pendientes con su minuto. Lo que vaya a un correo o documento con una cifra o un nombre se verifica releyendo ese minuto.
5. **Lo dudoso se marca**, no se adivina: un nombre, una cifra o una sigla que suena rara va como "por confirmar", con su minuto.

## Notas

- Video: funciona igual (ffmpeg extrae el audio).
- Otro idioma: `--idioma en`, o `--idioma auto` para que lo detecte.
- Si sale texto repetido en bucle, ya está mitigado (`condition_on_previous_text=False`); si persiste, cortar en tramos con `--desde/--hasta`.
