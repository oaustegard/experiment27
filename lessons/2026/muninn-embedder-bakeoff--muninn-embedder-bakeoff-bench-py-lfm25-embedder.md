+++
id = "muninn-embedder-bakeoff--muninn-embedder-bakeoff-bench-py-lfm25-embedder"
kind = "method"
title = "- `muninn-embedder-bakeoff/bench.py`, `lfm25-embedder-remax_kb/bench_muninn.py`, `jina-int8-remax_kb/bench.py` — three independent reimplementations of the same"
source = "2026:muninn-embedder-bakeoff"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:5045"
section = "Duplication map"
tags = []
supersedes = []
+++
- `muninn-embedder-bakeoff/bench.py`, `lfm25-embedder-remax_kb/bench_muninn.py`,
  `jina-int8-remax_kb/bench.py` — three independent reimplementations of the
  same muninn-corpus R@5/R@10 harness (1238 chunks / 73 posts, chunk hits
  collapsed to distinct posts, fixed 5-query topical gold). **Still duplicated.**
  Not consolidated because the corpus is not present here, so a refactor could
  not be run — see "Not done" below.
