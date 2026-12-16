+++
id = "general--better-mse-does-not-imply-better-recall"
kind = "gotcha"
title = "Better MSE does not imply better recall, and mean reconstruction cosine does not settle it either"
source = "2026"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3396"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Better MSE does not imply better recall, and mean reconstruction cosine
  does not settle it either.** Both were *better* for the arm that lost above.
  When a distortion metric and a ranking metric disagree, look for a
  per-document quantity that shifts scores without shifting fidelity — here the
  spread of ‖x̂‖ across documents. Diagnose it by renormalising and re-scoring:
  if the disagreement vanishes, it was scale, not geometry.
