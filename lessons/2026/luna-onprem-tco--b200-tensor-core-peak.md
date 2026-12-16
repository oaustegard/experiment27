+++
id = "luna-onprem-tco--b200-tensor-core-peak"
kind = "anchor"
title = "B200 tensor-core peak"
source = "2026:luna-onprem-tco"
origin = "oaustegard/experiments@4625759a147e:ANCHORS.md:53"
section = "Published constants"
tags = []
supersedes = []
value = "9 PFLOPS dense FP4 (18 sparse); 4.5 PFLOPS dense FP8; 2.25 dense BF16"
citation = "NVIDIA Blackwell datasheet, via secondary summary"
covered_range = "peak, per GPU, marketing conditions"
gap = "**Peak, not achievable.** Everything downstream rides on an *authored* 30% MFU multiplier; the anchor pins the numerator and leaves the only contested factor unanchored. Swept 20–35% in `model.py --sweep-mfu`; the experiment's headline finding holds across the whole band, which is the only reason the gap is tolerable."
+++
- **anchor**: B200 tensor-core peak
- **value**: 9 PFLOPS dense FP4 (18 sparse); 4.5 PFLOPS dense FP8; 2.25 dense BF16
- **source**: NVIDIA Blackwell datasheet, via secondary summary
- **covered range**: peak, per GPU, marketing conditions
- **gap**: **Peak, not achievable.** Everything downstream rides on an *authored* 30% MFU multiplier; the anchor pins the numerator and leaves the only contested factor unanchored. Swept 20–35% in `model.py --sweep-mfu`; the experiment's headline finding holds across the whole band, which is the only reason the gap is tolerable.
- **used in**: `luna-onprem-tco/params.json:hardware`, `prefill`
