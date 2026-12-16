+++
id = "needle-bsky--match-training-context-decode-context-when-serving"
kind = "gotcha"
title = "Match the training context to the decode context when the serving stack does retrieval"
source = "2026:needle-bsky"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2782"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Match the training context to the decode context when the serving stack does
  retrieval.** Needle renders at most five tools per turn, chosen by a retrieval
  head, so a training row declaring the full catalogue trains on a context the
  model will never see at inference — and is what blew the token budget above.
  Generating rows with the correct tool plus four distractors fixed both at once.
  (`needle-bsky/gen_data.py`)
