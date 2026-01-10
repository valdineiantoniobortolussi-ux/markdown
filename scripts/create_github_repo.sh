#!/usr/bin/env bash
set -euo pipefail

NAME=${1:-$(basename "$PWD")}
VIS=${2:-public}

if ! command -v gh >/dev/null 2>&1; then
  echo "GH CLI not found. Install and run 'gh auth login' first." >&2
  exit 1
fi

if [ "$VIS" = "private" ]; then
  FLAG="--private"
else
  FLAG="--public"
fi

echo "Creating GitHub repo $NAME ($VIS) and pushing code"
gh repo create "$NAME" $FLAG --source . --remote origin --push
