+++
id = "tc-interference-weights--read-small-multiple-grids-code-not-your"
kind = "method"
title = "Read small-multiple grids with code, not with your eyes"
source = "2026:tc-interference-weights"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:5260"
section = "Not done"
tags = []
supersedes = []
+++
### Read small-multiple grids with code, not with your eyes

`tc-interference-weights/RESULTS.md` — the note claims Fisher pruning beats raw
weight magnitude "for every density and individual weight family (except for
negative Features->Logits weights)". Its own `threshold_data.js` says Fisher wins
that family at all 19 sampled densities by 3-10x, and loses on a different one —
Tokens->OV->Logits negative-only, worse at 8/19 densities and up to 2.22x. Six
families times three sign conditions is eighteen small panels of two crossing
curves; the misattribution is what reading that grid by eye produces. Fifteen
lines of interpolation over the stored series settles it exactly.

Generalizes to any faceted comparison we publish: the per-cell claim comes out of
the array, and belongs in `recheck.py`.

**Use when:** a sentence names which facet of a multi-panel figure is the
exception.
