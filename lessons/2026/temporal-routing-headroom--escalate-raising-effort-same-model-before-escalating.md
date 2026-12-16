+++
id = "temporal-routing-headroom--escalate-raising-effort-same-model-before-escalating"
kind = "gotcha"
title = "Escalate by raising effort on the same model before escalating to a bigger one - the tier jump can cost 2.5x and buy nothing"
source = "2026:temporal-routing-headroom"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3989"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **Escalate by raising effort on the same model before escalating to a bigger one - the
  tier jump can cost 2.5x and buy nothing.** From an identical failed first attempt plus
  the failing assertions, Opus 5 at effort high and Sonnet 5 at effort medium rescued the
  same 4 of 5 tasks and both missed the same fifth. Opus spent 32,504 output tokens,
  Sonnet 11,691. Composed into full cascades over the same first rung: 13/14 solved at
  0.31x the cost of always-Opus with the same-model rung, 0.76x with the tier jump. The
  real gap is wider than the token ratio, because caches are model-scoped with no escape
  hatch, so a tier jump discards the first rung's prefix entirely while a same-model rung
  keeps at least the tools and system tiers (an effort change still invalidates the
  messages cache on every model). Measure the cheap model one effort step up before
  reaching for the expensive one.
  (`temporal-routing-headroom/RESULTS.md`, `data/analysis_agent_routing_arm.json`)
