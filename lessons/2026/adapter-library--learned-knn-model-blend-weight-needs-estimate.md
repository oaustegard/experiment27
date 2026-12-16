+++
id = "adapter-library--learned-knn-model-blend-weight-needs-estimate"
kind = "gotcha"
title = "A learned kNN/model blend weight needs an estimate of the model's own held-out accuracy, not only the neighbors'"
source = "2026:adapter-library"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2163"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A learned kNN/model blend weight needs an estimate of the model's own held-out accuracy, not
  only the neighbors'.** A logistic gate over neighbor similarity, kNN leave-one-out accuracy,
  both models' confidence and their disagreement, fit on three workflows and applied to a fourth,
  matched the model alone in accuracy (0.555 vs 0.554 at 16 labels) and only improved calibration.
  kNN's leave-one-out accuracy tracked kNN's own test accuracy (r 0.69–0.92) but barely tracked whether
  kNN beat the model at few labels (r 0.19 at 16, 0.72 at 300), and few labels is where kNN won most
  (40% of questions at 16). The likely fix, untested, is to cross-fit the model on folds of the labelled
  set and feed the gate its held-out accuracy. A gate fit on other domains also guessed worst on the
  domain least like them. One benchmark, four domains. (`adapter-library/RESULTS.md` round 2)
  Round 3 tested the fix: λ per question chosen from 4-fold out-of-fold predictions on the new
  domain's own labels lifted 16-label accuracy from 0.554 to 0.578 and repaired the transfer
  failure. At 64 labels it cost 0.006 because fold models trained on 75% of the data understate the
  final model and tilt λ toward kNN; use more folds or stop blending once the model clearly leads.
