+++
id = "ttt-embed-quantized--scifact-ndcg-10-small-retrieval-encoder"
kind = "anchor"
title = "SciFact nDCG@10, small retrieval encoder"
source = "2026:ttt-embed-quantized"
origin = "oaustegard/experiments@4625759a147e:ANCHORS.md:43"
section = "Published constants"
tags = []
supersedes = []
value = "≈ 0.60–0.72"
citation = "issue #33's pre-registered band; consistent with BEIR's published SciFact leaderboard for dense retrievers of this class"
covered_range = "dense retrievers of roughly this size; **binary-gain nDCG@10 only**"
gap = "**Wide, and demonstrated insufficient.** Two encodes differing on a fifth of the corpus scored **0.7152** (BEIR text) and **0.7067** (AllenAI rebuild) — both comfortably inside the band, which therefore certified a corpus it could not see was wrong. A band this loose also passes a pooling or prefix error costing a few points. Never the only check on document text."
+++
- **anchor**: SciFact nDCG@10, small retrieval encoder
- **value**: ≈ 0.60–0.72
- **source**: issue #33's pre-registered band; consistent with BEIR's published SciFact leaderboard for dense retrievers of this class
- **covered range**: dense retrievers of roughly this size; **binary-gain nDCG@10 only**
- **gap**: **Wide, and demonstrated insufficient.** Two encodes differing on a fifth of the corpus scored **0.7152** (BEIR text) and **0.7067** (AllenAI rebuild) — both comfortably inside the band, which therefore certified a corpus it could not see was wrong. A band this loose also passes a pooling or prefix error costing a few points. Never the only check on document text.
- **used in**: `ttt-embed-quantized/encode.py::ndcg_at_k`, `RESULTS.md`
