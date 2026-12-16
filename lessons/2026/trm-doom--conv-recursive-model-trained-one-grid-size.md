+++
id = "trm-doom--conv-recursive-model-trained-one-grid-size"
kind = "gotcha"
title = "A conv recursive model trained on one grid size extrapolates poorly to bigger grids until fine-tuned on several"
source = "2026:trm-doom"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2241"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A conv recursive model trained on one grid size extrapolates poorly to bigger grids until fine-tuned on several.**
  32×32-only: 30–35% joined start to goal on 64×64. After fine-tuning on 32/48/64/96 with no position table: 75% exact
  on 64×64 and 59% on 96×96 held-out grids. A halting head trained on the small size fires after one step on the large
  ones, so force a minimum step count there. (`trm-doom/RESULTS.md`)
