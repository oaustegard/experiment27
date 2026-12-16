+++
id = "mice-p-remex--when-test-set-too-small-resolve-codec"
kind = "gotcha"
title = "When a test set is too small to resolve a codec delta, measure ranking agreement with the uncompressed scorer instead"
source = "2026:mice-p-remex"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3198"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **When a test set is too small to resolve a codec delta, measure ranking agreement with the
  uncompressed scorer instead.** Per-query Spearman over the reranked candidates and top-10
  overlap need no judgements; on SciFact's 41 queries every nDCG@10 CI was +/-0.03 while
  Spearman ordered the arms (0.915 / 0.975 / 0.991) the same way the 169-query NFCorpus nDCG
  did. (`mice-p-remex/ERRORS.md` #4)
