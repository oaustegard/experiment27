+++
id = "general--anchors-md-conventions"
kind = "method"
title = "ANCHORS.md: Conventions"
source = "2026"
origin = "oaustegard/experiments@4625759a147e:ANCHORS.md:1"
section = "Conventions"
tags = []
supersedes = []
+++
# Anchors registry

An **anchor** is the part of a check that your implementation did not produce:
a published constant, a closed form, a conservation law, a theoretical bound.
Without one, the strongest thing a check can say is "this run agrees with the
last run," which is true of code that has been quietly wrong since the first
commit.

This file exists for one reason: **anchors have ranges, and range gaps are
invisible from inside a green run.** Max (1960)'s quantizer table stops at 5
bits. `remex-vs-higgs-ablation` swept to 8. For two runs nothing checked the
rates past the end of the table, a 16%-high value lived there, and — because
that value was the threshold a downstream check compared against — the error
made the suite *more permissive* exactly where it was weakest. The gap was
discoverable at any point by writing the covered range next to the constant.
Nobody did, because there was nowhere to write it.

Every row here therefore carries a **covered range** and a **gap** column. The
gap column is the one to read.

Conventions:

- **Write the source next to the number, always.** An unattributed constant
  becomes a golden value within one release, and then nobody can tell whether
  it is authority or history.
- **Never derive an anchor from the code under test**, including "I ran it once
  and it looked right."
- A **manufactured** anchor (synthetic data with a known answer, a degenerate
  case, an independent draw) is legitimate and is marked as such. It is weaker
  than published, stronger than nothing, and it must not share code with the
  subject.
- Prefer **brackets** to point checks: better than a baseline *and* not better
  than a bound. A one-sided check passes for a result that collapsed as readily
  as for one that is right.
