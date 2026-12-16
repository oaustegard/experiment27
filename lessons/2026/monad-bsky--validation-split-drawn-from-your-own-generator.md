+++
id = "monad-bsky--validation-split-drawn-from-your-own-generator"
kind = "gotcha"
title = "A validation split drawn from your own generator measures template fit, not generalisation"
source = "2026:monad-bsky"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2622"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A validation split drawn from your own generator measures template fit, not
  generalisation.** Monad's val loss improved 7.5x across three epochs (0.0128 →
  0.0040 → 0.0017) while eval accuracy went 0.389 → 0.481 → 0.444. If the
  held-out rows come from the same templates as the training rows, the curve
  will look excellent regardless. Judge checkpoints on the task eval.
  (`monad-bsky/ERRORS.md` #5)
