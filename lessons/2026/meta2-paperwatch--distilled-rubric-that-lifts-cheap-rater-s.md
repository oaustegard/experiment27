+++
id = "meta2-paperwatch--distilled-rubric-that-lifts-cheap-rater-s"
kind = "negative"
title = "A distilled rubric that lifts a cheap rater's exact agreement can just be collapsing to the majority class (meta2-paperwatch)"
source = "2026:meta2-paperwatch"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4993"
section = "Negative results — do not re-derive"
tags = []
supersedes = []
+++
### A distilled rubric that lifts a cheap rater's exact agreement can just be collapsing to the majority class (meta2-paperwatch)

A Meta-Skill distilled from Haiku's rating errors raised exact agreement with gold from 0.44 to 0.69 on 33 papers,
and answering the majority class (LOW) for every paper scores 0.67. Weighted kappa moved 0.23 to 0.26, and MEDIUM+
recall fell 1.00 to 0.33. Report an always-majority row and kappa next to any agreement gain on a skewed label set.
Ask which errors a downstream check already catches: paper-watch's Opus step re-checks only MEDIUM+ ratings, so the
rubric traded corrected false positives for misses nobody sees. Meta 2's evolver (KEEP/EVOLVE with a send-back) on
the same drafts changed the rating on about 1 paper in 33 at 2.8x the tokens. Its edits policed how numbers were
quoted, not the rating. (`meta2-paperwatch/README.md`)
