#!/bin/sh
# The only way to push to main. Fetches, rebases your commits onto origin/main, checks
# every commit you are about to push, then pushes, retrying when another agent got there
# first. Never force-pushes, never resets: in a shared checkout `git reset --soft
# origin/main` once made later commits silently revert other sessions' work (2026-11-20).
#
#   tools/push.sh
set -eu
cd "$(git rev-parse --show-toplevel)"
branch=$(git symbolic-ref --short HEAD)
[ "$branch" = main ] || { echo "push: on $branch; experiment27 works on main" >&2; exit 2; }
git config core.hooksPath >/dev/null 2>&1 || sh tools/setup.sh
for attempt in 1 2 3 4 5; do
  git fetch -q origin main
  if ! git rebase -q --autostash origin/main; then
    git rebase --abort 2>/dev/null || true
    echo "push: rebase onto origin/main conflicts. Your commits touch a file someone else changed;" >&2
    echo "      resolve by hand (git rebase origin/main), never by reset or force." >&2
    exit 1
  fi
  if [ -z "$(git rev-list origin/main..HEAD)" ]; then echo "push: nothing to push"; exit 0; fi
  python3 tools/check.py --range origin/main..HEAD
  for c in $(git rev-list origin/main..HEAD); do
    git show --stat --format="  %h %s" "$c" | head -12
  done
  if git push -q origin HEAD:main; then
    echo "push: pushed $(git rev-parse --short HEAD)"; exit 0
  fi
  echo "push: rejected (attempt $attempt); refetching" >&2
  sleep $((attempt * 2))
done
echo "push: gave up after 5 attempts" >&2
exit 1
