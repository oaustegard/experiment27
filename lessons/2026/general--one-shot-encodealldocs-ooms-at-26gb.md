+++
id = "general--one-shot-encodealldocs-ooms-at-26gb"
kind = "gotcha"
title = "One-shot `encode(all_docs)` OOMs at ~26GB"
source = "2026"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3337"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **One-shot `encode(all_docs)` OOMs at ~26GB** on the attention-mask `Expand`
  broadcast for a few-thousand-doc corpus. Mini-batch the forward pass.
