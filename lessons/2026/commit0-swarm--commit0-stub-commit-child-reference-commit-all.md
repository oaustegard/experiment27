+++
id = "commit0-swarm--commit0-stub-commit-child-reference-commit-all"
kind = "gotcha"
title = "A Commit0 stub commit is a child of its reference commit, in all 16 lite repos"
source = "2026:commit0-swarm"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1409"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A Commit0 stub commit is a child of its reference commit, in all 16
  lite repos.** In a clone, `git diff HEAD~1` prints the original library. Give
  agents a one-commit repository built from `git archive` of the stub. Clearing
  history is not enough on its own: installing each library from PyPI for its
  dependencies leaves the original source in the uv cache, and other libraries'
  venvs carry targets as dependencies (cookiecutter's env holds jinja2 and
  marshmallow). Agents run as root, so audit the paths they name rather than
  trusting permissions. (`commit0-swarm/RESULTS.md` Integrity)
