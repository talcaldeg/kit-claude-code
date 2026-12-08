# -*- coding: utf-8 -*-
"""Transcribe audio o video en local con faster-whisper (sin API, sin costo, el audio no sale del equipo).

Salida compacta para leer con pocos tokens: un párrafo por bloque de ~60 s con su marca
[mm:ss] al inicio. Escribe <salida>/<nombre>.txt y, al lado, un .json con los segmentos
crudos (solo para ubicar un minuto exacto).

Uso:
    python transcribir.py <audio> [<audio> ...] --salida <carpeta>
        [--modelo turbo|small|medium|large-v3] [--idioma es|en|auto]
        [--glosario "Nombre Apellido, sigla, lugar"] [--desde 0 --hasta 120]

Es incremental: si el .txt ya existe, ese audio se salta (--forzar lo rehace).
Necesita ffmpeg en el PATH y `pip install faster-whisper numpy`.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass


def mmss(seg):
    s = int(seg)
    return f"{s // 3600:d}:{s % 3600 // 60:02d}:{s % 60:02d}" if s >= 3600 else f"{s // 60:02d}:{s % 60:02d}"


def leer_audio(audio, desde, hasta):
    """Decodifica con ffmpeg a 16 kHz mono float32 (más robusto que PyAV con formatos raros)."""
    cmd = ["ffmpeg", "-nostdin", "-loglevel", "error"]
    if desde:
        cmd += ["-ss", str(desde)]
    if hasta is not None:
        cmd += ["-to", str(hasta)]
    cmd += ["-i", str(audio), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32)


def transcribir(modelo, nombre_modelo, audio, salida, idioma, glosario, desde, hasta, forzar):
    txt = salida / f"{audio.stem}.txt"
    if txt.exists() and not forzar:
        print(f"[saltado] {txt} ya existe")
        return
    desfase = desde or 0
    t0 = time.time()
    segs, info = modelo.transcribe(
        leer_audio(audio, desde, hasta),
        language=None if idioma == "auto" else idioma,
        vad_filter=True,
        vad_parameters={"min_silence_duration_ms": 700},
        beam_size=5,
        initial_prompt=glosario or None,
        condition_on_previous_text=False,  # evita los bucles de frases repetidas
    )
    crudo, bloques, actual, inicio = [], [], [], None
    for s in segs:
        texto = s.text.strip()
        if not texto:
            continue
        ini, fin = s.start + desfase, s.end + desfase
        crudo.append({"ini": round(ini, 1), "fin": round(fin, 1), "texto": texto})
        if inicio is None:
            inicio = ini
        actual.append(texto)
        if fin - inicio >= 60:
            bloques.append(f"[{mmss(inicio)}] " + " ".join(actual))
            actual, inicio = [], None
        print(f"\r{audio.stem}: {mmss(s.end)} / {mmss(info.duration)}", end="", flush=True)
    if actual:
        bloques.append(f"[{mmss(inicio)}] " + " ".join(actual))
    dur = time.time() - t0
    cabecera = (f"# {audio.stem}\n# audio {mmss(info.duration)}; modelo {nombre_modelo}; "
                f"idioma {info.language}; {dur / 60:.0f} min de proceso\n\n")
    txt.write_text(cabecera + "\n\n".join(bloques) + "\n", encoding="utf-8")
    txt.with_suffix(".json").write_text(json.dumps(crudo, ensure_ascii=False), encoding="utf-8")
    print(f"\n[ok] {txt} ({dur / 60:.1f} min, {info.duration / max(dur, 1):.2f}x tiempo real)")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("audios", nargs="+", type=Path)
    p.add_argument("--salida", type=Path, required=True)
    p.add_argument("--modelo", default="turbo")
    p.add_argument("--idioma", default="es", help="código de idioma (es, en...) o auto")
    p.add_argument("--glosario", default="", help="nombres, siglas y lugares que Whisper podría escribir mal")
    p.add_argument("--desde", type=float)
    p.add_argument("--hasta", type=float)
    p.add_argument("--forzar", action="store_true")
    a = p.parse_args()
    if not shutil.which("ffmpeg"):
        sys.exit("falta ffmpeg en el PATH (Windows: winget install Gyan.FFmpeg; macOS: brew install ffmpeg; "
                 "Linux: sudo apt install ffmpeg)")
    a.salida.mkdir(parents=True, exist_ok=True)
    candado = a.salida / ".transcribiendo"
    if candado.exists() and time.time() - candado.stat().st_mtime < 6 * 3600:
        sys.exit(f"Ya hay una transcripción corriendo hacia {a.salida} ({candado}); esperar a que termine. "
                 "Es incremental: lo ya transcrito se salta.")
    from faster_whisper import WhisperModel
    try:
        import ctranslate2
        gpu = ctranslate2.get_cuda_device_count() > 0
    except Exception:
        gpu = False
    modelo = WhisperModel(a.modelo, device="cuda" if gpu else "cpu",
                          compute_type="float16" if gpu else "int8", cpu_threads=os.cpu_count() or 4)
    candado.write_text(str(os.getpid()))
    try:
        for audio in a.audios:  # secuencial: en CPU, en paralelo no gana
            if not audio.exists():
                sys.exit(f"No existe: {audio}")
            transcribir(modelo, a.modelo, audio, a.salida, a.idioma, a.glosario, a.desde, a.hasta, a.forzar)
    finally:
        candado.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
