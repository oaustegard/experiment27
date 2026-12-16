+++
id = "olmicro-wgsl--serving-hybrid-deltanet-model-from-wgsl"
kind = "method"
title = "Serving a hybrid DeltaNet model from WGSL (olmicro-wgsl)"
source = "2026:olmicro-wgsl"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:6626"
section = "Not done"
tags = []
supersedes = []
+++
### Serving a hybrid DeltaNet model from WGSL (olmicro-wgsl)

- **Gate the sampling defaults on a counted loop rate at the length users will generate.** Olmicro 275M looped
  on 14% of 384-token continuations and 36% of 1,000-token ones at temperature 0.7, top-k 40, repetition
  penalty 1.1; penalty 1.2 cut both to 2% and 4% (McNemar p 4e-5) for a small fluency cost. Frequency and
  presence penalties and top-p at 0.8 did nothing. (`olmicro-wgsl/results/loops.json`)
- **4-bit does not always raise loops.** Rotated GPTQ 4-bit left Olmicro's loop rate where bf16 had it (21 vs
  18 of 150), unlike Monad, where 4-bit RTN tripled it. Count loops per model rather than carrying the Monad
  result over. (`olmicro-wgsl` Finding 5)
- **On a peri-norm model, a direction removed from o_proj/down_proj outputs comes back after the post-norm.**
  The per-channel RMSNorm weight after each sub-block rescales the direction, so the projection has to be
  applied after the post-norm. Even then no loop-direction edit beat repetition penalty 1.2 on Olmicro.
  (`olmicro-wgsl/results/loops_selected.json`)
- **A 128-wide Hadamard block quantizes as well as 256** for rotated GPTQ (KL 0.0171 vs 0.0168 on Olmicro), so
  a hidden size that is not a multiple of 256 (640) needs no padding. (`olmicro-wgsl/results/quant.json`)
- **For few-shot Q&A on a small base model, the worked examples carry the effect, not the header.** Five Q/A
  pairs under "pub quiz", "textbook" or no header all scored 48/53; the same pairs as bare `Q:`/`A:` 41/53;
  zero-shot never stopped. Variants that differ only in their header will tie, so offer different answer
  styles instead. (`olmicro-wgsl/results/qa_prompts_eval.json`)
- **A 275M general LM is not a zero-shot decision model.** Option log-prob scoring of Olmicro on Typed
  Decisions gave 0.31-0.33 (label prior 0.47) and 0.24-0.30 on decider_eval, with ECE 0.22-0.32; the chat
  fine-tune did not help. (`olmicro-decider/results/summary.json`)
