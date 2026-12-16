+++
id = "alta-superposition--continuation-s-projection-rule-decides-whether-compressed"
kind = "gotcha"
title = "The continuation's projection rule decides whether a compressed code shares directions"
source = "2026:alta-superposition"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3658"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
### The continuation's projection rule decides whether a compressed code shares directions

- **Finding.** Fitting a residual-stream code by continuation (drop one dimension
  at a time from the identity) gives different geometry depending on what the
  SVD is taken over. Projecting onto the code's own top singular subspace made
  every ALTA program cliff at exactly its live dimension count with exactly
  orthogonal survivors; projecting onto the code's image of the visited states
  let the same programs compress 20-45% below live with off-diagonals 0.4-0.5.
  Same objective, same widths, same machine. LAC's learned-code result
  (`llm-as-computer/experiments/superposition/RESULTS-A.md`, "refuses to
  superpose") used the first rule and has not been rerun with the second.
- **Rule.** Any claim of the form "this system compresses only by deletion" from
  a continuation needs both projection rules run before it is cited; report which
  parts of the answer depend on the rule. (`alta-superposition/RESULTS.md`)
