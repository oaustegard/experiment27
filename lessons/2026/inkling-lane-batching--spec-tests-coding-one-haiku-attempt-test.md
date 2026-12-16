+++
id = "inkling-lane-batching--spec-tests-coding-one-haiku-attempt-test"
kind = "gotcha"
title = "For spec-and-tests coding, one Haiku attempt with test-driven retry matches best-of-16; spend effort on the spec, not on samples"
source = "2026:inkling-lane-batching"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1427"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **For spec-and-tests coding, one Haiku attempt with test-driven retry matches best-of-16; spend effort on the
  spec, not on samples.** On 60 tasks (Python and Swift, hidden tests), Haiku 5.5 at `--effort low` solved 53 as
  haiku-solo (up to 3 rounds, each shown the first visible failure) for $0.043 in total, and 53 as first visible
  passer of 4 or 16 samples ($0.18, $0.64); Sonnet alone solved 55, local Inkling lanes 53. More samples fix
  neither remaining failure: unstated conventions the visible tests never exercise (every model missed the same 5;
  Haiku alone also ignored an alphabetical tie order) and first-passer selection (on s29, 10 of 15 visible passers
  were right and the first was wrong). Stating the convention moved Inkling from 0/16 to 8/16 on another task.
  Delegate coding to Haiku with the conventions written into the brief or the tests; fan out only with a selection
  rule better than first passer. (`code-lanes/RESULTS.md` Haiku round, `inkling-lane-batching`)
