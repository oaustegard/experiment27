+++
id = "bts-coordinates--re-probe-inherited-infrastructure-conclusion-before-building"
kind = "method"
title = "Re-probe an inherited infrastructure conclusion before building around it"
source = "2026:bts-coordinates"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:80"
section = "Cross-cutting principles"
tags = []
supersedes = []
+++
- **Re-probe an inherited infrastructure conclusion before building around it.**
  `claude-workspace` PR #180 killed the prior-art-probe in July 2026 because
  arXiv keyword search failed all six queries attempted. It works now, and a
  blind query from that same killed run returns the target at rank 77. In the
  same session, HuggingFace weight downloads — recorded as blocked in memory
  `6b190772` — returned 206 from `us.aws.cdn.hf.co` in the CCotw container.
  Two of five inherited constraints were stale. A kill that was correct on its
  evidence does not stay correct. (`bts-coordinates/RESULTS.md`, infra table)
