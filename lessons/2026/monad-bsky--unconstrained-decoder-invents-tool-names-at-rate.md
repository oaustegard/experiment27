+++
id = "monad-bsky--unconstrained-decoder-invents-tool-names-at-rate"
kind = "gotcha"
title = "An unconstrained decoder invents tool names, at a rate worth pricing"
source = "2026:monad-bsky"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2628"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **An unconstrained decoder invents tool names, at a rate worth pricing.**
  Fine-tuned Monad emitted names that were never declared (`get_posts`,
  `get_replies`, once `get_spammer.bsky.social`, assembled from the query's own
  handle) on **6.5% of queries after one epoch and 14.5% after three** — rising
  with training. A grammar compiled over the declared names makes this
  impossible rather than unlikely, which is a concrete reason to prefer a
  constrained decoder over a larger model. (`monad-bsky/RESULTS.md`)
