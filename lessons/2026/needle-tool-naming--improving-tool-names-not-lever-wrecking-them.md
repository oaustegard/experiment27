+++
id = "needle-tool-naming--improving-tool-names-not-lever-wrecking-them"
kind = "gotcha"
title = "Improving tool names is not a lever; wrecking them is"
source = "2026:needle-tool-naming"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2675"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Improving tool names is not a lever; wrecking them is.** A systematic
  rewrite of all 18 names to `<verb>_<distinguishing object>`, descriptions
  unchanged, reproduced the original to three decimals at both catalogue sizes
  (0.611 flat, 0.778 oracle-5, paired **p=1.00** both). Mechanically rotating the
  same names onto confusable neighbours cost 18.5 points. So a name that is
  merely *adequate* is already spending its full value, while a misleading one is
  expensive — spend review effort on catching collisions, not on polish.
  (`needle-tool-naming/RESULTS.md`)
