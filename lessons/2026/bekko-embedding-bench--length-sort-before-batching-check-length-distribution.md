+++
id = "bekko-embedding-bench--length-sort-before-batching-check-length-distribution"
kind = "gotcha"
title = "Length-sort before batching, and check the length distribution before believing your throughput is compute-bound"
source = "2026:bekko-embedding-bench"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4186"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **Length-sort before batching, and check the length distribution before
  believing your throughput is compute-bound.** Tokenizer padding is to the
  *batch's longest* sequence, so corpus-order batches of heterogeneous text pay
  for the longest member every time. On an AST-chunked scikit-learn corpus
  (median 322, p90 927 tokens) that is **1.47x** wasted padded tokens; sorting by
  length before batching and restoring the order after measured **1.25-1.38x**
  end-to-end with **bit-identical** output. Two traps around it: (a)
  `encode_batch` over a whole corpus pads *everything* to the global longest, so
  a naive length histogram taken that way reports 100% at the truncation cap and
  hides the distribution entirely — call `no_padding()` first; (b) before
  optimizing, price the work: 3.73M tokens x ~17.4 MFLOP/token = 64.9 TFLOP, and
  a 4-vCPU AVX-512 box sustaining 424 GFLOP/s on 2048^2 sgemm has a 2.6-minute
  floor, so "this should take seconds" was never on the table. Achieved was
  106 GFLOP/s = 25% of peak, which for 384x1152 GEMMs is low but not pathological.
  (`bekko-embedding-bench/RESULTS.md`)
