+++
id = "ttt-embed-quantized--sorting-texts-token-length-before-batching-transformer"
kind = "gotcha"
title = "Sorting texts by token length before batching a transformer encode is bit-identical, not merely close — and worth ~1.37x, not the 2x the intuition promises"
source = "2026:ttt-embed-quantized"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2804"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Sorting texts by token length before batching a transformer encode is
  bit-identical, not merely close — and worth ~1.37x, not the 2x the intuition
  promises.** Padding is masked out of attention, and last-token pooling indexes
  `mask.sum(-1) - 1`, so batch composition cannot reach the output: measured
  **max absolute difference 0.0** across 48 docs between length-sorted and
  source-order batching, and again across batch size 8 vs 16
  (`ttt-embed-quantized/encode.py --parity-check`). Because it is exact rather
  than approximate, it needs no accuracy budget and can be applied to artifact
  encodes that must stay comparable to earlier runs. But **measure the speedup
  rather than reasoning it out**: "halve the padding, halve the time" predicts
  ~2x; a 240-doc A/B gave **1.37x** (4.3 → 5.8 docs/s), because attention is not
  the whole cost and the sort only helps within a batch. Corollary for progress
  logs: with length-sorted batches the early throughput reading is a large
  overestimate (14.7 docs/s falling to a 5.9 docs/s final average here), so an
  ETA computed in the first minute of a sorted run is systematically optimistic.
  Independently, **plain mini-batching is bit-exact too** — batch 32 vs batch 4
  on this encoder gave `max|Δ| = 0.000e+00` across all 256 dims, upgrading
  `q4-official-vs-ours`' first-principles argument (it mini-batched to dodge a
  ~26 GB attention-mask `Expand` OOM) to a measurement. **Batch size is a pure
  throughput knob on a masked, last-token-pooled encoder**, so an artifact never
  depends on it. Cheapest possible guard: encode one batch two ways and diff.
  (`ttt-embed-quantized/RESULTS.md`)
