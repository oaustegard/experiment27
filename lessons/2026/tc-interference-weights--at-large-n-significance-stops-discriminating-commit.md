+++
id = "tc-interference-weights--at-large-n-significance-stops-discriminating-commit"
kind = "method"
title = "At large N, significance stops discriminating — commit an effect-size floor first"
source = "2026:tc-interference-weights"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:5208"
section = "Not done"
tags = []
supersedes = []
+++
### At large N, significance stops discriminating — commit an effect-size floor first

The power entry under "Numerical / ML gotchas" covers being *under*powered. This
is the mirror failure: past some N every difference clears p < 0.05, the
significance test degenerates into a sample-size report, and a headline built on
it survives no honest re-reading.

`tc-interference-weights/RESULTS.md` — with 1B tokens per weight estimate,
Anthropic's note reports 47.6% of virtual weights having positive mean
helpfulness and rests "the model is still dense in this basis" on it. Their own
appendix computes a region of practical equivalence: at their own naive
yardstick (the model's total loss budget spread over its 331M weights,
eps = 1.5e-8 nats/token), **90.1% of weights are practically zero and 2.9% are
positive** — population-weighted, ~9.6M weights against a 2.9M-parameter model.
That converges with their own helpfulness-mass estimate (2.43% density holds 90%
of positive mass) and with Fisher pruning (30% density costs 0.0107 nats). Three
routes land on 2-3%; only the sign-of-the-mean route reaches the Discussion.

The floor has to be chosen from the problem, not from the data: what change in
the outcome would alter a decision? Then report the fraction clearing it in the
main line, next to the p-value, not instead of it. An eps chosen after seeing the
distribution is a post-hoc filter and inherits every objection to one.

**Use when:** n is large enough that the confidence intervals are narrow
relative to the quantity's natural scale — big token counts, exhaustive pair
enumerations, full-corpus sweeps.
