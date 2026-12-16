+++
id = "hybrid-code-index--seed-derived-rotation-reconstructed-per-query-can"
kind = "gotcha"
title = "A seed-derived rotation reconstructed per query can dominate query latency — and this is the third time it has bitten in this repo"
source = "2026:hybrid-code-index"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2850"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A seed-derived rotation reconstructed per query can dominate query latency —
  and this is the third time it has bitten in this repo.** A hybrid index's query
  measured ~400 ms, of which 270 ms was charged to "decode". The actual decode of
  858 vectors is 22 ms; **200 ms was rebuilding a Haar rotation** (Householder QR,
  O(d^3) at d=384) on every single query. Prior instances: `remax_kb`'s
  `_stacked_simhash_encode` rebuilding k rotations per query (87% of query time,
  `bekko-embedding-bench`), and `repo-index` regenerating its rotation from seed
  (fixed by committing `rotation.npy`). Two fixes, and the cheaper one is not the
  obvious one: persisting a d=384 Haar matrix costs 576 KB, whereas
  `rotation="rht"` **builds in 6.2 ms instead of 171 ms and costs nothing** — and
  remex measured RHT as retrieval-indistinguishable from Haar (-0.0001 +/- 0.0013,
  experiments#11). Prefer the cheap construction over the stored matrix when the
  library offers one. Check where the time actually goes before believing a
  profile label: "decode" was 90% not-decode.
  (`hybrid-code-index/RESULTS.md`)
