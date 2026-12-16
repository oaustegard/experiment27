+++
id = "needle-bsky--declaring-sixth-tool-cactus-needle-costs-fixed"
kind = "gotcha"
title = "Declaring a sixth tool to Cactus Needle costs a fixed ~750 ms per turn; the seventh through eighteenth are free"
source = "2026:needle-bsky"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2788"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Declaring a sixth tool to Cactus Needle costs a fixed ~750 ms per turn; the
  seventh through eighteenth are free.** Median turn on 4 CPU cores: 284 ms at 5
  tools, 1034 ms at 6, 1109 ms at 18. Retrieval engages above five and embeds
  the query every turn. `tool_index_path` does not help — it caches the *tool*
  embeddings computed once at init, not the per-turn query embed (measured:
  1090–1124 ms with the index, 1150 ms without). Size agent catalogues at five
  or accept the flat penalty; there is no gradient in between.
  (`needle-bsky/results_latency_vs_catalogue.json`)
