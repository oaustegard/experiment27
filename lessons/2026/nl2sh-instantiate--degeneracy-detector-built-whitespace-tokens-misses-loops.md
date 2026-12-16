+++
id = "nl2sh-instantiate--degeneracy-detector-built-whitespace-tokens-misses-loops"
kind = "gotcha"
title = "A degeneracy detector built on whitespace tokens misses loops inside a single token, and the naive fix fires on IP addresses"
source = "2026:nl2sh-instantiate"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3593"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A degeneracy detector built on whitespace tokens misses loops inside a
  single token, and the naive fix fires on IP addresses.** `apt -f -o
  my_my_my_my…` and `user.html.html.html…` are one whitespace-delimited word,
  so a repeated-adjacent-token rule and a bigram-frequency rule both score them
  clean. The intra-token rule that catches them is
  `([A-Za-z][\w.\-]{1,9}?)\1{2,}` — **anchored on a letter**, because
  `(.{2,10}?)\1{2,}` fires on `100.100.100.4` and `8.8.8.8`, where the
  repetition is an address. Adding it moved the arm it was discovered on from
  0.024 to 0.049 and narrowed the gap being claimed from 7.6x to 3.7x, which is
  the direction an honest metric revision usually runs.
  (`nl2sh-instantiate/score.py`)
