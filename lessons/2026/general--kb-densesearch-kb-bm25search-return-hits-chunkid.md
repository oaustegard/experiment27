+++
id = "general--kb-densesearch-kb-bm25search-return-hits-chunkid"
kind = "gotcha"
title = "`KB._dense_search` and `KB._bm25_search` return `Hit`s with `chunk_id=''`"
source = "2026"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1838"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **`KB._dense_search` and `KB._bm25_search` return `Hit`s with `chunk_id=''`.**
  Only `KB.search` resolves ids from row numbers. Scoring the legs directly
  against gold chunk ids silently yields 0.000 at every k for every arm, which
  reads as "both retrieval modalities fail completely" rather than as a broken
  measurement. Resolve with `kb._chunk_id_at(h.row)`. A pre-registered positive
  control did not catch this because the control exercised the fused path — a
  control validates the path it runs and nothing else.
  (`toc-path-remax_kb/rescore_modalities.py`, `ERRORS.md` #2)
