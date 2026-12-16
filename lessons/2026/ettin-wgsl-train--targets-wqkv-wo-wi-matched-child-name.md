+++
id = "ettin-wgsl-train--targets-wqkv-wo-wi-matched-child-name"
kind = "gotcha"
title = "`TARGETS = {\"Wqkv\", \"Wo\", \"Wi\"}` matched by child name puts a LoRA on ModernBERT's MLP output too"
source = "2026:ettin-wgsl-train"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2160"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **`TARGETS = {"Wqkv", "Wo", "Wi"}` matched by child name puts a LoRA on ModernBERT's MLP output too.** HF ModernBERT names both the attention output `attn.Wo` and the MLP output `mlp.Wo`; bsky-account-decider's `thread_lora.py` and adapter-library's `lora.py` therefore train four targets (245,761 parameters with the head, not 209,921). A port that lists targets by path misses one. (`ettin-wgsl-train/RESULTS.md` finding 4)
