+++
id = "hier-router--full-fine-tune-ettin-17m-token-table"
kind = "gotcha"
title = "A full fine-tune of Ettin-17m with the token table frozen is a ~4 MB adapter, and as a router it bought nothing over LoRA"
source = "2026:hier-router"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2216"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A full fine-tune of Ettin-17m with the token table frozen is a ~4 MB adapter, and as a router it bought
  nothing over LoRA.** The shipped base is 11.2 MB: 7.25 MB 4-bit token table, 3.97 MB for the 7 layers at
  int8 (about 2 MB at 4 bits), against 0.49 MB for a rank-8 LoRA spike. As a tree router it scored 0.779 vs
  0.785 for LoRA at 62 leaves. (`hier-router/RESULTS.md` round 1)
