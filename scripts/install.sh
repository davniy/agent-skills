#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TARGET="agents"
SCOPE="project"
PROJECT_DIR="$PWD"
FORCE=0
ALL=0
SKILLS=()

usage() {
  cat <<'USAGE'
Usage:
  ./scripts/install.sh <skill> [<skill> ...] [options]
  ./scripts/install.sh --all [options]

Options:
  --project <dir>       Install into a project (default: current directory)
  --global              Install into the current user's home directory
  --target agents       Use .agents/skills or ~/.agents/skills (default)
  --target opencode     Use .opencode/skills or ~/.config/opencode/skills
  --force               Replace an existing installed skill
  -h, --help            Show this help
USAGE
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --all) ALL=1; shift ;;
    --project)
      [[ $# -ge 2 ]] || { echo "--project requires a directory" >&2; exit 2; }
      SCOPE="project"; PROJECT_DIR="$2"; shift 2 ;;
    --global) SCOPE="global"; shift ;;
    --target)
      [[ $# -ge 2 ]] || { echo "--target requires agents or opencode" >&2; exit 2; }
      TARGET="$2"; shift 2 ;;
    --force) FORCE=1; shift ;;
    -h|--help) usage; exit 0 ;;
    --*) echo "Unknown option: $1" >&2; usage >&2; exit 2 ;;
    *) SKILLS+=("$1"); shift ;;
  esac
done

[[ "$TARGET" == "agents" || "$TARGET" == "opencode" ]] || {
  echo "Invalid target: $TARGET" >&2; exit 2;
}

if [[ $ALL -eq 1 && ${#SKILLS[@]} -gt 0 ]]; then
  echo "Use either --all or explicit skill names" >&2
  exit 2
fi

if [[ $ALL -eq 1 ]]; then
  while IFS= read -r path; do
    SKILLS+=("$(basename "$(dirname "$path")")")
  done < <(find "$ROOT/skills" -mindepth 2 -maxdepth 2 -name SKILL.md -type f | sort)
fi

if [[ ${#SKILLS[@]} -eq 0 ]]; then
  echo "Specify at least one skill or --all" >&2
  usage >&2
  exit 2
fi

if [[ "$SCOPE" == "global" ]]; then
  if [[ "$TARGET" == "agents" ]]; then
    DEST_ROOT="$HOME/.agents/skills"
  else
    DEST_ROOT="$HOME/.config/opencode/skills"
  fi
else
  PROJECT_DIR="$(cd "$PROJECT_DIR" && pwd)"
  if [[ "$TARGET" == "agents" ]]; then
    DEST_ROOT="$PROJECT_DIR/.agents/skills"
  else
    DEST_ROOT="$PROJECT_DIR/.opencode/skills"
  fi
fi

mkdir -p "$DEST_ROOT"

for skill in "${SKILLS[@]}"; do
  SOURCE="$ROOT/skills/$skill"
  DEST="$DEST_ROOT/$skill"
  [[ -f "$SOURCE/SKILL.md" ]] || { echo "Unknown skill: $skill" >&2; exit 1; }

  python3 "$ROOT/scripts/validate.py" --check-catalog >/dev/null

  if [[ -e "$DEST" ]]; then
    if [[ $FORCE -ne 1 ]]; then
      echo "Already exists: $DEST (use --force to replace)" >&2
      exit 1
    fi
    rm -rf "$DEST"
  fi
  cp -R "$SOURCE" "$DEST"
  echo "Installed $skill -> $DEST"
done
