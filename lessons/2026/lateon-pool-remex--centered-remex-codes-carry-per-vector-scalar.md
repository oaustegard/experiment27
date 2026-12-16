+++
id = "lateon-pool-remex--centered-remex-codes-carry-per-vector-scalar"
kind = "gotcha"
title = "Centered remex codes carry a per-vector scalar; count it"
source = "2026:lateon-pool-remex"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3275"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Centered remex codes carry a per-vector scalar; count it.** remex 2.1's centered `CompressedVectors` hold
  `norms` = ‖x−μ‖ and `mean_dots` = μ·(x−μ) per row in float32. For unit-norm x both follow from one number
  (‖x−μ‖² = 1 − 2μ·x + ‖μ‖²): store μ·(x−μ) as fp16 (2 B), not μ·x, whose fp16 spacing near ‖μ‖² ≈ 0.95 is
  20× coarser on an anisotropic head. Rebuilt fields give identical retrieval. At 1 bit, 128-d it adds 12.5% to
  the 16 code bytes; `token-pooling-remex` counted codes only. Decoding with the corpus-average scalar instead
  moved 1-bit nDCG by +0.025 on SciFact and −0.005 on NFCorpus, so the bytes are neither free nor reliably
  needed. (`lateon-pool-remex/RESULTS.md` finding 5)
