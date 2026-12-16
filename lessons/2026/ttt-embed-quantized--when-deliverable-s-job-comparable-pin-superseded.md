+++
id = "ttt-embed-quantized--when-deliverable-s-job-comparable-pin-superseded"
kind = "method"
title = "When the deliverable's job is to be *comparable*, pin the superseded artifact on purpose"
source = "2026:ttt-embed-quantized"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:126"
section = "Cross-cutting principles"
tags = []
supersedes = []
+++
- **When the deliverable's job is to be *comparable*, pin the superseded
  artifact on purpose.** `ttt-embed-quantized` encoded with
  jina-v5-nano-mirror's `model.q4.onnx` while both that mirror's
  `PERFORMANCE.md` and this file's own "hand-rolled q4 is dominated by the
  official one" entry say the authors' upstream q4 is smaller *and* more
  faithful. Substituting the better encoder would have silently voided the
  premise — that the 2026-07-08 codec eval's fidelity numbers carry over —
  because comparability constrains **weights**, not just hyperparameters. The
  general rule: "use the better tool" and "match the prior run" are in genuine
  tension, the prior run wins whenever the output feeds a comparison, and the
  decision gets written down rather than made implicitly by whoever reads the
  model card last. (`ttt-embed-quantized/RESULTS.md`)
