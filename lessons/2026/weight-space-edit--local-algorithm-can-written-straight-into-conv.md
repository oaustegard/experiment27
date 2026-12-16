+++
id = "weight-space-edit--local-algorithm-can-written-straight-into-conv"
kind = "gotcha"
title = "A local algorithm can be written straight into a conv TRM's weights (weight-space-edit)"
source = "2026:weight-space-edit"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3742"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
### A local algorithm can be written straight into a conv TRM's weights (weight-space-edit)

When the target of a small recurrent conv net is a known local rule (BFS wavefronts, cellular automata), writing the
weights by hand beat training outright: exact at every grid size where trained run7 plateaued at 63–89%. The tricks that
make post-norm SwiGLU blocks compute exact boolean logic, all in `weight-space-edit/trm/handtrm.py`:
- Put a large constant (1000×) in channel 0 of every vector: RMSNorm then only rescales, and ratios to channel 0 carry values.
- `silu(G)·u` with a large constant gate G is a linear pass-through (cancel or copy channels exactly).
- Two units `silu(β(k(s−θ)+½)) − silu(β(k(s−θ)−½))` divided by β make a clamped step; pick k so every legal input lands at
  |k(s−θ)| ≥ 1 (the summed x+y+z inputs arrive at ⅓–1 unit, which needed k=12, not 2).
- TRM feeds sums of its states; if the automaton is monotone (bits only turn on), re-quantising the sum gives the newest state.
- A halting head over the cell-mean can test global facts if you keep per-cell bits for them (frontier, start-labelled).
- Halting only on success makes unreachable cases run to the step cap; in a game loop that was the whole slowdown.
