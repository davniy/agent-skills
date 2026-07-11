#!/usr/bin/env python3
"""Minimal dependency-free validator for an Agent Skill directory."""

from __future__ import annotations

import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with YAML frontmatter")
    end = text.find("\n---\n", 4)
    if end < 0:
        raise ValueError("YAML frontmatter is not closed with ---")
    result: dict[str, str] = {}
    for raw_line in text[4:end].splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"Unsupported frontmatter line: {raw_line!r}")
        key, value = line.split(":", 1)
        result[key.strip()] = value.strip().strip('"').strip("'")
    return result


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    skill_file = root / "SKILL.md"
    if not skill_file.is_file():
        return [f"Missing {skill_file}"]

    try:
        text = skill_file.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return ["SKILL.md must be UTF-8"]

    try:
        metadata = parse_frontmatter(text)
    except ValueError as exc:
        return [str(exc)]

    name = metadata.get("name", "")
    description = metadata.get("description", "")

    if not name:
        errors.append("Frontmatter field 'name' is required")
    elif not NAME_RE.fullmatch(name):
        errors.append("name must match ^[a-z0-9]+(-[a-z0-9]+)*$")
    elif name != root.name:
        errors.append(f"name {name!r} must match directory name {root.name!r}")

    if not description:
        errors.append("Frontmatter field 'description' is required")
    elif len(description) > 1024:
        errors.append(f"description is {len(description)} characters; maximum is 1024")

    required = [
        root / "references" / "method.md",
        root / "references" / "blindspot-prompts.md",
        root / "references" / "grillme-comparison.md",
        root / "assets" / "design-unknowns-report.md",
        root / "evals" / "cases.md",
    ]
    for path in required:
        if not path.is_file():
            errors.append(f"Missing referenced file: {path.relative_to(root)}")

    return errors


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    errors = validate(root)
    if errors:
        print("Skill validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"OK: {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
