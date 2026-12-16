+++
id = "swarm-decomp--tell-memory-from-decompilation-compare-only-what"
kind = "gotcha"
title = "To tell memory from decompilation, compare only what the binary does not fix"
source = "2026:swarm-decomp"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3937"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **To tell memory from decompilation, compare only what the binary does not fix.** Code bytes fix
  control flow, operations and symbol names; they do not fix local names, struct and field names,
  comments or formatting, and string contents come from `.rodata`. Collapse literals to `""`,
  drop symbol names, then measure verbatim lines, free-identifier recall and copied comments, with
  an obscure target as the control. Lua 5.4.7 against neat*: 249/673 vs 5/796 matched functions
  flagged, 44 vs 0 with upstream comments, free-identifier recall 0.689 vs 0.303; the 5 neat*
  flags were all dictated by the binary. (`swarm-decomp/pipeline/contamination.py`)
