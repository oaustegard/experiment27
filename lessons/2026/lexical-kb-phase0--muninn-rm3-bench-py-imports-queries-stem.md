+++
id = "lexical-kb-phase0--muninn-rm3-bench-py-imports-queries-stem"
kind = "method"
title = "- `muninn-rm3/bench.py` imports `QUERIES`/`stem` from `lexical-kb-phase0/sweep.py` — good instinct (reuse by import rather than copy), and the path now resolves"
source = "2026:lexical-kb-phase0"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:5074"
section = "Duplication map"
tags = []
supersedes = []
+++
- `muninn-rm3/bench.py` imports `QUERIES`/`stem` from `lexical-kb-phase0/sweep.py`
  — good instinct (reuse by import rather than copy), and the path now resolves
  via `experiment("lexical-kb-phase0")`. The query/gold set would be better as
  its own module than as an import from a sibling's `sweep.py`.
