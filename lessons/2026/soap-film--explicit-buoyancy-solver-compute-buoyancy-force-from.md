+++
id = "soap-film--explicit-buoyancy-solver-compute-buoyancy-force-from"
kind = "gotcha"
title = "In an explicit buoyancy solver, compute the buoyancy force from the scalar after advecting it"
source = "2026:soap-film"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2083"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **In an explicit buoyancy solver, compute the buoyancy force from the scalar after advecting it.** The soap-film
  solver carries vorticity and a thickness field that acts as density. Updating vorticity from the old
  thickness and thickness from the old flow is forward Euler on an oscillator: a stably
  layered fluid gains energy at about N²·dt/2 per second (N the buoyancy frequency) and rings once that exceeds
  the drag. There, one fast pointer drag sharpened the layers of thickness, and 70 steps later thickness ran from 6
  to 3,180 nm (it had been 59 to 939). Advect in one pass and apply the force from the moved field in a second;
  that is stable for N·dt < 2. (oaustegard.github.io `fun-and-games/soap-film.html`, `ADVECT` and `FORCE`)
