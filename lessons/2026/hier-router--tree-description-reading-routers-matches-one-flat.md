+++
id = "hier-router--tree-description-reading-routers-matches-one-flat"
kind = "gotcha"
title = "A tree of description-reading routers matches one flat router at half the tokens, but check every node for convergence: one shared router adapter can leave a hard node at chance while overall accuracy looks fine"
source = "2026:hier-router"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2206"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A tree of description-reading routers matches one flat router at half the tokens, but check every
  node for convergence: one shared router adapter can leave a hard node at chance while overall accuracy
  looks fine.** 69 leaves (MASSIVE intents, Typed Decisions families, everyday sets), one LoRA answering at
  every router node of a variable-depth tree: 0.839 at 62 leaves with beam 2 and 0.830 greedy at 610 tokens,
  vs 0.843 flat at 1,198 tokens. The shared router sent 55 of 60 invoice pricing/process cases to one family
  for three training rounds; a separate LoRA for that node sat at validation KL = ln 3 for 19 epochs, then
  dropped to 0.03. With 9 epochs it never left the plateau, so a short run looks like "this node can't be
  learned". The tree also adds a leaf by description better (0.617 vs 0.511 of its cases) because a new
  description competes only with its siblings. Training schedule moved accuracy more than flat vs tree did
  (tree 0.785 → 0.818 from a 3- to a 9-epoch schedule). (`hier-router/RESULTS.md`)
