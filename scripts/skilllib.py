#!/usr/bin/env python3
"""Shared dependency-free helpers for the skills repository."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


@dataclass(frozen=True)
class Skill:
    name: str
    description: str
    path: Path
    license: str = ""
    compatibility: str = ""


def parse_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError(f"{path}: SKILL.md must start with YAML frontmatter")
    end = text.find("\n---\n", 4)
    if end < 0:
        raise ValueError(f"{path}: YAML frontmatter is not closed")

    result: dict[str, str] = {}
    for raw in text[4:end].splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if raw[:1].isspace():
            # Nested metadata is allowed but is not needed by repository tooling.
            continue
        if ":" not in raw:
            raise ValueError(f"{path}: unsupported frontmatter line {raw!r}")
        key, value = raw.split(":", 1)
        result[key.strip()] = value.strip().strip('"').strip("'")
    return result


def discover_skills(root: Path) -> list[Skill]:
    skills_dir = root / "skills"
    result: list[Skill] = []
    if not skills_dir.is_dir():
        return result
    for directory in sorted(p for p in skills_dir.iterdir() if p.is_dir()):
        skill_file = directory / "SKILL.md"
        if not skill_file.is_file():
            continue
        meta = parse_frontmatter(skill_file)
        result.append(
            Skill(
                name=meta.get("name", ""),
                description=meta.get("description", ""),
                path=directory,
                license=meta.get("license", ""),
                compatibility=meta.get("compatibility", ""),
            )
        )
    return result
