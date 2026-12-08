# -*- coding: utf-8 -*-
"""Medir tokens en vez de estimarlos de cabeza: archivos, contexto fijo y sesiones de Claude Code.

    archivo   f [f ...] [--secciones]   caracteres y tokens estimados; por encabezado markdown
    fijo      [--cwd carpeta]           lo que se paga en CADA llamada: CLAUDE.md, MEMORY.md y
                                        las descripciones de las skills
    sesiones  [--n 10]                  últimas sesiones: llamadas, tokens leídos de caché,
                                        escritos, salida y contexto máximo
    sesion    [ruta.jsonl|ultima] [--top 12]   qué resultados de herramientas pesaron más

La estimación usa ~2,1 caracteres por token (calibrado contra el uso real reportado por la
API en texto mixto español/código). Las cifras de `sesiones` no son estimadas: salen del
campo `usage` que la API devuelve y Claude Code guarda en ~/.claude/projects.
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

CHARS_POR_TOKEN = 2.1
CLAUDE = Path.home() / ".claude"


def tok(n_chars):
    return int(n_chars / CHARS_POR_TOKEN)


def leer(ruta):
    try:
        return Path(ruta).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def miles(n):
    return f"{n:,}".replace(",", ".")


def cmd_archivo(a):
    for ruta in a.archivos:
        t = leer(ruta)
        print(f"{ruta}: {miles(len(t))} caracteres, ~{miles(tok(len(t)))} tokens")
        if a.secciones:
            for p in re.split(r"(?m)^(?=#{1,6} )", t):
                if p.strip():
                    titulo = p.splitlines()[0] if p.startswith("#") else "(antes del primer encabezado)"
                    print(f"  {len(p):8d} car  ~{tok(len(p)):6d} tok  {titulo[:70]}")


def proyecto_dir(cwd):
    """Carpeta de ~/.claude/projects que corresponde a cwd (Claude Code reemplaza lo no alfanumérico por -)."""
    return CLAUDE / "projects" / re.sub(r"[^A-Za-z0-9]", "-", str(Path(cwd).resolve()))


def cmd_fijo(a):
    cwd = Path(a.cwd or os.getcwd()).resolve()
    filas, vistos = [], set()
    for f in [CLAUDE / "CLAUDE.md"] + [d / n for d in [cwd, *cwd.parents]
                                       for n in ("CLAUDE.md", "CLAUDE.local.md", ".claude/CLAUDE.md")]:
        clave = os.path.normcase(str(f.resolve()))
        if f.is_file() and clave not in vistos:
            vistos.add(clave)
            filas.append((str(f), len(leer(f))))
    mem = proyecto_dir(cwd) / "memory" / "MEMORY.md"
    if mem.is_file():
        filas.append((str(mem), len(leer(mem))))
    skills = []
    for base in (CLAUDE / "skills", cwd / ".claude" / "skills"):
        for s in sorted(base.glob("*/SKILL.md")):
            cab = re.match(r"---\s*\n(.*?)\n---", leer(s), re.S)
            if cab:
                desc = re.search(r"(?ms)^description:\s*(.*?)(?=^\w+:|\Z)", cab.group(1))
                skills.append((s.parent.name, len(s.parent.name) + len(desc.group(1).strip() if desc else "")))
    total = 0
    print("Contexto fijo (se paga en cada llamada a la API):")
    for ruta, n in filas:
        total += tok(n)
        print(f"  ~{tok(n):6d} tok  {ruta}")
    st = sum(tok(n) for _, n in skills)
    total += st
    print(f"  ~{st:6d} tok  descripciones de {len(skills)} skills propias")
    for nombre, n in sorted(skills, key=lambda x: -x[1])[:8]:
        print(f"           ~{tok(n):5d}  {nombre}")
    print(f"Total ~{miles(total)} tokens (sin contar las instrucciones de Claude Code, herramientas, "
          "plugins ni servidores MCP)")
    print("Una sesión de 100 llamadas relee este bloque 100 veces (desde caché, a ~10 % del precio).")


def mtime(p):
    try:
        return p.stat().st_mtime
    except OSError:  # rutas de más de 260 caracteres en Windows
        return 0


def sesiones_recientes(n):
    archivos = sorted((CLAUDE / "projects").glob("*/*.jsonl"), key=mtime, reverse=True)
    return [p for p in archivos if mtime(p)][:n]


def uso(ruta):
    r = {"llamadas": 0, "entrada": 0, "cache_lee": 0, "cache_escribe": 0, "salida": 0, "max_ctx": 0,
         "titulo": ""}
    vistos = set()
    with open(ruta, encoding="utf-8", errors="replace") as fh:
        for linea in fh:
            try:
                e = json.loads(linea)
            except ValueError:
                continue
            if not r["titulo"] and e.get("type") == "user":
                c = (e.get("message") or {}).get("content")
                if isinstance(c, str) and not c.startswith("<"):
                    r["titulo"] = c.strip().replace("\n", " ")[:60]
            m = e.get("message") or {}
            u = m.get("usage")
            if e.get("type") != "assistant" or not u:
                continue
            clave = m.get("id") or e.get("uuid")
            if clave in vistos:  # una respuesta con varias partes repite el mismo usage
                continue
            vistos.add(clave)
            r["llamadas"] += 1
            r["entrada"] += u.get("input_tokens", 0)
            r["cache_lee"] += u.get("cache_read_input_tokens", 0)
            r["cache_escribe"] += u.get("cache_creation_input_tokens", 0)
            r["salida"] += u.get("output_tokens", 0)
            ctx = u.get("input_tokens", 0) + u.get("cache_read_input_tokens", 0) + u.get("cache_creation_input_tokens", 0)
            r["max_ctx"] = max(r["max_ctx"], ctx)
    return r


def cmd_sesiones(a):
    print(f"{'llamadas':>8} {'lee caché':>11} {'escribe':>9} {'salida':>8} {'ctx máx':>8}  primer pedido")
    for f in sesiones_recientes(a.n):
        r = uso(f)
        if not r["llamadas"]:
            continue
        print(f"{r['llamadas']:8d} {miles(r['cache_lee']):>11} {miles(r['cache_escribe']):>9} "
              f"{miles(r['salida']):>8} {miles(r['max_ctx']):>8}  {r['titulo'] or f.stem}")
    print("\nLo que más cuesta suele ser 'lee caché': todo el contexto releído en cada llamada. "
          "Bajarlo = sesiones más cortas (/clear al cambiar de tema) y menos texto grande en el chat.")


def cmd_sesion(a):
    if a.ruta in (None, "ultima"):
        lista = sesiones_recientes(1)
        if not lista:
            sys.exit("no hay sesiones en ~/.claude/projects")
        ruta = lista[0]
    else:
        ruta = Path(a.ruta)
    nombres, pesos, vistos = {}, [], set()
    with open(ruta, encoding="utf-8", errors="replace") as fh:
        for linea in fh:
            try:
                e = json.loads(linea)
            except ValueError:
                continue
            c = (e.get("message") or {}).get("content")
            if e.get("type") not in ("user", "assistant") or not isinstance(c, list):
                continue
            for b in c:
                if b.get("type") == "tool_use":
                    ent = b.get("input") or {}
                    detalle = ent.get("file_path") or ent.get("command") or ent.get("pattern") or ent.get("description") or ""
                    nombres[b.get("id")] = (b.get("name"), str(detalle).replace("\n", " ")[:70])
                elif b.get("type") == "tool_result" and b.get("tool_use_id") not in vistos:
                    vistos.add(b.get("tool_use_id"))
                    cont = b.get("content")
                    n = len(cont) if isinstance(cont, str) else sum(
                        len(x.get("text", "")) if x.get("type") == "text" else 3000 for x in (cont or []))
                    pesos.append((n, b.get("tool_use_id")))
    r = uso(ruta)
    print(f"{ruta.name}: {r['llamadas']} llamadas, contexto máximo {miles(r['max_ctx'])} tokens")
    print(f"Resultados de herramientas más pesados (cada uno se relee en todas las llamadas siguientes):")
    for n, i in sorted(pesos, reverse=True)[:a.top]:
        nombre, det = nombres.get(i, ("?", ""))
        print(f"  ~{tok(n):6d} tok  {nombre:<10} {det}")
    print(f"Total en resultados: ~{miles(tok(sum(n for n, _ in pesos)))} tokens en {len(pesos)} llamadas")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("archivo")
    p.add_argument("archivos", nargs="+")
    p.add_argument("--secciones", action="store_true")
    p.set_defaults(f=cmd_archivo)
    p = sub.add_parser("fijo")
    p.add_argument("--cwd")
    p.set_defaults(f=cmd_fijo)
    p = sub.add_parser("sesiones")
    p.add_argument("--n", type=int, default=10)
    p.set_defaults(f=cmd_sesiones)
    p = sub.add_parser("sesion")
    p.add_argument("ruta", nargs="?")
    p.add_argument("--top", type=int, default=12)
    p.set_defaults(f=cmd_sesion)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
