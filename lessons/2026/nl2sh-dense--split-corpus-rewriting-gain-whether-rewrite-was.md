+++
id = "nl2sh-dense--split-corpus-rewriting-gain-whether-rewrite-was"
kind = "gotcha"
title = "Split a corpus-rewriting gain by whether the rewrite was reachable from the original text; a uniform lift is the signature of an artefact"
source = "2026:nl2sh-dense"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3470"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Split a corpus-rewriting gain by whether the rewrite was reachable from the
  original text; a uniform lift is the signature of an artefact.** Query the
  *plain* corpus with each generated intent line and record whether its own page
  comes back — circular against the enriched corpus, clean against the plain one.
  Utilities whose intents merely echoed their page gained **+0.086**; those whose
  intents added vocabulary the page did not contain gained **+0.224**, starting
  0.126 behind and finishing level. The gain landing exactly on the pages that
  were unreachable is the mechanism showing itself; a phrasing-alignment artefact
  would have lifted both groups by a constant.
  (`nl2sh-dense/check_cards.py`)
