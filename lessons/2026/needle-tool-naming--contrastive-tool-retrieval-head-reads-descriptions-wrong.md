+++
id = "needle-tool-naming--contrastive-tool-retrieval-head-reads-descriptions-wrong"
kind = "gotcha"
title = "A contrastive tool-retrieval head reads descriptions, and a wrong name hurts it more than a missing one"
source = "2026:needle-tool-naming"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2696"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A contrastive tool-retrieval head reads descriptions, and a wrong name hurts
  it more than a missing one.** Retrieval cost (oracle-5 accuracy minus
  full-catalogue accuracy) over the same variants: **0.056** with opaque names and
  real descriptions, **0.185** with real names and no descriptions, **0.278** with
  names rotated onto neighbours. If a catalogue is too big to render and a
  retrieval head is picking the subset, the descriptions are what it selects on —
  but note the decode uses them too, since the +26pp `auto`->`tuned` description
  rewrite in `needle-bsky` survives an oracle catalogue at +20.4pp.
  (`needle-tool-naming/RESULTS.md`)
