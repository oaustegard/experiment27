+++
id = "gh-mcp-regex-fit--agreement-gate-pays-proportion-how-independent-second"
kind = "gotcha"
title = "An agreement gate pays in proportion to how independent the second voter is"
source = "2026:gh-mcp-regex-fit"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2512"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **An agreement gate pays in proportion to how independent the second voter is.**
  Hand-written rules agreeing with a fitted decision list — which shares their cue
  layer and catalogue — gated at 0.192/0.775 (held-out) and 0.203/0.867 (wild);
  the same rules agreeing with a sentence encoder, which shares neither, gated at
  **0.355/0.864** and **0.351/0.923**, roughly 1.8x the coverage at higher
  precision. `monad-bsky` established that agreement beats a calibrated
  confidence head; the gradient is the new part, and it says to pick a second
  voter that fails differently rather than one that is merely separate.
  (`gh-mcp-regex-fit/cascade_arms.py`)
