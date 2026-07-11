#!/usr/bin/env python3
"""Create a minimal new skill scaffold."""

from __future__ import annotations

import argparse
from pathlib import Path

from skilllib import NAME_RE

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("name")
    parser.add_argument("--description", required=True)
    parser.add_argument("--language", default="ru")
    parser.add_argument("--category", default="engineering")
    args = parser.parse_args()

    if not NAME_RE.fullmatch(args.name):
        parser.error("name must match ^[a-z0-9]+(-[a-z0-9]+)*$")
    if not 1 <= len(args.description) <= 1024:
        parser.error("description must contain 1-1024 characters")

    target = ROOT / "skills" / args.name
    if target.exists():
        parser.error(f"{target.relative_to(ROOT)} already exists")

    for directory in ("assets", "references", "evals", "scripts"):
        (target / directory).mkdir(parents=True, exist_ok=True)
        (target / directory / ".gitkeep").write_text("", encoding="utf-8")

    (target / "SKILL.md").write_text(
        f"""---
name: {args.name}
description: {args.description}
license: MIT
compatibility: Codex and OpenCode
metadata:
  language: {args.language}
  category: {args.category}
---

# {args.name}

## Когда применять

Опишите признаки задачи, по которым агент должен выбрать этот скилл.

## Когда не применять

Опишите границы и близкие сценарии, для которых нужен другой подход.

## Порядок работы

1. Исследуйте доступный контекст.
2. Выполните специализированный процесс.
3. Проверьте условия готовности.
4. Сформируйте ожидаемый результат.

## Условия остановки

Опишите факты и решения, при которых агент должен остановиться или обратиться к пользователю.
""",
        encoding="utf-8",
    )
    (target / "README.md").write_text(
        f"# {args.name}\n\nОбъясните назначение, случаи применения и приведите короткие примеры запуска.\n",
        encoding="utf-8",
    )
    print(f"Created {target.relative_to(ROOT)}")
    print("Next: fill SKILL.md, add evals, run 'make catalog && make validate'")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
