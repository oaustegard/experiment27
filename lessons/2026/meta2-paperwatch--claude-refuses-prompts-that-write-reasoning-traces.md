+++
id = "meta2-paperwatch--claude-refuses-prompts-that-write-reasoning-traces"
kind = "gotcha"
title = "Claude refuses prompts that write reasoning traces for training another model"
source = "2026:meta2-paperwatch"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1970"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Claude refuses prompts that write reasoning traces for training another model.** A `claude -p --model sonnet`
  request for SYNTH-style "question → reasoning → answer" rows returned "safeguards flagged this message"
  (`reasoning_extraction`) on every retry. Gemini through the Cloudflare gateway wrote the same data. Do not reword
  around the safeguard. (`monad-skygest-finetune/gen_data.py`)
  The same flag paused a whole interactive Opus session on 2026-11-12, on a subagent handback during an experiment
  whose subject was distilling one model's reviews into rules for another (Meta 2). The distill call itself (Haiku,
  rating rules rather than reasoning traces) ran without a flag. The classifier can fire on a conversation's subject,
  not just on its outputs, so a long distillation session may pause partway through. (`meta2-paperwatch/README.md`)
