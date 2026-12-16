+++
id = "temporal-routing-headroom--generated-task-fixture-that-embeds-tool-output"
kind = "gotcha"
title = "A generated task fixture that embeds tool output is not reproducible until you normalise the output"
source = "2026:temporal-routing-headroom"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4123"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **A generated task fixture that embeds tool output is not reproducible until you
  normalise the output.** `temporal-routing-headroom` bakes real pytest output into each
  generated bug report, and a `--check` rebuild diffed clean on the code and dirty on the
  fixtures: `3 failed in 0.04s` against `0.03s`, then
  `<solution.core.TTLCache object at 0x7fe53ed42c90>` against a different address. Both
  came from pytest, neither from the generator. Strip run durations and object addresses
  before writing captured output into a committed artifact, and keep a `--check` mode
  that rebuilds into a temp dir and diffs, or the fixtures drift from their seeds without
  anyone noticing. Timestamps and temp paths do the same thing in any golden file. (`temporal-routing-headroom/harness/build_tasks.py:trim_pytest`)
