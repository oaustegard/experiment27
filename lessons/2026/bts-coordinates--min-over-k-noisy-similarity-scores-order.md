+++
id = "bts-coordinates--min-over-k-noisy-similarity-scores-order"
kind = "method"
title = "Min-over-k of noisy similarity scores is an order statistic — null it with random probes before believing it"
source = "2026:bts-coordinates"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:50"
section = "Cross-cutting principles"
tags = []
supersedes = []
+++
- **Min-over-k of noisy similarity scores is an order statistic — null it with
  random probes before believing it.** `bts-coordinates` ranked a cross-field
  target 5th of 1101 using the single best of 12 LLM-named semantic axes, and
  read that as evidence the naming step exposed a real direction. Twelve titles
  drawn at random from the same pool, used as axes, land the target in the top
  10 about half the time (median best-of-12 = 10, best draw 2, over 20 draws).
  The real axes' 5 sits near the 20th percentile of that distribution. Taking a
  min or max over k probes buys roughly k tries at the tail, and with k = 12
  over 1100 documents that alone reaches the top 1%. The null costs one cached
  embedding pass and no LLM calls. Run it on any best-of-k, max-over-k, or
  any-probe-hits metric. (`bts-coordinates/null_control.py`, `RESULTS.md`)
