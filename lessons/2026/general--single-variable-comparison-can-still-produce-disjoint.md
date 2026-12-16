+++
id = "general--single-variable-comparison-can-still-produce-disjoint"
kind = "gotcha"
title = "A single-variable comparison can still produce disjoint failure sets"
source = "2026"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4009"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **A single-variable comparison can still produce disjoint failure sets.** The two rung-1
  runs above differ only in that one instruction. Both scored 9/14, and their failure sets
  differ by one task in each direction while four tasks failed in both. Any read of "this
  change fixed X" from a single pair of runs at this scale is unsupported; the stable
  intersection is the signal, the symmetric difference is noise.
