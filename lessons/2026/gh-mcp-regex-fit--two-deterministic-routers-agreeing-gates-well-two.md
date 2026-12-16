+++
id = "gh-mcp-regex-fit--two-deterministic-routers-agreeing-gates-well-two"
kind = "gotcha"
title = "Two *deterministic* routers agreeing gates as well as two models agreeing, at microseconds instead of 11x latency"
source = "2026:gh-mcp-regex-fit"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2452"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Two *deterministic* routers agreeing gates as well as two models agreeing,
  at microseconds instead of 11x latency.** A fitted decision list and a
  hand-written rule set naming the same target were right **0.775** (held-out
  templates) and **0.867** (hand-authored) over ~0.20 coverage, against 0.628
  and 0.667 ungated — the same shape as `monad-bsky/synergy.py`'s two-model
  0.880 at 0.455, without a second model in the loop. Weaker independence than
  two models have (shared cue layer and catalogue), so read it as optimistic;
  where they disagreed the hand arm was right 0.518/0.533 against the fitted
  arm's 0.202/0.333. (`gh-mcp-regex-fit/agreement.py`)
