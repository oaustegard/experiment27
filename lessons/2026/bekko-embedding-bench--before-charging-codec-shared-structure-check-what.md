+++
id = "bekko-embedding-bench--before-charging-codec-shared-structure-check-what"
kind = "gotcha"
title = "Before charging a codec for \"shared structure\", check what the structure actually is — and whether anything ships it"
source = "2026:bekko-embedding-bench"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4222"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **Before charging a codec for "shared structure", check what the structure
  actually is — and whether anything ships it.** I priced remex's side data as a
  materialized dense d x d rotation (590 KB at d=384) plus "the codebook",
  concluded its byte advantage inverted below n~411, and was **wrong on both
  counts**. remex's Lloyd-Max codebook is *scalar*: 2^bits-1 boundaries +
  2^bits centroids for a 1-D N(0,1/d) coordinate, i.e. **28 B at 2 bits**,
  21,065x smaller than the rotation, and *analytic* from (d, bits) so a reader
  recomputes rather than receives it. (The "large shared codebook" intuition came
  from `remex-vs-higgs-ablation`, where it meant a **vector**-quantization grid
  with 2^(m*bits) codepoints — a different object; do not transfer it to a scalar
  quantizer.) And the rotation is seed-derived in every remax_kb configuration
  except v2-`haar`-with-int8-sidecar, so it ships as 4 bytes of seed. Real
  per-vector side cost at n=179: **0.0 B**, not the 3,295 B I charged. Two rules:
  take payload from the codec's own `nbytes` (it includes the separately-stored
  f32 norms — +4 B/vec, i.e. +50% at d=64 @ 1-bit, and that part *was* a real
  bug), and price side data by **what a reader receives**, not by what happens to
  sit in RAM. (`bekko-embedding-bench/RESULTS.md`)
