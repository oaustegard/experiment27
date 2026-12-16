+++
id = "commit0-swarm--haiku-5-5-s-long-prompt-rate"
kind = "gotcha"
title = "Haiku 5.5's long-prompt rate card is 5x, not 2x"
source = "2026:commit0-swarm"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1443"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Haiku 5.5's long-prompt rate card is 5x, not 2x.** A prompt over 100K
  tokens pays $0.50/$2.50 per MTok input/output against $0.10/$0.50, and cache
  writes and reads scale with it (claude-api skill `models.md`,
  `model-migration.md`). down-skilling 1.7 said "doubles", and
  `commit0-swarm/harness/cost.py` copied it: every figure it produced on
  2026-10-10 before the fix was 2.4x too low, because agent loops on whole
  libraries spend most turns past 100K. At that length Haiku is 4x cheaper than
  Sonnet 5.5, not 20x. (`commit0-swarm/harness/cost.py` `LONG_MULT`)
