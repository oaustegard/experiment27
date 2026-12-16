+++
id = "remex-vs-higgs-ablation--optimal-fixed-rate-scalar-quantizer-mse-n"
kind = "anchor"
title = "Optimal fixed-rate scalar quantizer MSE, N(0,1)"
source = "2026:remex-vs-higgs-ablation"
origin = "oaustegard/experiments@4625759a147e:ANCHORS.md:44"
section = "Published constants"
tags = []
supersedes = []
value = "b=1 0.3634, b=2 0.1175, b=3 0.03454, b=4 0.009497, b=5 0.002499"
citation = "Max, *Quantizing for minimum distortion*, IRE Trans. IT-6 (1960), table 1"
covered_range = "**b = 1…5 only**"
gap = "**b = 6, 8 are unanchored by this table.** The sweep uses both. A defect above b=5 is structurally unreachable here and reports the same green as everywhere else. Covered from below by Panter–Dite."
+++
- **anchor**: Optimal fixed-rate scalar quantizer MSE, N(0,1)
- **value**: b=1 0.3634, b=2 0.1175, b=3 0.03454, b=4 0.009497, b=5 0.002499
- **source**: Max, *Quantizing for minimum distortion*, IRE Trans. IT-6 (1960), table 1
- **covered range**: **b = 1…5 only**
- **gap**: **b = 6, 8 are unanchored by this table.** The sweep uses both. A defect above b=5 is structurally unreachable here and reports the same green as everywhere else. Covered from below by Panter–Dite.
- **used in**: `remex-vs-higgs-ablation/grids.py::MAX_1960_MSE`, gated in `gate.py`
