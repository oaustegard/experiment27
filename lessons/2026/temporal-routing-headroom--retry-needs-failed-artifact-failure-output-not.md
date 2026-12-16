+++
id = "temporal-routing-headroom--retry-needs-failed-artifact-failure-output-not"
kind = "gotcha"
title = "A retry needs the failed artifact and the failure output, not the failed model's explanation of itself"
source = "2026:temporal-routing-headroom"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3968"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **A retry needs the failed artifact and the failure output, not the failed model's
  explanation of itself.** Two contradictory claims exist about what to hand a retry: the
  `agent-routing` skill measures a large win for carrying the prior attempt plus raw test
  output, and SWE-Router (arXiv 2607.00053) restarts its strong model from the task
  description on an uncited claim that the weak model's reasoning biases it toward the
  weak model's mistakes. Held at 5 tasks x 3 replicates with the patch and the failing
  assertions in both arms and only the prior run's stated diagnosis varying: 13/15 with it,
  12/15 without, 24,252 output tokens against 24,504. The whole difference was one
  replicate of the one task that flips in every comparison. The narrative neither helps nor
  anchors, so the win belongs entirely to the artifacts. Pass the diff and the test output;
  do not spend tokens serialising a rationale.
  (`temporal-routing-headroom/RESULTS.md`, `data/analysis_rung2_reasoning.json`)
