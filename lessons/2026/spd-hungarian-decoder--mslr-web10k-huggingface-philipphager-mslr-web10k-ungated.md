+++
id = "spd-hungarian-decoder--mslr-web10k-huggingface-philipphager-mslr-web10k-ungated"
kind = "gotcha"
title = "MSLR-WEB10K is on HuggingFace as `philipphager/MSLR-WEB10k`, ungated, three parquets (train 260 MB, validation 85 MB, test 86 MB), one row per query with `labels` and `features` as nested lists"
source = "2026:spd-hungarian-decoder"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1820"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **MSLR-WEB10K is on HuggingFace as `philipphager/MSLR-WEB10k`, ungated, three
  parquets (train 260 MB, validation 85 MB, test 86 MB), one row per query with
  `labels` and `features` as nested lists.** Real learning-to-rank data with
  graded relevance 0-4 and 136 features, and the cheapest way to get honest
  NDCG on 50-item slates without an LLM in the loop: take the top 50 per query
  by feature 110 (BM25 whole document, 0-indexed 109) and the slate is a
  realistic reranking pool. 5,323 train and 1,785 test slates survive the
  n >= 50 filter. (`spd-hungarian-decoder/prep_data.py`)
