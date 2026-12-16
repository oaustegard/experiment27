+++
id = "eg2-layer-student--random-batches-short-texts-pad-batch-maximum"
kind = "gotcha"
title = "Random batches of short texts pad to the batch maximum"
source = "2026:eg2-layer-student"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2352"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Random batches of short texts pad to the batch maximum.** 165K queries and snippets
  averaging 26 tokens padded to 69 per row in random 64-row batches; sorting inside
  random 50-batch chunks cut a CPU training step from 5.0 to about 1.7 s.
  (`eg2-layer-student/run/l1_distill.py` `epoch_batches`)
