# -*- coding: utf-8 -*-
"""Hook de Claude Code (PreToolUse Agent): que los subagentes no hereden el modelo más caro.

Un subagente lanzado sin `model` usa el mismo modelo de la sesión (normalmente el más caro),
aunque solo vaya a buscar archivos. La regla escrita en CLAUDE.md no basta: el camino corto
gana. Este hook bloquea la llamada y pide repetirla con `model`; el arreglo es una palabra.

Pasa sin bloquear:
- llamadas con `model` (incluido "opus" explícito, cuando de verdad hace falta);
- `subagent_type: fork` (siempre hereda el modelo) y los tipos internos chicos;
- tipos definidos en ~/.claude/agents o <proyecto>/.claude/agents que ya traen `model:`.
Cualquier error sale en silencio: el hook nunca puede romper una llamada.
"""
import json
import os
import re
import sys

LIBRES = {"fork", "claude-code-guide", "statusline-setup"}
MSG = ("Subagente sin `model`: heredaría el modelo de la sesión, el más caro. Repetir la llamada con "
       "`model`: \"haiku\" si solo busca o ubica, \"sonnet\" si es trabajo mecánico largo (leer muchos "
       "archivos, extraer, transformar, resumir), \"opus\" explícito solo si debe planificar, auditar o "
       "concluir algo delicado.")


def definicion_trae_modelo(tipo, cwd):
    for base in (os.path.expanduser("~/.claude/agents"), os.path.join(cwd or "", ".claude", "agents")):
        ruta = os.path.join(base, tipo + ".md")
        if os.path.isfile(ruta):
            with open(ruta, encoding="utf-8", errors="ignore") as h:
                m = re.match(r"---\s*\n(.*?)\n---", h.read(3000), re.S)
            if m and re.search(r"(?m)^model:\s*\S", m.group(1)):
                return True
    return False


def main():
    datos = json.loads(sys.stdin.read() or "{}")
    if datos.get("tool_name") not in ("Agent", "Task"):
        return
    entrada = datos.get("tool_input") or {}
    if entrada.get("model"):
        return
    tipo = (entrada.get("subagent_type") or "").strip()
    if tipo in LIBRES or (tipo and definicion_trae_modelo(tipo, datos.get("cwd"))):
        return
    salida = {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": MSG}
    sys.stdout.buffer.write(json.dumps({"hookSpecificOutput": salida}, ensure_ascii=False).encode("utf-8"))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
