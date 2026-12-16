+++
id = "room-drum--check-staircased-boundary-mode-ratios-not-absolute"
kind = "gotcha"
title = "Check a staircased boundary by mode ratios, not absolute pitch"
source = "2026:room-drum"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1228"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Check a staircased boundary by mode ratios, not absolute pitch.** A disc of radius 15.5 cells on a
  square finite-difference grid rang 26 to 30 cents flat of the Bessel prediction, an effective radius
  about a quarter cell larger, while its first six partial ratios matched the Bessel-zero ratios
  within 0.26%. A rectangle aligned with the grid matched the scheme's discrete dispersion relation to
  0.09 cents, which is the stronger check of the code. (`room-drum/test/verify.mjs modes`)
