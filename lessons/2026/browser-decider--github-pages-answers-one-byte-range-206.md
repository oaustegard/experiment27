+++
id = "browser-decider--github-pages-answers-one-byte-range-206"
kind = "gotcha"
title = "GitHub Pages answers one byte range with 206 and several ranges with the whole file"
source = "2026:browser-decider"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2003"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **GitHub Pages answers one byte range with 206 and several ranges with the whole file.** A
  `Range: bytes=a-b,c-d` request to austegard.com returned 200 and all 11.5 MB, silently. A loader that
  fetches scattered rows (token-table fallback, sparse weights) must send one range per request.
  (`browser-decider/run/vocab_fallback.py`)
