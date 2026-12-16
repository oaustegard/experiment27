+++
id = "gh-mcp-regex-fit--price-catch-all-fallback-rule-ablation-before"
kind = "gotcha"
title = "Price a catch-all fallback rule by ablation before shipping one: it can take abstention to zero for no accuracy"
source = "2026:gh-mcp-regex-fit"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2444"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Price a catch-all fallback rule by ablation before shipping one: it can take
  abstention to zero for no accuracy.** The same 73 hand-written rules with and
  without a catch-all scored abstention 0.925/0.950/0.867 against
  **0.000/0.000/0.000**, for accuracy deltas of +0.000, +0.000 and **+0.014**.
  This isolates `monad-bsky`'s 0.500 -> 0.183 refusal collapse to exactly that
  rule rather than to the rule set. A structural router should abstain and hand
  off; it should never own the decision that no tool applies.
  (`gh-mcp-regex-fit/handwritten.py --fallback`)
