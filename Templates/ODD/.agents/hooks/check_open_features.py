#!/usr/bin/env python3
"""Lista las features abiertas (Estado != Completada) en features/*/feature.md."""
from pathlib import Path
import re
import sys


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    features_dir = root / "features"
    if not features_dir.is_dir():
        print("NO_OPEN_FEATURES")
        return 0

    open_items = []
    for feature_file in sorted(features_dir.glob("*/feature.md")):
        text = feature_file.read_text(encoding="utf-8", errors="ignore")
        title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
        state_match = re.search(r"^\*?\*?Estado:?\*?\*?\s*(.+)$", text, re.MULTILINE | re.IGNORECASE)
        state = state_match.group(1).strip(" \t`*") if state_match else "Desconocido"
        if state.lower() != "completada":
            title = title_match.group(1).strip() if title_match else feature_file.parent.name
            open_items.append(f"- {feature_file.parent.name} | Estado: {state} | {title}")

    if not open_items:
        print("NO_OPEN_FEATURES")
    else:
        print("\n".join(open_items))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
