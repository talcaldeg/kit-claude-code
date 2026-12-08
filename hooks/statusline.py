# -*- coding: utf-8 -*-
"""Línea de estado de Claude Code: carpeta, rama git, modelo y cuánto contexto lleva la sesión.

El contexto es lo que se relee en cada llamada: verlo crecer ayuda a decidir cuándo hacer
/clear (tema nuevo) o /compact (mismo tema, sesión larga). Se calcula con el `usage` de la
última respuesta guardada en el transcript, no se estima.
Se ejecuta en cada refresco: barato y sin fallar nunca.
"""
import json
import os
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass


def rama(carpeta):
    d = carpeta
    for _ in range(25):
        head = os.path.join(d, ".git", "HEAD")
        if os.path.isfile(head):
            with open(head, encoding="utf-8", errors="ignore") as fh:
                t = fh.read().strip()
            return t.rsplit("/", 1)[-1] if t.startswith("ref:") else t[:7]
        padre = os.path.dirname(d)
        if padre == d:
            return ""
        d = padre
    return ""


def contexto(transcript):
    """Tokens de contexto de la última respuesta (lee solo el final del archivo)."""
    try:
        with open(transcript, "rb") as fh:
            fh.seek(0, 2)
            fh.seek(max(0, fh.tell() - 400_000))
            lineas = fh.read().decode("utf-8", "ignore").splitlines()
    except OSError:
        return 0
    for linea in reversed(lineas):
        if '"usage"' not in linea:
            continue
        try:
            u = json.loads(linea)["message"]["usage"]
        except (ValueError, KeyError, TypeError):
            continue
        return u.get("input_tokens", 0) + u.get("cache_read_input_tokens", 0) + u.get("cache_creation_input_tokens", 0)
    return 0


def main():
    d = json.loads(sys.stdin.read() or "{}")
    carpeta = (d.get("workspace") or {}).get("current_dir") or d.get("cwd") or os.getcwd()
    partes = [os.path.basename(carpeta.rstrip("\\/")) or carpeta]
    r = rama(carpeta)
    if r:
        partes[0] += f" ({r})"
    modelo = (d.get("model") or {}).get("display_name")
    if modelo:
        partes.append(modelo)
    ctx = contexto(d.get("transcript_path") or "")
    if ctx:
        aviso = "  /clear o /compact?" if ctx > 120_000 else ""
        partes.append(f"ctx {ctx / 1000:.0f}k{aviso}")
    costo = (d.get("cost") or {}).get("total_cost_usd")
    if costo:
        partes.append(f"US$ {costo:.2f}")
    print(" | ".join(partes))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        print("Claude Code")
