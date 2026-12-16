+++
id = "soap-film--stratified-scalar-diffusion-no-flux-walls-not"
kind = "gotcha"
title = "A stratified scalar with diffusion and no-flux walls is not at rest where a wall is neither horizontal nor vertical"
source = "2026:soap-film"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2094"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A stratified scalar with diffusion and no-flux walls is not at rest where a wall is neither horizontal
  nor vertical.** Layers must meet the wall at right angles, so they bend there and drive a slow flow (0.21 cells/s
  at the rounded corners of the soap film's frame). Turn diffusion off to test hydrostatic balance, which was
  then exact: peak speed 0. (`soap-film/README.md`, Checks)
