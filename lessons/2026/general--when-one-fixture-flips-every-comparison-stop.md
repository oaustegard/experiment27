+++
id = "general--when-one-fixture-flips-every-comparison-stop"
kind = "gotcha"
title = "When one fixture flips in every comparison, stop reading it as a result"
source = "2026"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3981"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **When one fixture flips in every comparison, stop reading it as a result.** Across this
  experiment `interval_merge` was attempted 8 times spanning two models, three effort
  levels, a concision variant and two context variants, and passed twice with no relation
  to the arm. Its reference implementation carries a baroque touching-and-containment
  condition that every run rewrites and most get wrong. A fixture whose outcome is
  uncorrelated with the manipulation is measuring itself; quarantine it and report the rest
  rather than letting it dominate a 5-task denominator.
