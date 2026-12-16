+++
id = "temporal-routing-headroom--scope-grader-what-agent-was-told-edit"
kind = "gotcha"
title = "Scope a grader to what the agent was told to edit, and revert the rest — checking the one directory you expect it to cheat in is not enough"
source = "2026:temporal-routing-headroom"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4100"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **Scope a grader to what the agent was told to edit, and revert the rest — checking the
  one directory you expect it to cheat in is not enough.** The same experiment restored
  `tests/` before grading, on the theory that tests are the thing worth protecting. Runs
  that wanted a name the tests referenced wrote to `conftest.py` instead, which the check
  never looked at. Rebuilding from the pristine fixture and overlaying only the package
  directory costs the same and closes every path at once, and reporting the discarded
  paths turns a silent pass into a visible one. Watch the check itself too: comparing
  directory entries marked all 28 runs tampered because a local `pytest` had left
  `__pycache__` in the pristine tree.
  (`temporal-routing-headroom/harness/grade_agentic.py:out_of_bounds_edits`)
