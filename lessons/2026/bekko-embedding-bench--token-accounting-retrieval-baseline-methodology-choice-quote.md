+++
id = "bekko-embedding-bench--token-accounting-retrieval-baseline-methodology-choice-quote"
kind = "gotcha"
title = "Token accounting for a retrieval baseline is a methodology choice — quote both, or you are picking the flattering one"
source = "2026:bekko-embedding-bench"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4264"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **Token accounting for a retrieval baseline is a methodology choice — quote
  both, or you are picking the flattering one.** Charging `rg` its full
  matching-line output made a dense arm look **12.8x cheaper**; charging `rg -l`,
  which returns exactly the information a *file*-discovery metric scores, made
  the same dense arm **2x more expensive**. Same runs, same metric, opposite
  conclusions. State which output mode the baseline is charged for.
  (`bekko-embedding-bench/RESULTS.md`)
