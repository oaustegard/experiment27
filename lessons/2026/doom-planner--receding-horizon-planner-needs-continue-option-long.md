+++
id = "doom-planner--receding-horizon-planner-needs-continue-option-long"
kind = "gotcha"
title = "A receding-horizon planner needs a \"continue\" option and a long-range potential (doom-planner)"
source = "2026:doom-planner"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3807"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
### A receding-horizon planner needs a "continue" option and a long-range potential (doom-planner)

- **Re-planning every few steps restarts multi-phase plans.** A plan "turn 90 degrees, then run" chosen
  again after 8 of its 52 tics starts its turn over; two such plans alternated 122 times each and the player
  stood still. Score "the current plan, resumed from where it is" as one more option (with a small bonus),
  and when the chosen plan reaches the goal in every scenario, play it to the end. Without the second rule
  the player stood at Doom's exit switch for 6 s with every rollout predicting the exit.
- **Short rollouts need a potential that sees past the horizon.** With 1.5 s rollouts the score surface was
  flat (every option 0) once the nearby area was seen, and the planner backed into a wall. Walking distance
  to the nearest unseen wall, as a shortest path through the map's sector graph, gave it a gradient;
  straight-line distance pointed through walls and pinned the player beside the nearest one.
- **"Seen" needs a definition the target cannot dodge.** Doom never draws a portal line between two
  sectors of equal height, so it is never marked seen and stays the nearest target forever. Exclude what
  the renderer cannot draw, count lines near where the player has been as seen, and drop a target (and its
  neighbours) that has stayed nearest for 25 decisions with no progress.
- **Rule.** Before blaming the scoring, check that a planner of this kind can finish a plan, and that
  every target it is pulled toward can actually be reached. (`doom-planner/RESULTS.md`)
