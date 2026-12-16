+++
id = "temporal-routing-headroom--frontier-model-at-high-effort-falls-stop"
kind = "gotcha"
title = "A frontier model at high effort falls for a stop-early trap as readily as a cheap one at low effort"
source = "2026:temporal-routing-headroom"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4054"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **A frontier model at high effort falls for a stop-early trap as readily as a cheap one
  at low effort.** The same experiment seeded bugs whose one wrong assumption appears at
  two call sites, so repairing the first turns the visible tests green while hidden tests
  stay red. Opus 5 at effort high and Sonnet 5 at effort low failed identically on three of
  four such tasks. Each left the exact residue the fixture predicted. Effort and tier buy
  depth on the cause a run is already looking at; neither prompts it to ask whether a
  second site shares the assumption. If your eval assumes the expensive tier is more
  thorough rather than more capable, check that assumption before routing on it.
  (`temporal-routing-headroom/RESULTS.md`)
