#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'USAGE'
Usage: ./scripts/publish-github.sh <owner>/<repo> [--public|--private]
USAGE
}

[[ $# -ge 1 ]] || { usage >&2; exit 2; }
REPO="$1"
VISIBILITY="--public"
shift

while [[ $# -gt 0 ]]; do
  case "$1" in
    --public|--private) VISIBILITY="$1" ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown option: $1" >&2; usage >&2; exit 2 ;;
  esac
  shift
done

command -v gh >/dev/null 2>&1 || {
  echo "GitHub CLI 'gh' is not installed" >&2
  exit 1
}

gh auth status >/dev/null

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

python3 scripts/validate.py --check-catalog

if [[ -n "$(git status --porcelain)" ]]; then
  echo "Working tree is not clean. Commit or stash changes before publishing." >&2
  exit 1
fi

if git remote get-url origin >/dev/null 2>&1; then
  echo "Remote 'origin' already exists: $(git remote get-url origin)" >&2
  exit 1
fi

gh repo create "$REPO" "$VISIBILITY" --source=. --remote=origin --push
