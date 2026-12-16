+++
id = "ettin-span256-remex--fixed-byte-budget-compare-widths-page-s"
kind = "gotcha"
title = "On a fixed byte budget, compare widths on the page's own metric before shipping one"
source = "2026:ettin-span256-remex"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1353"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **On a fixed byte budget, compare widths on the page's own metric before shipping one.** Answer Search's
  1 bit × 768 (104 B) and 3 bits × 256 folded (104 B) cost the same; the second quotes 9.70 of exact search's 10
  sentences against 9.28, and 4 bits × 256 adds only 0.12 more for 31% more bytes. (`ettin-span256-remex` round 3)
