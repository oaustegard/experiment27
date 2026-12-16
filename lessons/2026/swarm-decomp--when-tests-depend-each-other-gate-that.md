+++
id = "swarm-decomp--when-tests-depend-each-other-gate-that"
kind = "gotcha"
title = "When tests depend on each other, a gate that merges only flips throws away the progress"
source = "2026:swarm-decomp"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3928"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **When tests depend on each other, a gate that merges only flips throws away the progress.** In
  decompilation a caller matches only once its static callees exist, and gcc emits a static only
  once something calls it; a flip-only gate discarded 125 partial workers, 39% of spend, 103 of
  them blocked on a missing callee. Emit a continuous per-test measure (byte-match fraction) and
  merge a no-flip candidate that raises it with zero regressions (`swarming-to-green`
  `gate.partial_credit`). Expect workers to force the dependency instead: within 17 minutes 31
  files carried `__attribute__((used))`/`noinline`/`noipa`; reject compiler-steering attributes in
  the runner from the start. (`swarm-decomp/README.md` Findings 7, 8)
