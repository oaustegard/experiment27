+++
id = "hybrid-code-index--more-retrieval-arms-not-monotonically-better-rrf"
kind = "gotcha"
title = "More retrieval arms is not monotonically better — RRF is unweighted, so a weak arm votes as loudly as a strong one"
source = "2026:hybrid-code-index"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3008"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **More retrieval arms is not monotonically better — RRF is unweighted, so a
  weak arm votes as loudly as a strong one.** Fusing dense + stored-BM25 scored
  24/24; adding ripgrep as a third arm dropped it to **22/24**. Fusion helps only
  when the arms fail on *different* queries and each is individually credible;
  an arm whose ranking is near-noise on one query class (rg on "find a file like
  this one": 3/9) actively drags the consensus. Test each arm alone before
  fusing, and add an arm only if the fused score improves — not because more
  signal sounds better. Related: **ripgrep cannot be a fusion arm for similarity
  queries at all**, because it returns a set rather than a ranking, and counting
  matched terms does not recover a ranking it never produced.
  (`hybrid-code-index/RESULTS.md`)
