+++
id = "temporal-routing-headroom--two-site-bug-only-coupled-if-you"
kind = "gotcha"
title = "A two-site bug is only coupled if you check that repairing each site alone still fails — three of six authored pairs did not"
source = "2026:temporal-routing-headroom"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4064"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **A two-site bug is only coupled if you check that repairing each site alone still
  fails — three of six authored pairs did not.** `temporal-routing-headroom` needed bugs
  where one wrong assumption appears in two call sites, so a run that fixes the first and
  sees its tests go green ships a wrong patch. Authoring them by inspection produced three
  failures the build caught: a second site the test suite never exercises (a cron `*`
  field at its maximum value), a pair that interlocked so completely that repairing either
  half changed nothing observable, and a pair whose seeded off-by-one made a loop stop
  advancing, so pytest hung rather than failed. The invariants that separate a real pair
  from a plausible one: fixing site A alone leaves the hidden suite red, fixing site B
  alone leaves it red, and fixing site A turns the *visible* suite green with residue
  outside it. Also cap the suite runner's timeout and report it as a build error naming
  the fixture — a seeded bug that removes forward progress hangs instead of failing, and
  a raw `subprocess.TimeoutExpired` traceback does not say which fixture did it.
  (`temporal-routing-headroom/harness/build_tasks.py:build`, `RESULTS.md`)
