#!/usr/bin/env python3
"""Comprueba que no queden marcadores <...> sin rellenar en artefactos Markdown de ODD."""
from pathlib import Path
import re
import sys

PLACEHOLDER_RE = re.compile(r"<[A-Za-z0-9_ÁÉÍÓÚÜÑáéíóúüñ\s/-]{2,40}>")


def strip_code_blocks(text: str) -> str:
    text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    return re.sub(r"`[^`\n]+`", "", text)


def main() -> int:
    if len(sys.argv) < 2:
        return 0
    target = Path(sys.argv[1])
    if not target.is_file():
        return 0

    cleaned = strip_code_blocks(target.read_text(encoding="utf-8", errors="ignore"))
    matches = PLACEHOLDER_RE.findall(cleaned)
    if matches:
        unique = ", ".join(sorted(set(matches))[:10])
        print(f"PLACEHOLDERS_FOUND in {target}: {unique}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
