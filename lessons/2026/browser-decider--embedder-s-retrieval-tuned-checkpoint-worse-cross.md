+++
id = "browser-decider--embedder-s-retrieval-tuned-checkpoint-worse-cross"
kind = "method"
title = "An embedder's retrieval-tuned checkpoint is a worse cross-encoder start than its MLM base (browser-decider)"
source = "2026:browser-decider"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:6127"
section = "Not done"
tags = []
supersedes = []
+++
### An embedder's retrieval-tuned checkpoint is a worse cross-encoder start than its MLM base (browser-decider)

- **Finding.** Fine-tuned as a typed-decision cross-encoder (a head on each option's `[MASK]` state), the Ettin-17m
  checkpoint that ettin-native had tuned for Bluesky retrieval reached 0.636 ± 0.008 against 0.714 ± 0.005 from stock
  `jhu-clsp/ettin-encoder-17m`, three seeds each, with the largest loss on ordinal score questions (0.545 vs 0.679).
- **Rule.** Contrastive tuning for pooled sentence vectors does not carry over to tasks that read individual token
  states; start a token-level head from the MLM checkpoint and reuse only the compression format. (`browser-decider/RESULTS.md`)
