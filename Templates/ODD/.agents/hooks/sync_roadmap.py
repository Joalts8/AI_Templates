#!/usr/bin/env python3
"""Sincroniza constitution/roadmap.md a partir de los estados reales en features/*/feature.md y specs SDD."""
from pathlib import Path
import re
import sys


def collect_odd_features(root: Path) -> list[tuple[str, str]]:
    items = []
    features_dir = root / "features"
    if not features_dir.is_dir():
        return items
    for feature_file in sorted(features_dir.glob("*/feature.md")):
        text = feature_file.read_text(encoding="utf-8", errors="ignore")
        state_match = re.search(r"^\*?\*?Estado:?\*?\*?\s*(.+)$", text, re.MULTILINE | re.IGNORECASE)
        state = state_match.group(1).strip(" \t`*") if state_match else "Borrador"
        if "|" in state:
            state = state.split("|", 1)[0].strip(" \t`*")
        items.append((feature_file.parent.name, state))
    for spec_file in sorted(features_dir.glob("*/spec.md")):
        if not (spec_file.parent / "feature.md").exists():
            text = spec_file.read_text(encoding="utf-8", errors="ignore")
            m = re.search(r"^\*?\*?Estado:?\*?\*?\s*(.+)$", text, re.MULTILINE | re.IGNORECASE)
            state = m.group(1).strip(" \t`*<>") if m else "Borrador"
            if "|" in state:
                state = state.split("|", 1)[0].strip(" \t`*<>")
            items.append((f"{spec_file.parent.name} (SDD)", state))
    return items


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    roadmap = root / "constitution" / "roadmap.md"
    if not roadmap.is_file():
        return 0

    items = collect_odd_features(root)
    if not items:
        return 0

    section = "## Estado de Features (Auto-sincronizado)\n\n| Feature | Estado |\n| :--- | :--- |\n"
    section += "\n".join(f"| `{name}` | {state} |" for name, state in items) + "\n"

    content = roadmap.read_text(encoding="utf-8", errors="ignore")
    marker = "## Estado de Features (Auto-sincronizado)"
    if marker in content:
        before = content.split(marker, 1)[0].rstrip()
        new_content = f"{before}\n\n{section}"
    else:
        new_content = f"{content.rstrip()}\n\n{section}"

    if new_content != content:
        roadmap.write_text(new_content, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
