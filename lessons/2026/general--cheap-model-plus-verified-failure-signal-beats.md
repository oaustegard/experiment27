+++
id = "general--cheap-model-plus-verified-failure-signal-beats"
kind = "gotcha"
title = "A cheap model plus a verified failure signal beats an expensive model plus the original prompt, on the same tasks"
source = "2026"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4025"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **A cheap model plus a verified failure signal beats an expensive model plus the original
  prompt, on the same tasks.** In the same experiment Opus 5 at effort high, starting from
  the issue text, fell into a stop-early trap on three tasks. Opus starting from Sonnet's
  rejected patch and the failing assertions fixed all three. Always-Opus scored 10/14;
  Sonnet-then-Opus-on-failure scored 13/14 for less money, invoking the expensive tier on 5
  of 14 tasks. When a pipeline underperforms, look for a missing feedback channel before
  reaching for a bigger model.
