# -*- coding: utf-8 -*-
"""Hook de Claude Code (PreToolUse Read, PreCompact, SessionStart): leer archivos sin pagar de más.

Lo que se lee entra al contexto y se relee en cada llamada siguiente de la sesión. En la
práctica, unas pocas lecturas enteras de archivos grandes hacen la mayor parte del gasto.

1. RELECTURA (bloquea): si un archivo de más de ~1.500 tokens ya se leyó entero en esta sesión
   y no cambió en disco, la segunda lectura entera se bloquea: el texto ya está arriba.
2. ARCHIVO GRANDE (avisa, no bloquea): la primera lectura entera de más de ~5.000 tokens pasa,
   con el aviso de costo y la alternativa (Grep + offset/limit).
3. PDF, EPUB y Office sin rango (bloquea): se redirige a las skills pdf-epub y mirar-office.
   Un PDF con `pages` pasa.

Una lectura con offset/limit nunca se bloquea. Tras /compact o /clear el registro se borra.
Cualquier error sale en silencio: el hook nunca puede romper una llamada.
"""
import json
import os
import sys
import tempfile
import time

POR_TOKEN = 2.1
UMBRAL_AVISO = 5000
UMBRAL_RELECTURA = 1500
IMAGENES = (".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp", ".ipynb")
OFFICE = (".xlsx", ".xlsm", ".xls", ".docx", ".doc", ".pptx", ".ppt")
ESTADO = os.path.join(tempfile.gettempdir(), "claude-kit-lecturas")


def responder(decision, razon, contexto=None):
    salida = {"hookEventName": "PreToolUse", "permissionDecision": decision, "permissionDecisionReason": razon}
    if contexto:
        salida["additionalContext"] = contexto
    sys.stdout.buffer.write(json.dumps({"hookSpecificOutput": salida}, ensure_ascii=False).encode("utf-8"))


def ruta_estado(sesion):
    os.makedirs(ESTADO, exist_ok=True)
    return os.path.join(ESTADO, "".join(c for c in sesion if c.isalnum() or c in "-_") + ".json")


def limpiar_viejos():
    ahora = time.time()
    try:
        for f in os.listdir(ESTADO):
            p = os.path.join(ESTADO, f)
            if ahora - os.path.getmtime(p) > 3 * 86400:
                os.remove(p)
    except OSError:
        pass


def main():
    data = json.load(sys.stdin)
    sesion = data.get("session_id") or "sin-sesion"
    evento = data.get("hook_event_name")
    if evento in ("PreCompact", "SessionStart"):
        try:
            os.remove(ruta_estado(sesion))
        except OSError:
            pass
        return
    if data.get("tool_name") != "Read":
        return
    ti = data.get("tool_input") or {}
    if ti.get("offset") or ti.get("limit") or ti.get("pages"):
        return
    ruta = os.path.normpath(ti.get("file_path") or "")
    bajo = ruta.lower()
    if not ruta or bajo.endswith(IMAGENES):
        return
    if bajo.endswith((".pdf", ".epub")):
        responder("deny", "Leer un PDF o EPUB entero con Read carga todas sus páginas al contexto. Usar la "
                  "skill pdf-epub (info, indice, buscar, texto --paginas). Si hace falta VER el diseño de "
                  "unas páginas, Read con `pages` (por ejemplo \"1-3\") sí pasa.")
        return
    if bajo.endswith(OFFICE):
        responder("deny", "Read no sirve para Excel, Word ni PowerPoint y gasta tokens en binario. Usar la "
                  "skill mirar-office (planilla, word, pptx; ver para mirar cómo se ve).")
        return
    try:
        tam, mtime = os.path.getsize(ruta), os.path.getmtime(ruta)
    except OSError:
        return
    tokens = int(tam / POR_TOKEN)
    if tokens < UMBRAL_RELECTURA:
        return
    archivo_estado = ruta_estado(sesion)
    try:
        with open(archivo_estado, encoding="utf-8") as fh:
            estado = json.load(fh)
    except (OSError, ValueError):
        estado = {}
        limpiar_viejos()
    clave = os.path.normcase(ruta)
    previo = estado.get(clave)
    nombre = os.path.basename(ruta)
    if previo and mtime <= previo + 0.5:
        responder("deny", f"{nombre} ya se leyó entero en esta sesión y no cambió en disco: está más arriba en "
                  f"la conversación. Releerlo son ~{tokens} tokens más que se arrastran en cada llamada "
                  "siguiente. Buscarlo arriba; para un dato puntual, Grep con -n y Read con offset/limit; "
                  "para editarlo, la lectura anterior basta.")
        return
    estado[clave] = mtime
    with open(archivo_estado, "w", encoding="utf-8") as fh:
        json.dump(estado, fh)
    if tokens >= UMBRAL_AVISO:
        responder("allow", "Aviso de costo, sin interrumpir.",
                  f"{nombre} pesa ~{tokens} tokens y se va a leer entero; se relee en cada llamada siguiente "
                  "de la sesión. Se deja pasar. Si solo se buscaba una función o un dato, la próxima vez: "
                  "Grep con -n y Read con offset/limit del tramo.")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
