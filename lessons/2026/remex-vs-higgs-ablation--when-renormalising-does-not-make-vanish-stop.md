+++
id = "remex-vs-higgs-ablation--when-renormalising-does-not-make-vanish-stop"
kind = "gotcha"
title = "…and when renormalising does *not* make it vanish, stop looking for a summary statistic"
source = "2026:remex-vs-higgs-ablation"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3402"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **…and when renormalising does *not* make it vanish, stop looking for a
  summary statistic.** On `fmnist784` (ANN-benchmarks fashion-mnist-784, raw
  pixels, d=784) at 1 bit, the vector-grid arm wins reconstruction MSE on all
  four corpora in both metrics (≈0.32 vs ≈0.36 relative) **and** wins on the
  variance of the projected score error q·(x̂−x) (0.0359 vs 0.0366) — the
  quantity ranking actually sees — and still loses recall@10 by 0.021 under
  cosine and 0.047 under inner product, one-signed across 5 seeds. Three
  mechanisms were measured and refuted: non-Gaussian rotated marginals (excess
  kurtosis −0.040, KS 0.016 — the rotation Gaussianises even data that is 50%
  exact zeros), norm-noise × corpus norm spread (non-monotone: the largest
  spread of four corpora, CV 31%, gives the largest scalar win), and
  block-correlated VQ residuals (refuted by the score-error variance above).
  The regime is the likely culprit and is worth checking first next time:
  fmnist784's rank-10-to-11 similarity gap is 0.00093 at a mean similarity of
  0.923, so 1-bit score error (std ≈0.037) is **~40× the gap** and both arms
  rank almost entirely inside their own noise. Practical rule: **at rates where
  quantization noise dwarfs the neighbour gap, no distortion summary — MSE,
  cosine, or projected score variance — predicts recall.** Measure recall.
  (`remex-vs-higgs-ablation/RESULTS.md`, "The fmnist784 result")
