+++
id = "strudel-taste--gradient-descent-logistic-loss-over-standardised-inputs"
kind = "gotcha"
title = "Gradient descent on a logistic loss over standardised inputs needs a step that shrinks with the dimension"
source = "2026:strudel-taste"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2070"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Gradient descent on a logistic loss over standardised inputs needs a step that shrinks with the dimension.** A weighted logistic regression trained online in a page used a fixed learning rate of 0.5. On 256 standardised dimensions (Ettin vectors) max|z|² is about 256, so the curvature bound max|z|²/4 is near 64 and the weights went to NaN; on 31 standardised counted features it oscillated. Take the step as 1/L, with L = max_i |z_i|²/4 + λ/W, where z_i is a standardised input row, λ the L2 penalty and W the sum of sample weights (the loss is divided by W). It converged without tuning at both sizes tested. (`strudel-taste/web/taste.js` `Logit.fit`, `run/sim.py` `fit`)
