+++
id = "trm-doom--pooling-fine-occupancy-grid-open-if-any"
kind = "gotcha"
title = "Pooling a fine occupancy grid \"open if any sub-cell is open\" joins rooms across thin walls"
source = "2026:trm-doom"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2245"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Pooling a fine occupancy grid "open if any sub-cell is open" joins rooms across thin walls.** A wall straddling a
  coarse-cell boundary leaves an open fine cell on each side, and the two coarse cells touch: routes went through a locked
  door and a corridor wall. Cut two open coarse neighbours that no open fine pair crosses and no wall-free segment between
  their open fine cells joins, walling one of them only if its other neighbours stay connected in a small window; count
  only two-way blockers, or one-way drops the leak used to carry vanish too. Broken local plans fell from 63% to 33% and
  81% to 17% on two levels. Any reachability guard written against the leaky grid may be passing through the leak:
  check its points were reached in real use. (`trm-doom/web/grid.js`, `trm-doom/RESULTS.md` finding 4)
