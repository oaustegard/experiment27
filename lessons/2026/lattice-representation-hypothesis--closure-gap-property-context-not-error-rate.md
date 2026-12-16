+++
id = "lattice-representation-hypothesis--closure-gap-property-context-not-error-rate"
kind = "method"
title = "A closure gap is a property of the context, not an error rate"
source = "2026:lattice-representation-hypothesis"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:5089"
section = "Not done"
tags = []
supersedes = []
+++
### A closure gap is a property of the context, not an error rate

Before reporting `|S'' \\ S|` as a defect, check whether the closure *is* the
intended answer. `lattice-representation-hypothesis/RESULTS.md` §4.2 — an entire
thesis was built on treating FCA join overshoot as error; the overshot members
are the least upper bound, and in the target task they were the gold label. A
textbook-correct implementation scores 0.60 on that metric.

**Use when:** any metric of the form "operator X admits members that Y does not".
