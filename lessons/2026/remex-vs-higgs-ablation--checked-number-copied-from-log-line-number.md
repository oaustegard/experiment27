+++
id = "remex-vs-higgs-ablation--checked-number-copied-from-log-line-number"
kind = "gotcha"
title = "A checked-in number copied from a log line is a number you will get wrong"
source = "2026:remex-vs-higgs-ablation"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4303"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **A checked-in number copied from a log line is a number you will get
  wrong.** A migration guard was seeded with an intermediate `lloyd it=…`
  training MSE (0.0796) where the run's *held-out* figure was 0.0887, and
  correctly refused a perfectly good artifact. Training and held-out MSE differ
  by ~11% at 61 samples/codepoint — always take the final reported line, and
  say in the comment which one it is.
  (`remex-vs-higgs-ablation/migrate_grid.py`)
