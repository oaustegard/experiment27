+++
id = "general--quantizer-idempotence"
kind = "anchor"
title = "Quantizer idempotence"
source = "2026"
origin = "oaustegard/experiments@4625759a147e:ANCHORS.md:65"
section = "Closed forms and conservation laws"
tags = []
supersedes = []
value = "Q(Q(x)) = Q(x)"
citation = "2026 ANCHORS.md, Closed forms and conservation laws"
covered_range = "not recorded (2026 ANCHORS.md had no column for it)"
gap = "not recorded (2026 ANCHORS.md had no column for it)"
+++
- **anchor**: Quantizer idempotence
- **statement**: Q(Q(x)) = Q(x)
- **why it is strong**: The reconstruction is already a codepoint, so re-encoding cannot move it. Fails the instant decision boundaries disagree with the levels they came from — which mutation testing showed nothing else was checking.
- **used in**: `gate.py` codec checks
