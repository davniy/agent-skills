#!/usr/bin/env python3
"""Generate catalog.json from skills/*/SKILL.md."""

from __future__ import annotations

import json
from pathlib import Path

from skilllib import discover_skills

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "catalog.json"


def build() -> dict[str, object]:
    skills = discover_skills(ROOT)
    return {
        "schema_version": 1,
        "skills": [
            {
                "name": skill.name,
                "description": skill.description,
                "path": skill.path.relative_to(ROOT).as_posix(),
                "license": skill.license or None,
                "compatibility": skill.compatibility or None,
            }
            for skill in skills
        ],
    }


def main() -> int:
    OUT.write_text(
        json.dumps(build(), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Updated {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
