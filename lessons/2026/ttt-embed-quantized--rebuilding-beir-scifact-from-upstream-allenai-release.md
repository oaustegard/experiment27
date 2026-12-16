+++
id = "ttt-embed-quantized--rebuilding-beir-scifact-from-upstream-allenai-release"
kind = "gotcha"
title = "Rebuilding BEIR SciFact from the upstream AllenAI release gets you 79.6% of the corpus and a green check suite"
source = "2026:ttt-embed-quantized"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1603"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Rebuilding BEIR SciFact from the upstream AllenAI release gets you 79.6% of
  the corpus and a green check suite.** When HF is unreachable, BEIR SciFact
  looks reconstructible from `scifact.s3-us-west-2.amazonaws.com/release/latest/data.tar.gz`.
  Three mappings are not guessable and all three matter: **BEIR's *test* split is
  AllenAI's *dev* claims** (AllenAI's test claims ship unlabelled); **relevance is
  `cited_doc_ids`, not `evidence`** (`evidence` is the SUPPORT/CONTRADICT subset
  — 209 pairs over 188 queries against BEIR's 339 over 300, which would have
  *inflated* nDCG by shrinking the denominator); and the pair count is **339, not
  the naive 340**, because one dev claim cites the same document twice. Get all
  three right, assert the four published cardinalities, and the rebuild still
  **differs from `BeIR/scifact` on 1,055 of 5,183 documents (20.4%)** — AllenAI's
  `abstract` sentences carry trailing whitespace at structured-abstract section
  boundaries (`"…detected.   \n RESULTS We propose…"`) that BEIR normalised away,
  and `" ".join(abstract)` preserves it. Downstream: per-document cosine 0.9990
  mean / 0.9766 min, **nDCG@10 0.7067 against 0.7152** from real BEIR text, with
  30% of judged-relevant documents affected and the gold doc's rank moving on
  60 of 339 pairs. **Both numbers sit inside the pre-registered 0.60–0.72 sanity
  band**, so neither the counts nor the band detects this. If you must rebuild,
  diff the strings when you next reach a host that serves the real thing —
  `ttt-embed-quantized/crosscheck_allenai.py` does exactly that and is the
  cheapest form of the check. (`ttt-embed-quantized/RESULTS.md`)
