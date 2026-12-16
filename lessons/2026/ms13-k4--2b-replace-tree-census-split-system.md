+++
id = "ms13-k4--2b-replace-tree-census-split-system"
kind = "method"
title = "2b. Replace a tree census with its split system (Buneman)"
source = "2026:ms13-k4"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:318"
section = "Cross-cutting principles"
tags = []
supersedes = []
+++
### 2b. Replace a tree census with its split system (Buneman)

`ms13-k4`: the campaign enumerated trees on up to 14 nodes with marked
endpoints (NG-14: ~2,070 h at `k = 4`). Every row is a split of the `2k`
endpoints; compatible split systems are exactly trees; refining a tree by
moving labels to pendant leaves keeps every split and adds trivial ones. If
the objective is monotone in the row-set, only binary trees with labels at
leaves matter: unrooted shapes × perfect pairings of the leaves (4 × 105 at
`k = 4`, 11 × 945 at `k = 5`). Validate by reproducing a smaller case the
old census closed (here `k = 3`: two maximal 6-row types, identical).
