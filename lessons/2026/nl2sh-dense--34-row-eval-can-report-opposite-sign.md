+++
id = "nl2sh-dense--34-row-eval-can-report-opposite-sign"
kind = "method"
title = "A 34-row eval can report the opposite sign of a real effect — grow the eval before you believe the direction, not after"
source = "2026:nl2sh-dense"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:96"
section = "Cross-cutting principles"
tags = []
supersedes = []
+++
- **A 34-row eval can report the opposite sign of a real effect — grow the eval
  before you believe the direction, not after.** The retriever `nl2sh-dense`
  recommends raises gold-in-sources on both halves of its eval (0.235 -> 0.382
  on the original 34 rows, 0.269 -> 0.400 on 130 new ones) and moves end-to-end
  routing in opposite directions on the two: **0.206 -> 0.147** on the old rows,
  **0.108 -> 0.169** on the new. Two queries flipping is 0.059 at n=34. Had the
  session kept the inherited eval, its headline would have been that better
  retrieval makes the system worse, with a plausible mechanism available to
  explain it. Extending it cost about 25 minutes: 149 more rows sampled from the
  corpus that eval already used, natural language written by the same model
  through the same prompt. When an eval is small enough that one query is worth
  0.03, treat "extend the eval" as the first experiment, not as diligence after
  the result. (`nl2sh-dense/sample_cyber.py`, `RESULTS.md`)
