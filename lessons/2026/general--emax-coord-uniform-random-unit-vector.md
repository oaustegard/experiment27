+++
id = "general--emax-coord-uniform-random-unit-vector"
kind = "anchor"
title = "E[max\\|coord\\|] of a uniform random unit vector"
source = "2026"
origin = "oaustegard/experiments@4625759a147e:ANCHORS.md:73"
section = "Manufactured anchors"
tags = []
supersedes = []
value = "draw Gaussians, normalise, take the max"
citation = "2026 ANCHORS.md, Manufactured anchors"
covered_range = "not recorded (2026 ANCHORS.md had no column for it)"
gap = "not recorded (2026 ANCHORS.md had no column for it)"
+++
- **anchor**: E[max\|coord\|] of a uniform random unit vector
- **how it is made**: draw Gaussians, normalise, take the max
- **why it does not share code with the subject**: Touches neither rotation implementation. A Haar rotation maps any fixed unit vector to exactly this distribution, so it is the ideal both arms are measured against — rather than measuring them against each other, which is what let two identity rotations pass.
- **used in**: `gate.py` incoherence brackets
