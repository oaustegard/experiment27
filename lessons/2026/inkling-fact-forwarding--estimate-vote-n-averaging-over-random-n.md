+++
id = "inkling-fact-forwarding--estimate-vote-n-averaging-over-random-n"
kind = "method"
title = "Estimate vote@n by averaging over random n-subsets of the samples, not by taking the first n"
source = "2026:inkling-fact-forwarding"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:44"
section = "Cross-cutting principles"
tags = []
supersedes = []
+++
- **Estimate vote@n by averaging over random n-subsets of the samples, not by taking the first n.** On 79 tasks lane 0 scored 75.9% against 64.5% for the other 15
  lanes, by chance, and `vote@2` built from lanes 0 and 1 inflated the equal-budget baseline. Average pass@n in closed form (1 - C(m-k, n) / C(m, n)) and
  vote@n over seeded random subsets, and report first-n beside it. (`inkling-fact-forwarding/score.py`)
