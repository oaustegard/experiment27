+++
id = "monad-bsky--measure-no-model-baseline-before-concluding-small"
kind = "gotcha"
title = "Measure the no-model baseline before concluding a small model earns its place"
source = "2026:monad-bsky"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2390"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Measure the no-model baseline before concluding a small model earns its
  place.** Twenty ordered regex rules over structural cues routed an 18-tool
  Bluesky catalogue at **0.833** routable against 0.722 for a two-stage Cactus
  Needle router and 0.778 for Needle's *oracle* five-tool ceiling — at 0.022 ms
  against 324 ms, four orders of magnitude. On unseen queries from a different
  template family the rules held at **0.824**, so this is not simply
  overfitting. What the models bought was refusal (0.625 vs the regex's 0.183 on
  unseen data, where a catch-all fallback swallows everything off-topic) and a
  confidence score. Catalogues whose tools are distinguished by argument *shape*
  — handles, URIs, DIDs — hand a regex most of the task; catalogues distinguished
  by intent do not. (`monad-bsky/regex_only.py`)
