#!/usr/bin/env python3
"""Lista las features abiertas (Estado != Completada) en features/*/feature.md.

Compatible como hook de Antigravity (JSON por stdin -> JSON por stdout)
y como script CLI manual: python .agents/hooks/check_open_features.py [ruta]
"""
import json
from pathlib import Path
import re
import sys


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


def find_open_features(root: Path) -> list[str]:
    features_dir = root / "features"
    if not features_dir.is_dir():
        return []

    open_items = []
    for feature_file in sorted(features_dir.glob("*/feature.md")):
        text = feature_file.read_text(encoding="utf-8", errors="ignore")
        title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
        state_match = re.search(r"^\*?\*?Estado:?\*?\*?\s*(.+)$", text, re.MULTILINE | re.IGNORECASE)
        state = state_match.group(1).strip(" \t`*") if state_match else "Desconocido"
        if state.lower() != "completada":
            title = title_match.group(1).strip() if title_match else feature_file.parent.name
            open_items.append(f"- {feature_file.parent.name} | Estado: {state} | {title}")
    return open_items


def main() -> int:
    payload = read_hook_payload()
    if payload is not None:
        root = Path(payload.get("cwd") or Path.cwd())
        open_items = find_open_features(root)
        if open_items:
            print("OPEN_FEATURES:\n" + "\n".join(open_items), file=sys.stderr)
        print("{}")
        return 0

    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    open_items = find_open_features(root)
    if not open_items:
        print("NO_OPEN_FEATURES")
    else:
        print("\n".join(open_items))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
