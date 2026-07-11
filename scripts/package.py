#!/usr/bin/env python3
"""Build zip and tar.gz archives for every skill."""

from __future__ import annotations

import shutil
from pathlib import Path

from skilllib import discover_skills

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"


def main() -> int:
    DIST.mkdir(exist_ok=True)
    for skill in discover_skills(ROOT):
        base = DIST / skill.name
        shutil.make_archive(str(base), "zip", skill.path.parent, skill.path.name)
        shutil.make_archive(str(base), "gztar", skill.path.parent, skill.path.name)
        print(f"Built dist/{skill.name}.zip and dist/{skill.name}.tar.gz")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
