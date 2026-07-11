#!/usr/bin/env python3
"""Validate every skill and repository metadata without third-party packages."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

from skilllib import NAME_RE, discover_skills
from update_catalog import build

ROOT = Path(__file__).resolve().parents[1]
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def validate_markdown_links(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    for md in skill_dir.rglob("*.md"):
        text = md.read_text(encoding="utf-8")
        for raw_target in LINK_RE.findall(text):
            target = raw_target.strip().split()[0].strip("<>")
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path_part = target.split("#", 1)[0]
            if not path_part:
                continue
            resolved = (md.parent / path_part).resolve()
            try:
                resolved.relative_to(skill_dir.resolve())
            except ValueError:
                errors.append(f"{md.relative_to(ROOT)}: link escapes skill directory: {target}")
                continue
            if not resolved.exists():
                errors.append(f"{md.relative_to(ROOT)}: missing link target: {target}")
    return errors


def validate_skill(skill) -> list[str]:
    errors: list[str] = []
    directory_name = skill.path.name
    if not skill.name:
        errors.append(f"{skill.path.relative_to(ROOT)}: frontmatter field 'name' is required")
    elif not NAME_RE.fullmatch(skill.name):
        errors.append(f"{skill.path.relative_to(ROOT)}: invalid name {skill.name!r}")
    elif skill.name != directory_name:
        errors.append(
            f"{skill.path.relative_to(ROOT)}: name {skill.name!r} does not match directory {directory_name!r}"
        )
    if not skill.description:
        errors.append(f"{skill.path.relative_to(ROOT)}: description is required")
    elif len(skill.description) > 1024:
        errors.append(
            f"{skill.path.relative_to(ROOT)}: description has {len(skill.description)} characters; max 1024"
        )

    errors.extend(validate_markdown_links(skill.path))

    local_validator = skill.path / "scripts" / "validate_skill.py"
    if local_validator.is_file():
        completed = subprocess.run(
            [sys.executable, str(local_validator), str(skill.path)],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        if completed.returncode != 0:
            details = (completed.stdout + completed.stderr).strip()
            errors.append(
                f"{skill.path.relative_to(ROOT)}: specialized validator failed\n{details}"
            )
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check-catalog", action="store_true")
    args = parser.parse_args()

    errors: list[str] = []
    try:
        skills = discover_skills(ROOT)
    except (OSError, ValueError) as exc:
        print(f"Validation failed:\n- {exc}")
        return 1

    if not skills:
        errors.append("No skills found under skills/")

    names = [skill.name for skill in skills if skill.name]
    duplicates = sorted({name for name in names if names.count(name) > 1})
    for name in duplicates:
        errors.append(f"Duplicate skill name: {name}")

    for skill in skills:
        errors.extend(validate_skill(skill))

    if args.check_catalog:
        catalog_path = ROOT / "catalog.json"
        if not catalog_path.is_file():
            errors.append("catalog.json is missing; run make catalog")
        else:
            try:
                actual = json.loads(catalog_path.read_text(encoding="utf-8"))
                expected = build()
                if actual != expected:
                    errors.append("catalog.json is stale; run make catalog")
            except (OSError, json.JSONDecodeError) as exc:
                errors.append(f"catalog.json is invalid: {exc}")

    if errors:
        print("Validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"OK: {len(skills)} skill(s) validated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
