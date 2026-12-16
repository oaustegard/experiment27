+++
id = "embedding-inversion--verifier-cosine-under-different-quantization-conditions-diff"
kind = "gotcha"
title = "Verifier cosine under different quantization conditions is on different rulers; re-embed both arms' outputs in one space before calling anything a gap"
source = "2026:embedding-inversion"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2373"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Verifier cosine under different quantization conditions is on different
  rulers; re-embed both arms' outputs in one space before calling anything a
  gap.** Cosine between two ±1 sign vectors is 1 − 2·(disagreeing-bit fraction),
  so 0.385 in the 1-bit arm and 0.635 in the float arm of
  `embedding-inversion` are not comparable numbers. Scoring both arms' final
  strings with the float encoder gave 0.529 vs 0.635, and scoring both with
  the sign code gave 69.2% vs 71.8% bit agreement, so the arm trained on the
  code lost on the code's own metric. Pre-register the common ruler.
  (`embedding-inversion/ERRORS.md` #8)
