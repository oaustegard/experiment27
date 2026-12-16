+++
id = "gh-mcp-regex-fit--fallback-that-can-score-worth-0-14"
kind = "gotcha"
title = "A fallback that can score is worth +0.14 accuracy at zero abstention cost; a fallback that cannot is worth +0.014 at all of it"
source = "2026:gh-mcp-regex-fit"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2469"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A fallback that can score is worth +0.14 accuracy at zero abstention cost; a
  fallback that cannot is worth +0.014 at all of it.** Same catalogue, same
  precise hand-written rules in front: an unconditional catch-all took abstention
  0.867 -> 0.000 for +0.014 wild accuracy, while a *thresholded* encoder in the
  same slot gave **+0.136** wild accuracy (0.486 -> 0.622) with abstention
  unchanged at 0.867. On the hand-authored split the abstention line is flat for
  every threshold down to the selected one, because the scored arm is simply
  never confident about off-topic rows — a property no catch-all regex can have.
  It is also nearly free: 82% of requests never reach the scorer, so the cascade
  median is 0.088 ms against 0.071 ms for the rules alone, paying the 2-4 ms
  encode only on the tail. Cascade, do not fall back.
  (`gh-mcp-regex-fit/cascade_arms.py`)
