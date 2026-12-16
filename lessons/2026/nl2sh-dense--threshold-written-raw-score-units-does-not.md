+++
id = "nl2sh-dense--threshold-written-raw-score-units-does-not"
kind = "gotcha"
title = "A threshold written in raw score units does not survive a change of corpus; set it as a quantile or normalize the score first"
source = "2026:nl2sh-dense"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3581"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A threshold written in raw score units does not survive a change of corpus;
  set it as a quantile or normalize the score first.** An abstention gate at
  `BM25 margin >= 5`, fitted where scores ran 11-43, fires on 12% of security
  queries and **0%** of everyday ones where scores run 0.2-2.8. The obvious
  diagnosis — use a ratio, not a difference — is only half right: setting the
  *same absolute margin* by quantile instead of by constant gives 0.50 / 0.46 /
  0.47 coverage across three distributions, as even as `top2/top1` manages, and
  the two signals' AUCs match to three decimals. What the ratio actually buys is
  needing no calibration sample at deployment. Note also that `top2/top1` and
  `(top1-top2)/top1` are the same signal reparameterized, so testing both is
  testing one. (`nl2sh-dense/calibrate_rel.py`)
