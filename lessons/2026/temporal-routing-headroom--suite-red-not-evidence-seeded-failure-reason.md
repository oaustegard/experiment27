+++
id = "temporal-routing-headroom--suite-red-not-evidence-seeded-failure-reason"
kind = "gotcha"
title = "\"The suite is red\" is not evidence the seeded failure is the reason it is red"
source = "2026:temporal-routing-headroom"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4087"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **"The suite is red" is not evidence the seeded failure is the reason it is red.**
  `temporal-routing-headroom` generates bug-fix tasks by slicing a visible test file out
  of a hidden suite and seeding a bug, and its build-time check asserted the visible suite
  failed. Two of fourteen sliced suites failed on `NameError` instead: the slicer kept
  top-level constants and classes but dropped the non-test helper functions the hidden
  suites define for themselves. Both checks pass on a broken fixture because a suite that
  cannot resolve a name is also non-zero. Three of the four agent runs on those tasks then
  "fixed" the task by injecting the missing name through the repo's root `conftest.py` —
  a workaround for the harness, recorded as a trajectory about the bug. The invariant that
  works is the positive one: the fixture must be **green before the seeded defect** and
  red only after. Assert the failure mode too (no `NameError`, no collection error), not
  just the exit code. (`temporal-routing-headroom/RESULTS.md`)
