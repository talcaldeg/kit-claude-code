# -*- coding: utf-8 -*-
"""Instala el kit en ~/.claude: skills, hooks de ahorro, línea de estado, reglas y plugins oficiales.

    python instalar.py [--simular] [--sin-pip] [--sin-hooks] [--sin-statusline] [--sin-plugins]
                       [--con-audio] [--forzar] [--home <carpeta>]

Es idempotente: correrlo de nuevo actualiza lo del kit y no duplica nada. No toca lo que la
persona ya tenía: una skill con el mismo nombre que no es del kit se salta (salvo --forzar),
settings.json se respalda antes de cambiarlo y su línea de estado propia se respeta.
"""
import argparse
import filecmp
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

KIT = Path(__file__).resolve().parent
MARCA = ".kit-claude-code"
INICIO, FIN = "<!-- kit-claude-code:inicio -->", "<!-- kit-claude-code:fin -->"
hechos = []


def nota(texto):
    hechos.append(texto)
    print("-", texto)


def copiar_skills(claude, a):
    destino = claude / "skills"
    for origen in sorted((KIT / "skills").iterdir()):
        if not (origen / "SKILL.md").is_file():
            continue
        d = destino / origen.name
        if d.exists() and not (d / MARCA).exists() and not a.forzar:
            nota(f"skill {origen.name}: ya existía una propia con ese nombre, no se tocó (--forzar la reemplaza)")
            continue
        if not a.simular:
            if d.exists():
                shutil.rmtree(d)
            shutil.copytree(origen, d, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            (d / MARCA).write_text("instalada por kit-claude-code\n", encoding="utf-8")
        nota(f"skill {origen.name}: instalada")


def comando(script):
    py = Path(sys.executable).as_posix()
    return f'"{py}" "{script.as_posix()}"'


def configurar_settings(claude, a):
    ruta = claude / "settings.json"
    try:
        s = json.loads(ruta.read_text(encoding="utf-8")) if ruta.exists() else {}
    except ValueError:
        nota("settings.json no es JSON válido: no se tocó (revisarlo a mano)")
        return
    original = json.dumps(s, sort_keys=True)
    carpeta = claude / "kit-claude-code"
    if not a.sin_hooks:
        if not a.simular:
            carpeta.mkdir(parents=True, exist_ok=True)
            for f in (KIT / "hooks").glob("*.py"):
                shutil.copy2(f, carpeta / f.name)
        hooks = s.setdefault("hooks", {})
        # se sacan las entradas viejas del kit y se ponen las actuales
        for evento in list(hooks):
            hooks[evento] = [g for g in hooks[evento]
                             if not any("kit-claude-code" in h.get("command", "") for h in g.get("hooks", []))]
            if not hooks[evento]:
                del hooks[evento]
        lectura = comando(carpeta / "lectura_grande.py")
        agregar = [("PreToolUse", "Read", lectura),
                   ("PreToolUse", "Agent|Task", comando(carpeta / "subagente_modelo.py")),
                   ("PreCompact", "", lectura),
                   ("SessionStart", "compact|clear", lectura)]
        for evento, matcher, cmd in agregar:
            hooks.setdefault(evento, []).append(
                {"matcher": matcher, "hooks": [{"type": "command", "command": cmd, "timeout": 10}]})
        nota("hooks: aviso de lecturas grandes, bloqueo de relecturas y de PDF/Office enteros, subagentes con modelo")
    if not a.sin_statusline:
        actual = (s.get("statusLine") or {}).get("command", "")
        if not actual or "kit-claude-code" in actual:
            if not a.simular:
                carpeta.mkdir(parents=True, exist_ok=True)
                shutil.copy2(KIT / "hooks" / "statusline.py", carpeta / "statusline.py")
            s["statusLine"] = {"type": "command", "command": comando(carpeta / "statusline.py"), "padding": 0}
            nota("línea de estado: carpeta, rama, modelo y contexto usado")
        else:
            nota("línea de estado: ya tenía una propia, no se cambió")
    if json.dumps(s, sort_keys=True) != original and not a.simular:
        if ruta.exists():
            respaldo = ruta.with_name(f"settings.json.bak-kit-{time.strftime('%Y%m%d-%H%M%S')}")
            shutil.copy2(ruta, respaldo)
            nota(f"respaldo de settings.json en {respaldo}")
        ruta.write_text(json.dumps(s, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def reglas(claude, a):
    ruta = claude / "CLAUDE.md"
    bloque = (KIT / "CLAUDE-reglas.md").read_text(encoding="utf-8").strip()
    texto = ruta.read_text(encoding="utf-8") if ruta.exists() else ""
    if INICIO in texto and FIN in texto:
        antes, resto = texto.split(INICIO, 1)
        nuevo = antes + bloque + resto.split(FIN, 1)[1]
        accion = "reglas de ahorro actualizadas en CLAUDE.md"
    else:
        nuevo = (texto.rstrip() + "\n\n" if texto.strip() else "") + bloque + "\n"
        accion = "reglas de ahorro agregadas al final de CLAUDE.md (lo suyo quedó igual)"
    if nuevo != texto:
        if not a.simular:
            ruta.write_text(nuevo, encoding="utf-8")
        nota(accion)
    else:
        nota("reglas de ahorro: ya estaban al día")


def pip(a):
    reqs = [KIT / "requirements.txt"] + ([KIT / "requirements-audio.txt"] if a.con_audio else [])
    for r in reqs:
        base = [sys.executable, "-m", "pip", "install", "-q", "-r", str(r)]
        if a.simular:
            nota(f"pip install -r {r.name} (simulado)")
            continue
        ok = subprocess.run(base).returncode == 0 or subprocess.run(base + ["--user"]).returncode == 0
        nota(f"librerías de {r.name}: {'instaladas' if ok else 'FALLÓ, revisar el mensaje de pip'}")
    if sys.platform == "win32" and not a.simular:
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "pywin32"])


def plugins(a):
    claude = shutil.which("claude")
    if not claude:
        nota("plugins oficiales: no se encontró el comando `claude`; instalarlos desde Claude Code con "
             "/plugin marketplace add anthropics/skills y /plugin install document-skills@anthropic-agent-skills")
        return
    pasos = [[claude, "plugin", "marketplace", "add", "anthropics/skills"],
             [claude, "plugin", "install", "document-skills@anthropic-agent-skills"]]
    if a.simular:
        nota("plugins oficiales: document-skills (Word, Excel, PowerPoint, PDF) (simulado)")
        return
    for p in pasos:
        r = subprocess.run(p, capture_output=True, text=True, encoding="utf-8", errors="replace")
        salida = (r.stdout + r.stderr).lower()
        if r.returncode != 0 and "already" not in salida and "ya " not in salida:
            nota(f"plugins oficiales: falló `{' '.join(p[1:])}`: {(r.stdout + r.stderr).strip()[:200]}")
            return
    nota("plugins oficiales: document-skills de Anthropic (crear y editar Word, Excel, PowerPoint y PDF)")


def herramientas():
    faltan = []
    for nombre, para in (("tesseract", "OCR de PDF escaneados"), ("ffmpeg", "transcribir audio"),
                         ("soffice", "renderizar Word/PowerPoint en mirar-office"), ("pandoc", "convertir Word a EPUB")):
        if not shutil.which(nombre):
            faltan.append(f"{nombre} ({para})")
    if faltan:
        nota("opcionales no instalados: " + ", ".join(faltan))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for x in ("--simular", "--sin-pip", "--sin-hooks", "--sin-statusline", "--sin-plugins", "--con-audio", "--forzar"):
        ap.add_argument(x, action="store_true")
    ap.add_argument("--home", help="carpeta que hace de HOME (para probar)")
    a = ap.parse_args()
    if sys.version_info < (3, 9):
        sys.exit("se necesita Python 3.9 o más nuevo")
    claude = (Path(a.home) if a.home else Path.home()) / ".claude"
    if not a.simular:
        (claude / "skills").mkdir(parents=True, exist_ok=True)
    print(f"Instalando en {claude}{' (simulado)' if a.simular else ''}")
    copiar_skills(claude, a)
    configurar_settings(claude, a)
    reglas(claude, a)
    if not a.sin_pip:
        pip(a)
    if not a.sin_plugins:
        plugins(a)
    herramientas()
    print("\nListo. Cerrar y volver a abrir Claude Code para que tome todo.")


if __name__ == "__main__":
    main()
