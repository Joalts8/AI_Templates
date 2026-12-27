#!/usr/bin/env python3
"""Sincroniza constitution/roadmap.md a partir de los estados reales en features/*/feature.md y specs SDD.

Compatible como hook de Antigravity (JSON por stdin -> JSON por stdout)
y como script CLI manual: python .agents/hooks/sync_roadmap.py [ruta]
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


def sync_roadmap(root: Path) -> None:
    roadmap = root / "constitution" / "roadmap.md"
    if not roadmap.is_file():
        return

    items = collect_odd_features(root)
    if not items:
        return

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


def main() -> int:
    payload = read_hook_payload()
    if payload is not None:
        root = Path(payload.get("cwd") or Path.cwd())
        args = (payload.get("toolCall") or {}).get("args") or {}
        path_value = args.get("Path") or args.get("path") or args.get("file_path") or ""
        norm = str(path_value).replace("\\", "/")
        if not path_value or norm.endswith("/feature.md") or norm.endswith("/spec.md"):
            sync_roadmap(root)
        print("{}")
        return 0

    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    sync_roadmap(root)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
