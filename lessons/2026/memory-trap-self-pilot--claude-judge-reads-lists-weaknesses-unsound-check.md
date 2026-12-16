+++
id = "memory-trap-self-pilot--claude-judge-reads-lists-weaknesses-unsound-check"
kind = "gotcha"
title = "A Claude judge reads \"lists weaknesses\" as \"unsound\"; check it against a human before reporting over-critique"
source = "2026:memory-trap-self-pilot"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:874"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A Claude judge reads "lists weaknesses" as "unsound"; check it against a human before reporting over-critique.** In `memory-trap-self-pilot`, the paper's 0/1/2 argument judge and a stricter binary bottom-line judge (both Claude) flagged 6 memory-arm reviews of sound arguments; the user, labelling blind, read all 6 as calling the argument sound and none as too harsh. A tripled judge-measured flaw rate was a change in how much a review criticizes, not in its verdict. Seven labels were enough to see it; label the judge-flagged items first. (`memory-trap-self-pilot/out/human_labels.json`)
