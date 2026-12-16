+++
id = "bts-coordinates--long-query-text-worse-dense-probe-against"
kind = "method"
title = "A long query text is a worse dense probe against short documents than averaging random short documents is"
source = "2026:bts-coordinates"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:62"
section = "Cross-cutting principles"
tags = []
supersedes = []
+++
- **A long query text is a worse dense probe against short documents than
  averaging random short documents is.** In `bts-coordinates`, a 1300-character
  problem statement embedded against 1101 paper titles ranked its target 496th;
  the mean of 12 *random* titles used as probes ranked it 303rd. Any claim of
  the form "dense retrieval fails on this task" needs a length-matched probe
  before it means anything about semantics rather than about the asymmetry
  between a paragraph and an eight-word string. This blocked a cleaner reading
  of our own published claim that bridges are not near their endpoints in
  embedding space: the experiment could not separate the two. (`bts-coordinates`)
