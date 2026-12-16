+++
id = "history-tombstone-index--writing-your-rejections-down-preserves-verdict-not"
kind = "gotcha"
title = "Writing your rejections down preserves the verdict, not the mechanism"
source = "2026:history-tombstone-index"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2997"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Writing your rejections down preserves the verdict, not the mechanism.** A
  repo with an explicit "delete the driver, never the record" convention
  (`remax`) answered 5/6 "was X ever tried?" questions from its surviving prose
  alone — and **0/6** "how was X implemented?". A writeup saying "the encoder,
  its CSR-builder and a BEIR benchmark were all built" tells you the thing
  existed and lost; it does not carry the signature, the batching, or what the
  tests asserted. Indexing deleted files alongside the working tree scored 12/12
  where the tree alone scored 5/12, for +19% corpus. So the discipline is worth
  keeping *and* is not a substitute — and if you want the mechanism to survive a
  deletion, the writeup has to contain the code, not describe it.
  (`history-tombstone-index/RESULTS.md`)
