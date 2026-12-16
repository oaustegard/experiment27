+++
id = "luna-onprem-tco--rtx-5090-memory-bandwidth"
kind = "anchor"
title = "RTX 5090 memory bandwidth"
source = "2026:luna-onprem-tco"
origin = "oaustegard/experiments@4625759a147e:ANCHORS.md:54"
section = "Published constants"
tags = []
supersedes = []
value = "1,792 GB/s (32 GB GDDR7)"
citation = "NVIDIA spec, via secondary summary"
covered_range = "the card, exactly"
gap = "**The one genuinely hard anchor in this experiment.** Bandwidth ÷ weight bytes is a *ceiling* on single-stream decode that no tuning beats — which is what makes it useful: it does not tell you what a deployment achieves, it tells you when a quoted figure must be using a different mechanism (batching, speculation, multi-token prediction). It cannot see *which* of those, and it says nothing about prefill."
+++
- **anchor**: RTX 5090 memory bandwidth
- **value**: 1,792 GB/s (32 GB GDDR7)
- **source**: NVIDIA spec, via secondary summary
- **covered range**: the card, exactly
- **gap**: **The one genuinely hard anchor in this experiment.** Bandwidth ÷ weight bytes is a *ceiling* on single-stream decode that no tuning beats — which is what makes it useful: it does not tell you what a deployment achieves, it tells you when a quoted figure must be using a different mechanism (batching, speculation, multi-token prediction). It cannot see *which* of those, and it says nothing about prefill.
- **used in**: `luna-onprem-tco/hourly.py::roofline`, `recheck.py` phase 2b
