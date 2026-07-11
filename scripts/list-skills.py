#!/usr/bin/env python3
"""Print the repository skill catalog."""

from __future__ import annotations

from pathlib import Path

from skilllib import discover_skills

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    skills = discover_skills(ROOT)
    if not skills:
        print("No skills found")
        return 0
    width = max(len(skill.name) for skill in skills)
    for skill in skills:
        print(f"{skill.name:<{width}}  {skill.description}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
