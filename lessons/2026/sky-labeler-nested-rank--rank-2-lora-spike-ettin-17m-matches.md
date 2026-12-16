+++
id = "sky-labeler-nested-rank--rank-2-lora-spike-ettin-17m-matches"
kind = "negative"
title = "A rank-2 LoRA spike on Ettin-17m matches rank 8; train it at r2 rather than SVD-cutting to r2 (sky-labeler-nested-rank)"
source = "2026:sky-labeler-nested-rank"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4919"
section = "Negative results — do not re-derive"
tags = []
supersedes = []
+++
### A rank-2 LoRA spike on Ettin-17m matches rank 8; train it at r2 rather than SVD-cutting to r2 (sky-labeler-nested-rank)

On four Sky Labeler labels (1,097 posts, 3 seeds) a spike trained at rank 2 scored as well as rank 8 and 16 (Topic
0.726 vs 0.705 vs 0.699) at 222 KB instead of 491 KB. SVD-cutting a trained r16 spike to r2 lost 0.08 on Topic
(0.649), and a qdylora-style nested run's r2 prefix sat between (0.690). The cut is harmless by r8. Before spending
on rank, measure rank 2. (`sky-labeler-nested-rank/results/summary.json`)
