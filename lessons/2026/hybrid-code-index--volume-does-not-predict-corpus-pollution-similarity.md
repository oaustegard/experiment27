+++
id = "hybrid-code-index--volume-does-not-predict-corpus-pollution-similarity"
kind = "gotcha"
title = "Volume does not predict corpus pollution — similarity to real queries does"
source = "2026:hybrid-code-index"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3019"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Volume does not predict corpus pollution — similarity to real queries does.**
  Two dilution cases in the same tool, opposite outcomes: 173 `run_NN.md` model
  generations at **20%** of the corpus measurably crowded out real answers
  (keyword agreement 8/10 → 10/10 once excluded), while generated `.json` results
  data at **79%** of the corpus was completely **inert** (24/24 fused, with and
  without). The difference is that the model output was topically on-subject
  *prose* competing directly with real answers, whereas JSON is lexically alien —
  the encoder maps it somewhere no natural query goes. So do not reach for a
  build-time exclusion on size or share; measure whether the content is
  *reachable* by the queries you serve. It is not free either way: the lexical
  arm's postings inflated 1 MB → 6.36 MB (138k terms) on the JSON.
  (`hybrid-code-index/RESULTS.md`)
