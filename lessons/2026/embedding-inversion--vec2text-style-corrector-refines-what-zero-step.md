+++
id = "embedding-inversion--vec2text-style-corrector-refines-what-zero-step"
kind = "gotcha"
title = "A vec2text-style corrector refines what the zero-step base nearly has; it does not rescue a base that is underfit"
source = "2026:embedding-inversion"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2382"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A vec2text-style corrector refines what the zero-step base nearly has; it
  does not rescue a base that is underfit.** Check the base's greedy cosine on
  its own *training* set against dev before training a corrector: the same
  number means underfitting, and no amount of correction rounds will close a
  0.55 → 0.9 gap (the loop added 0.09 cosine and 1.6 points of exact match,
  then converged by round 3). vec2text's base starts near 0.9 after 5M pairs;
  40k pairs on t5-small starts at 0.55. Scale the base first.
  (`embedding-inversion/RESULTS.md`)
