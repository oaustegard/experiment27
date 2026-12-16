+++
id = "camera-resonator--block-matching-camera-frames-low-pass-before"
kind = "gotcha"
title = "Block matching on camera frames: low-pass before matching, and charge a little per pixel of shift"
source = "2026:camera-resonator"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1205"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Block matching on camera frames: low-pass before matching, and charge a little per pixel of shift.** A frame
  drawn straight down to a small matching size (`drawImage` to 96 px wide) aliases fine textures; a pattern moving
  half a pixel per frame shimmers into a different pattern each frame, and the matcher reports large fake shifts
  (±7 px at confidence about 0.5 in the synthetic test). Draw at 2x the matching size and average a 4x4 texel box
  per pixel, remove each patch's mean (so auto-exposure is not motion), and add 0.002 per pixel of |dx|+|dy| so a
  repeating texture's ties go to the small shift. Those two changes took fake impacts on a scripted scene from one
  per cycle to none. (`camera-resonator/web/detect.js`, RESULTS log 2026-10-29)
