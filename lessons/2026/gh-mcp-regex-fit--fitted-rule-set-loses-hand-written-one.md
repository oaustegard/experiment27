+++
id = "gh-mcp-regex-fit--fitted-rule-set-loses-hand-written-one"
kind = "gotcha"
title = "A fitted rule set loses to a hand-written one because a fitter can only learn the surface forms it was shown"
source = "2026:gh-mcp-regex-fit"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2425"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A fitted rule set loses to a hand-written one because a fitter can only
  learn the surface forms it was shown.** Greedy precision-constrained covering
  (CN2/RIPPER shape, <=2-literal conjunctions, abstain rather than fall back)
  scored **0.984** on the phrasing family it was fitted to and **0.239** on a
  held-out family, where rules written by hand from the same schemas scored
  0.696 and **0.546** (McNemar p=1.7e-44). The learned rules are not memorising
  entities — the entity pools were disjoint — they are sensible rules like
  `tok:diff -> get_diff` that never fire on "what code does this PR actually
  change", where the rule's author writes `\b(diff|patch|changeset)\b` from knowledge of
  the language. Laplace-corrected scoring, min-coverage 8 and dropping bigrams
  each moved coverage and precision without moving accuracy (0.191-0.227). The
  one intervention that helped computes features against the schema at inference
  time instead of learning them. If you fit routing rules, budget for a synonym
  source the training queries do not contain. **And note who that author is:**
  the "hand-written" comparison arm was Claude reading the 50 schemas, not a
  person — so the real contrast is model reasoning compiled once into
  deterministic rules versus statistics fitted from a corpus, and the compiled
  arm won. Budget an offline model pass to author the rules; the artefact still
  runs at 0.04 ms with no inference cost. (`gh-mcp-regex-fit/fit.py`)
