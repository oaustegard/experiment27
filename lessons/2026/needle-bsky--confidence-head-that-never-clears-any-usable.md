+++
id = "needle-bsky--confidence-head-that-never-clears-any-usable"
kind = "gotcha"
title = "A confidence head that never clears any usable threshold is the answer, not a missing result"
source = "2026:needle-bsky"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2739"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A confidence head that never clears any usable threshold is the answer, not
  a missing result.** Needle 2's extraction over free-form social text scored
  below 0.05 on all 22 attempts across three schema shapes (max 0.0434), while
  the same model's routing on the same corpus reaches 1.000 precision at 0.9. Two
  capabilities of one model can have completely different operating points; test
  for the operating point rather than eyeballing outputs. Related: fields that
  ask for a summary (`subject`: "the main thing the post is about") fall outside
  a span-copying extraction contract by construction, and get filled with
  arbitrary nearby spans rather than refused. (`needle-bsky/extract_demo.py`)
