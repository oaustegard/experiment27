+++
id = "remax-kb-lexical-ablation--stemming-fusion-mode-remaxkb"
kind = "method"
title = "Stemming and fusion mode in remax_kb (remax-kb-lexical-ablation)"
source = "2026:remax-kb-lexical-ablation"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:6610"
section = "Not done"
tags = []
supersedes = []
+++
### Stemming and fusion mode in remax_kb (remax-kb-lexical-ablation)

- **With remax_kb's default RRF, a weak lexical leg can pull fused results below the dense leg alone.** On 150
  site queries that avoid their passage's long words, unstemmed BM25 alone scored 33.3% page hit@5, the 1-bit dense
  leg 61.3%, and their RRF 50.7%: rank fusion gives each leg an equal vote whatever its quality. Weighted fusion at
  dense weight 0.7 scored 62.7% from the same two legs. Check each leg alone before fusing, and try weighted fusion
  before improving the weak leg. (`remax-kb-lexical-ablation/RESULTS.md`, findings 3-4)
- **Stemming a BM25 leg helps under RRF and not under weighted fusion.** Snowball stemming raised RRF results by 2.1
  recall@10 on skill docs and 2.6 nDCG@10 on SciFact; at dense weight 0.7 no stemmer moved any of five sets by more
  than 0.5. Stopword removal moved nothing either way, since BM25's IDF already discounts frequent words. Porter's
  steps 1a-1c (plurals, -ed, -ing, final y; 20 lines) came within 1 point of Snowball on every set, which matters
  when a second reader in another language has to tokenize identically. (`remax-kb-lexical-ablation/RESULTS.md`)
- **bm25s's `tokenize` takes a stemmer object with a `stemWords(list)` method**, so a hand-written stemmer slots in
  as a two-line class (`remax-kb-lexical-ablation/score.py`, `Light`). Its default is `stopwords="english"`;
  remax_kb passes `stopwords=None` explicitly.
