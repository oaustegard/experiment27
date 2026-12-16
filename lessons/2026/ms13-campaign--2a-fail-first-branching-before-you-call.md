+++
id = "ms13-campaign--2a-fail-first-branching-before-you-call"
kind = "method"
title = "2a. Fail-first branching before you call an exact B&B compute-bound"
source = "2026:ms13-campaign"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:306"
section = "Cross-cutting principles"
tags = []
supersedes = []
+++
### 2a. Fail-first branching before you call an exact B&B compute-bound

`ms13-k4`: the `ms13-campaign` exact rational branch-and-bound (a
disjunction of `(row, side)` options per rounding, one exact LP per node)
had not finished the first `k = 4` type after 50,000 nodes and 900,000 LPs
in lexicographic rounding order. Choosing the next rounding as the one with
the fewest options still satisfied at the parent LP's optimum point proved
the same type in 909 nodes and 5 s, all 14 types in ~400 s, and re-proved
the campaign's `k = 3` theorem in 82 and 122 nodes against 15,975 and 14,440.
Ordering cannot change the answer of an exhaustive search, so this is free
soundness-wise. Try it before sizing a run as a no-go.
