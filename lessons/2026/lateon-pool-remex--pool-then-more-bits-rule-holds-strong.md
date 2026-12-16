+++
id = "lateon-pool-remex--pool-then-more-bits-rule-holds-strong"
kind = "gotcha"
title = "The pool-then-more-bits rule holds on a strong ColBERT never trained for pooling, by about 0.01, and letting the codec set how much to pool does not beat uniform pooling"
source = "2026:lateon-pool-remex"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3261"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **The pool-then-more-bits rule holds on a strong ColBERT never trained for pooling, by about 0.01, and letting
  the codec set how much to pool does not beat uniform pooling.** LateOn (ModernBERT, 128-d), scored through remex's
  own `RemexIndex` search, four seeds: half the tokens at 2 bits beats unpooled 1-bit codes by +0.012 / +0.008
  nDCG@10 (SciFact / NFCorpus, intervals clear of zero) at 16% fewer bytes; a quarter at 4 bits by +0.012 / +0.006
  (intervals from −0.001). A Ward cut at "pooling error ≤ the codec's per-token error" scores +0.0095 / −0.0034
  against uniform pooling at the same size, and its token selection splits the same way in floats (+0.013 / −0.007).
  Default: uniform pooling, ≥2 bits. remex ≥ 2.2.0 takes the pooling module as `RemexIndex(..., token_pooling=...)`.
  (`lateon-pool-remex/RESULTS.md`)
