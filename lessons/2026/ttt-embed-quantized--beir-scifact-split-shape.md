+++
id = "ttt-embed-quantized--beir-scifact-split-shape"
kind = "anchor"
title = "BEIR SciFact split shape"
source = "2026:ttt-embed-quantized"
origin = "oaustegard/experiments@4625759a147e:ANCHORS.md:42"
section = "Published constants"
tags = []
supersedes = []
value = "5,183 docs / 1,109 claims / 300 test queries / 339 test qrels pairs"
citation = "Thakur et al., *BEIR*, arXiv:2104.08663 (NeurIPS 2021 D&B), table 2 + the published `BeIR/scifact` split"
covered_range = "**counts only** — the four cardinalities of the test split"
gap = "**Pins the split, not the strings.** It certifies that a rebuild from the upstream AllenAI release picked the right claims (dev, not test), the right relevance field (`cited_doc_ids`, not `evidence`) and deduped the one doubly-cited pair — but it cannot see wrong *document text*. **Gap measured, not hypothetical:** a reconstruction passing all four counts still differs from `BeIR/scifact` on **1,055 of 5,183 documents (20.4%)**. See `ttt-embed-quantized/crosscheck_allenai.py`."
+++
- **anchor**: BEIR SciFact split shape
- **value**: 5,183 docs / 1,109 claims / 300 test queries / 339 test qrels pairs
- **source**: Thakur et al., *BEIR*, arXiv:2104.08663 (NeurIPS 2021 D&B), table 2 + the published `BeIR/scifact` split
- **covered range**: **counts only** — the four cardinalities of the test split
- **gap**: **Pins the split, not the strings.** It certifies that a rebuild from the upstream AllenAI release picked the right claims (dev, not test), the right relevance field (`cited_doc_ids`, not `evidence`) and deduped the one doubly-cited pair — but it cannot see wrong *document text*. **Gap measured, not hypothetical:** a reconstruction passing all four counts still differs from `BeIR/scifact` on **1,055 of 5,183 documents (20.4%)**. See `ttt-embed-quantized/crosscheck_allenai.py`.
- **used in**: `ttt-embed-quantized/crosscheck_allenai.py`; originally `encode_scifact.py::verify_shape` (PR #35, closed)
