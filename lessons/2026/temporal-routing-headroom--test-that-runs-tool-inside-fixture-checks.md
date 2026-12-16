+++
id = "temporal-routing-headroom--test-that-runs-tool-inside-fixture-checks"
kind = "gotcha"
title = "A test that runs a tool inside the fixture it checks will fail the next reproducibility check"
source = "2026:temporal-routing-headroom"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4079"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **A test that runs a tool inside the fixture it checks will fail the next
  reproducibility check.** Twice in one experiment: a `pytest` invocation with `cwd` set
  to the committed fixture left `__pycache__` there, which then showed as drift in a
  rebuild-and-diff and as tampering in a grader that compared directory entries. Both are
  gitignored, so neither showed in `git status`. Copy the fixture to a temp dir before
  running anything in it, and pass explicit ignores to the diff.
  (`temporal-routing-headroom/tests/test_harness.py`)
