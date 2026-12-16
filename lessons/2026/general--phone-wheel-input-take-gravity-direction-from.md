+++
id = "general--phone-wheel-input-take-gravity-direction-from"
kind = "gotcha"
title = "Phone-as-wheel input: take the gravity direction from beta/gamma, not the Euler angles themselves"
source = "2026"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:954"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Phone-as-wheel input: take the gravity direction from beta/gamma, not the Euler angles themselves.** Up in device coordinates is
  `(-cos β sin γ, sin β, cos β cos γ)`. Its angle around device z is the wheel angle, the same in both
  landscapes and needing no `screen.orientation` handling, and `asin(up.z)` is the pedal. The landscape pose sits on the γ = ±90° seam,
  where raw β jumps 180° when the phone tilts past vertical, while the vector stays continuous. (oaustegard.github.io `tests/tilt-rally-check.mjs math`)
