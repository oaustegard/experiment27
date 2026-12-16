+++
id = "nl2sh-dense--rrf-cannot-feed-abstention-gate-throws-away"
kind = "gotcha"
title = "RRF cannot feed an abstention gate — it throws away the magnitudes a confidence signal is made of"
source = "2026:nl2sh-dense"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3569"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **RRF cannot feed an abstention gate — it throws away the magnitudes a
  confidence signal is made of.** Fusing BM25 and a dense arm with reciprocal-rank
  fusion ranks well (0.390 gold-in-sources, best measured) and its top1-minus-top2
  margin has an AUC of **0.47-0.53** against "is the gold answer in the sources"
  — a coin flip — because every leading item's score is a sum of `1/(60+rank)`
  and those are nearly equal by construction. The same fusion as a min-max
  weighted sum reaches AUC 0.59-0.64 on the same queries. Corollary in the other
  direction: min-max normalizing a fused score puts top1 at 1.0, so its margin,
  its `top2/top1` ratio and its relative margin become one scale-free signal for
  free. Pick the fusion by what runs on top of it, not by ranking alone.
  (`nl2sh-dense/calibrate_rel.py`)
