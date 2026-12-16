+++
id = "sky-labeler-nested-rank--frozen-decision-head-shared-across-spikes-costs"
kind = "negative"
title = "A frozen decision head shared across spikes costs nothing if it has seen the label's shape (sky-labeler-nested-rank)"
source = "2026:sky-labeler-nested-rank"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4926"
section = "Negative results — do not re-derive"
tags = []
supersedes = []
+++
### A frozen decision head shared across spikes costs nothing if it has seen the label's shape (sky-labeler-nested-rank)

A Linear-GELU-LN-Linear head trained on the frozen base's [MASK] features for four labels, then frozen, with an r2
LoRA per label trained against it, tied each label's own-head spike (paired gaps -0.012 to +0.019). Trained only on
the other three labels it still tied on yes/no labels and a 3-way sentiment label but lost 0.118 on a 10-option
topic label, and an untrained frozen head lost on sentiment too. Bake a head trained on a broad label pool into the
base and ship new labels as LoRA only (89,600 B at r2), except labels whose options the head has never seen.
(`sky-labeler-nested-rank/results/shared/summary.json`)
