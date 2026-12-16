+++
id = "needle-bsky--loss-0-0000-at-step-5-fine"
kind = "gotcha"
title = "`loss 0.0000` at step 5 of a fine-tune is truncation, not an easy task"
source = "2026:needle-bsky"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2775"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **`loss 0.0000` at step 5 of a fine-tune is truncation, not an easy task.**
  Training rows that declared all 18 tool schemas tokenized to 1,642 tokens
  against `--max-len 1024`; the target follows the tool block, so every label
  position was cut and masked. Before believing any fine-tune loss, tokenize the
  longest row with the trainer's own tokenizer and compare against `max_len` —
  it is one command and it distinguishes "converged" from "learned nothing".
  (`needle-bsky/ERRORS.md` #1)
