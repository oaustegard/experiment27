+++
id = "general--32-py-files-across-13-experiments-hardcoded"
kind = "method"
title = "32 `.py` files across 13 experiments hardcoded `/home/user/claude-workspace`, which stopped existing when this repo split out of the workspace hub."
source = "2026"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:5034"
section = "Migration breakage — fixed"
tags = []
supersedes = []
+++
32 `.py` files across 13 experiments hardcoded `/home/user/claude-workspace`,
which stopped existing when this repo split out of the workspace hub. They
were non-runnable as checked in. All now resolve through `_lib/paths.py`.

If you see that prefix again, it came from a script written before the split.
