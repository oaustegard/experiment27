+++
id = "orchestrated-coding-pareto--per-token-price-not-cost-measure-tokens"
kind = "method"
title = "Per-token price is not cost — measure tokens-per-task before comparing tiers"
source = "2026:orchestrated-coding-pareto"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:5317"
section = "Not done"
tags = []
supersedes = []
+++
### Per-token price is not cost — measure tokens-per-task before comparing tiers

A model at 1/5 the per-token price that emits 6.7× the output tokens costs *more*
per solved task. `orchestrated-coding-pareto` measured Haiku 4.5 at 20.1k output
tokens/task vs Opus 5 at 3.0k on identical tasks (ratio worsening with task
difficulty), flipping the expected cost ranking at equal measured quality. Any
cheap-fleet argument made from a price sheet alone is unfounded until the
verbosity ratio is measured — and the ratio may be a harness/effort artifact, so
measure it in the deployment configuration, not in general.
