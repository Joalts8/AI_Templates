#!/usr/bin/env python3
"""Comprueba que no queden marcadores <...> sin rellenar en artefactos Markdown de ODD.

Compatible como hook de Antigravity (JSON por stdin -> JSON por stdout)
y como script CLI manual: python .agents/hooks/check_odd_placeholders.py <archivo.md>
"""
import json
from pathlib import Path
import re
import sys

PLACEHOLDER_RE = re.compile(r"<[A-Za-z0-9_ÁÉÍÓÚÜÑáéíóúüñ\s/-]{2,40}>")


def read_hook_payload() -> dict | None:
    if sys.stdin.isatty():
        return None
    raw = sys.stdin.read().strip()
    if not raw:
        return None
    try:
        data = json.loads(raw)
        return data if isinstance(data, dict) else None
    except json.JSONDecodeError:
        return None


def strip_code_blocks(text: str) -> str:
    text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    return re.sub(r"`[^`\n]+`", "", text)


def check_file(target: Path) -> str | None:
    if not target.is_file():
        return None
    cleaned = strip_code_blocks(target.read_text(encoding="utf-8", errors="ignore"))
    matches = PLACEHOLDER_RE.findall(cleaned)
    if matches:
        unique = ", ".join(sorted(set(matches))[:10])
        return f"PLACEHOLDERS_FOUND in {target}: {unique}"
    return None


def main() -> int:
    payload = read_hook_payload()
    if payload is not None:
        args = (payload.get("toolCall") or {}).get("args") or {}
        path_value = args.get("Path") or args.get("path") or args.get("file_path") or ""
        norm = str(path_value).replace("\\", "/")
        if path_value and norm.endswith(".md") and ("/features/" in norm or "/docs/" in norm or norm.startswith(("features/", "docs/"))):
            msg = check_file(Path(path_value))
            if msg:
                print(msg, file=sys.stderr)
        print("{}")
        return 0

    if len(sys.argv) < 2:
        return 0
    msg = check_file(Path(sys.argv[1]))
    if msg:
        print(msg)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
