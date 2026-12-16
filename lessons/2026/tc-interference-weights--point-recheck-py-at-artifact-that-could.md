+++
id = "tc-interference-weights--point-recheck-py-at-artifact-that-could"
kind = "method"
title = "Point `recheck.py` at the artifact that could refute the headline, not only the ones the prose cites"
source = "2026:tc-interference-weights"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:5235"
section = "Not done"
tags = []
supersedes = []
+++
### Point `recheck.py` at the artifact that could refute the headline, not only the ones the prose cites

The existing recheck convention verifies **prose against the artifacts it
describes**. That catches sentences that misreport their own numbers. It cannot
catch a headline that is contradicted by a result sitting elsewhere in the same
repo, because nothing in the prose points at it.

`tc-interference-weights/RESULTS.md` — the effect-size analysis that undercuts
the note's central conclusion is not missing, wrong, or hidden. It was computed
correctly, rendered as a figure, and placed in an appendix that the Discussion
never cites. No prose-vs-artifact check would flag it: every sentence in the
Discussion is consistent with the artifacts it quotes.

The addition is one assertion per experiment: name the strongest piece of
evidence *against* the headline, and have the fixture recompute it and print it
next to the headline number. If they are in tension, the writeup either hedges or
explains why the counter-evidence does not bind. Relegating an analysis to an
appendix is a claim that it does not change the conclusion — make that claim
explicitly, where it can be checked.

Companion to "A check that cannot fail is not a check": a check that only reads
the evidence you already believe cannot fail either.

**Use when:** any writeup with a stated headline and an appendix.
