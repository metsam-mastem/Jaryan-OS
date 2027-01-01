#!/usr/bin/env python3
"""Validate local Markdown links in the Nemati Complex case-study package."""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "projects" / "nemati-complex-case-study"
LINK = re.compile(r"!?(?:\[[^\]]*\])\(([^)]+)\)")


def validate() -> list[str]:
    errors: list[str] = []
    if not DOCS.is_dir():
        return [f"case-study directory not found: {DOCS}"]
    for source in sorted(DOCS.rglob("*.md")):
        content = source.read_text(encoding="utf-8")
        for raw in LINK.findall(content):
            target = raw.strip().split()[0].strip("<>")
            if not target or target.startswith(("https://", "http://", "mailto:", "#")):
                continue
            path_part = unquote(target.split("#", 1)[0].split("?", 1)[0])
            if not path_part:
                continue
            resolved = (source.parent / path_part).resolve()
            if resolved != ROOT and ROOT not in resolved.parents:
                errors.append(f"{source.relative_to(ROOT)}: link escapes repository: {target}")
            elif not resolved.exists():
                errors.append(f"{source.relative_to(ROOT)}: broken local link: {target}")
    return errors


if __name__ == "__main__":
    problems = validate()
    if problems:
        print("\n".join(f"ERROR: {problem}" for problem in problems))
        sys.exit(1)
    print("PASS: Nemati case-study Markdown local links resolve")
