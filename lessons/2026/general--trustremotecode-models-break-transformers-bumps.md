+++
id = "general--trustremotecode-models-break-transformers-bumps"
kind = "gotcha"
title = "`trust_remote_code` models break on transformers bumps"
source = "2026"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3339"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **`trust_remote_code` models break on transformers bumps.** LFM2.5-Embedding's
  pinned remote code predates the `seq_idx` kwarg. Monkeypatch the *bound*
  method after model load to swallow unexpected kwargs — editing cached
  remote-code files is not viable. (`lfm25-embedder-remax_kb/lfm25_embedder.py`)
