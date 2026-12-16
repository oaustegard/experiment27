+++
id = "eg2-layer-student--query-student-distilled-one-text-domain-does"
kind = "gotcha"
title = "A query student distilled on one text domain does not carry to another use of the same space; distil on that domain's text, which can be noisy"
source = "2026:eg2-layer-student"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2342"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A query student distilled on one text domain does not carry to another use of the same
  space; distil on that domain's text, which can be noisy.** EG2's 4-layer cut, at hit@10
  within 0.012 of EG2 on Bluesky post search, fell 0.248 behind on text-to-image search over EG2
  image vectors (alt-text queries). Fine-tuning on EG2 text vectors of caption-style strings,
  with the original targets mixed in, cut the gap to 0.098 at 215K alt texts (0.150 at 4.7K,
  0.100 at 65K) with the original benchmark unchanged. The target is the teacher's vector for
  the same string, so commentary written as alt text is still a correct training pair; noise
  only matters for the eval, which should therefore lead with top-k overlap against the
  teacher. Split by image (and exclude the test images' authors from any harvest).
  (`eg2-layer-student/RESULTS.md` Round 9)
