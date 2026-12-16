+++
id = "haiku-assessment--3-fit-evaluate-same-corpus-learned-methods"
kind = "method"
title = "3. Fit and evaluate on the same corpus and learned methods look better than they are"
source = "2026:haiku-assessment"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:329"
section = "Cross-cutting principles"
tags = []
supersedes = []
+++
### 3. Fit and evaluate on the same corpus and learned methods look better than they are

- `recall-per-byte/RESULTS.md` — ITQ's apparent win over parameter-free random
  rotation reversed under a transfer split. **This experiment re-derived a
  mistake `remax#46` had already found and documented.**
- `rotation-decorrelation/RESULTS.md` — in-corpus vs transfer protocol split as
  a direct overfit measurement; parameter-free methods show zero gap by
  construction.
- `haiku-assessment/RESULTS.md` — held-out probes for prompt edits.

**Use when:** evaluating any learned transform — PCA, whitening, learned
hashing, PQ codebooks, pruning masks, or a prompt.
