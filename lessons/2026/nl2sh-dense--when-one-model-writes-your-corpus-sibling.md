+++
id = "nl2sh-dense--when-one-model-writes-your-corpus-sibling"
kind = "gotcha"
title = "When one model writes your corpus and a sibling wrote your eval, the lift is unreadable without a human-authored control — and the control needs building before the number arrives, not after"
source = "2026:nl2sh-dense"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3457"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **When one model writes your corpus and a sibling wrote your eval, the lift is
  unreadable without a human-authored control — and the control needs building
  before the number arrives, not after.** `gemini-3.7-flash` authored the eval's
  natural language and `gemini-3.5-flash-lite` the corpus's query vocabulary, so
  a recall gain could be a better corpus or one model family agreeing with
  itself. A 300-row control whose English came from human annotators settled it:
  the fused gain there (+0.098, 42 wins / 13, p = 0.0001) matched the Gemini
  eval's (+0.116). Two traps in building it, both hit: NL2Bash uncapped is 50%
  `find`, so cap per utility or the control measures the prior; and excluding the
  rows a query adapter trained on leaves **97.7%** `find`, so a control cannot
  serve both an adapter arm and a corpus arm — the adapter arms keep their own
  coverage caveat instead. (`nl2sh-dense/make_control_eval.py`)
