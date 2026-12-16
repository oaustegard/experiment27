+++
id = "bekko-embedding-bench--retrieval-sidecar-code-repo-should-not-carry"
kind = "method"
title = "A retrieval sidecar for a *code repo* should not carry the corpus text — the working tree already is the corpus"
source = "2026:bekko-embedding-bench"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:151"
section = "Cross-cutting principles"
tags = []
supersedes = []
+++
- **A retrieval sidecar for a *code repo* should not carry the corpus text — the
  working tree already is the corpus.** Storing `(path, start-line)` pointers
  instead of chunk bodies took the non-vector half of a scikit-learn index from
  **11.3 MB to 0.04 MB gzipped**, making a whole sidecar **0.56 MB at 1-bit /
  1.08 MB at 2-bit against a 14.1 MB source tree (4.0% / 7.7%)**. Staleness is
  also a non-issue if updates are incremental: measured churn over 197
  code-touching sklearn commits is **median 2 files / mean 3.9 / p90 7**, at
  ~16.9 chunks per file, so a median commit invalidates ~34 chunks — **1.9 s** to
  re-encode with a small model against ~10 min for a full rebuild. Requires a
  mutable index format (`.kb` v1 is immutable; v2 `.kbi`/`.kbc` has tombstones).
  The binding constraint is **not** size or freshness — it is that the dense arm
  only ties `rg`, so build it as a fusion partner, not a replacement.
  (`bekko-embedding-bench/RESULTS.md`)
