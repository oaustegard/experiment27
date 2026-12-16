+++
id = "nemotron-parse-pack--smaller-vit-encoder-can-take-4-bit"
kind = "gotcha"
title = "A smaller ViT encoder can take 4-bit weights far worse than a bigger one from the same family"
source = "2026:nemotron-parse-pack"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2053"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A smaller ViT encoder can take 4-bit weights far worse than a bigger one from the same family.** With the same
  scheme (encoder linears int4 in groups of 32, everything else int8), Nemotron Parse 2.0 (C-RADIOv2-H, width 1280)
  lost 2.88 Omni Parse Bench points (interval includes zero) and Nemotron 3.5 Parse (C-RADIOv4-SO400M, width 1152)
  lost 7.86 (interval −11.86 to −4.02), mostly on tables; all-int8 cost 3.5 only 0.72. An 8-page greedy-text
  similarity pilot did not separate them (0.961 and 0.964): grade the packing arm on the benchmark before shipping.
  (`nemotron-parse-pack/results/summary.json`)
