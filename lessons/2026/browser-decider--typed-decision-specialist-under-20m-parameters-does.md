+++
id = "browser-decider--typed-decision-specialist-under-20m-parameters-does"
kind = "method"
title = "A typed-decision specialist under 20M parameters does not transfer to an unseen workflow (browser-decider)"
source = "2026:browser-decider"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:6141"
section = "Not done"
tags = []
supersedes = []
+++
### A typed-decision specialist under 20M parameters does not transfer to an unseen workflow (browser-decider)

- **Finding.** Trained on three Typed Decisions workflows and tested on the fourth, Ettin-17m scored 0.353 (stock) and
  0.378 (retrieval-tuned) averaged over four held-out workflows and three seeds, below the 0.470 label prior; on the
  same workflows after training on them it scored 0.70 to 0.77. Longer training raised in-domain accuracy by 0.026 and
  lowered accuracy on unrelated schemas from 0.394 to 0.279.
- **Rule.** At this size, budget for labelled cases per workflow and do not claim schema generality; measure
  leave-one-workflow-out before calling any small decider "general". (`browser-decider/RESULTS.md`)
