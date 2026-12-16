+++
id = "lensvlm-select-expand--run-closed-book-arm-before-scoring-document"
kind = "gotcha"
title = "Run a closed-book arm before scoring document QA on a Wikipedia-derived set"
source = "2026:lensvlm-select-expand"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3960"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **Run a closed-book arm before scoring document QA on a Wikipedia-derived
  set.** On 20 hard HotpotQA questions with no document, Opus 5.5 answered 17
  and Sonnet 5 answered 15, so only 3 to 5 questions tested reading at all, and
  a "reads compressed images" result would have been mostly memory. The same
  arm exposed the reverse effect: shown a sheet it could not read, Sonnet got 4
  questions wrong that it answers right closed-book.
  (`lensvlm-select-expand/RESULTS.md` Findings 2, 5)
