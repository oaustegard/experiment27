+++
id = "needle-tool-naming--read-fine-tuner-s-target-list-before"
kind = "gotcha"
title = "Read the fine-tuner's target list before reasoning from an architecture paper to why a fine-tune failed"
source = "2026:needle-tool-naming"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2706"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Read the fine-tuner's target list before reasoning from an architecture
  paper to why a fine-tune failed.** Cactus's attention-only paper
  (arXiv:2607.18363) localizes a SAN's content storage to the attention output
  projection, which invites the conclusion that a LoRA leaving two categories
  unmoved must have missed that write path. It does not:
  `needle/model/finetune.py` sets `LORA_TARGETS = ("q_proj", "k_proj", "v_proj",
  "gate_proj", "out_proj")` and, resolved against the shipped checkpoint, reaches
  **28.31M of 45.21M** parameters. What it cannot reach is the two Engram
  n-gram tables (8.39M, **18.6%** of the model), their key/value projections, the
  token embedding, the contrastive head and the confidence head. Ten minutes with
  the checkpoint replaced a plausible story that would have cost a two-hour
  rerun. (`needle-tool-naming/ERRORS.md` #1)
