#!/bin/sh
# One-time setup for a clone: route git hooks to .githooks/ so every commit runs tools/check.py.
set -e
cd "$(git rev-parse --show-toplevel)"
git config core.hooksPath .githooks
chmod +x .githooks/* tools/*.sh tools/*.py 2>/dev/null || true
echo "setup: hooks at .githooks/; push with tools/push.sh"
