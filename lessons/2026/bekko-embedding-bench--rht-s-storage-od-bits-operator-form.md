+++
id = "bekko-embedding-bench--rht-s-storage-od-bits-operator-form"
kind = "gotcha"
title = "An RHT's storage is O(d) bits in operator form; the d^2 floats are a speed choice, not a requirement"
source = "2026:bekko-embedding-bench"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4239"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **An RHT's storage is O(d) bits in operator form; the d^2 floats are a speed
  choice, not a requirement.** A randomized Hadamard transform is a +/-1 diagonal
  plus an FWHT, so its entire state is `rounds * d` bits — 144 B at d=384,
  rounds=3, against 589,824 B for a dense f32 rotation. Both
  `remax.rotation.rht_rotation` and `remax_kb.projection.srht_matrix`
  *materialize* it to keep the apply path a single BLAS matmul, which is why a
  naive `nbytes`-style audit sees no saving. If storage is the constraint, use
  the operator form; if apply latency is, materialize and cache. Removing the
  d^2 term is exactly what the RHT is *for*, and it is the argument for v2's
  `srht` default over `haar`+int8-sidecar (1.2 MB of planes against a 179-chunk
  corpus = 6,590 B/vec). (`bekko-embedding-bench/RESULTS.md`)
