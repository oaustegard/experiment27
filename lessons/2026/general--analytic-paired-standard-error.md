+++
id = "general--analytic-paired-standard-error"
kind = "anchor"
title = "Analytic paired standard error"
source = "2026"
origin = "oaustegard/experiments@4625759a147e:ANCHORS.md:74"
section = "Manufactured anchors"
tags = []
supersedes = []
value = "two codebooks scored on one shared sample; the per-sample difference carries its own se"
citation = "2026 ANCHORS.md, Manufactured anchors"
covered_range = "not recorded (2026 ANCHORS.md had no column for it)"
gap = "not recorded (2026 ANCHORS.md had no column for it)"
+++
- **anchor**: Analytic paired standard error
- **how it is made**: two codebooks scored on one shared sample; the per-sample difference carries its own se
- **why it does not share code with the subject**: The common sampling fluctuation cancels. Validated against the observed spread over independent streams — a tolerance is only as good as the noise model it came from. **See the caveat below.**
- **used in**: `gate.py::paired_gain`
