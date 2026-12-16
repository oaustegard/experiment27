+++
id = "inkling-fact-forwarding--benchmark-from-another-session-can-cut-gpu"
kind = "method"
title = "A benchmark from another session can cut GPU decode tenfold while using almost no CPU, so a CPU threshold misses it"
source = "2026:inkling-fact-forwarding"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:47"
section = "Cross-cutting principles"
tags = []
supersedes = []
+++
- **A benchmark from another session can cut GPU decode tenfold while using almost no CPU, so a CPU threshold misses it.** Decode fell from 105 to 10-13 tok/s
  while a `llama-bench` from a neighbouring project ran. Detect by process name (benchmarks flagged always, servers only when busy), check before every
  timed call, and skip shell wrappers whose command line merely mentions the name. (`inkling-fact-forwarding/tooling/inkling_batch_mcp.py`)
