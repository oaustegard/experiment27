+++
id = "trm-doom-rollouts--forking-gpu-resident-game-buffer-copy"
kind = "gotcha"
title = "Forking a GPU-resident game is a buffer copy (trm-doom-rollouts)"
source = "2026:trm-doom-rollouts"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3825"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
### Forking a GPU-resident game is a buffer copy (trm-doom-rollouts)

- **When a game's whole state lives in GPU storage buffers, `copyBufferToBuffer` aside and back is a fork.**
  gPu(doom) keeps it in four (sectors, things, line state, World). A restored game replayed 175 tics matched
  the original word for word, except a bit only drawing sets (the automap's "seen" flag). Tics run without
  drawing by recording `encodeFrame` into an encoder that is never submitted, since the engine submits the
  tic kernels itself: 6.8 ms a tic against 38 ms drawn on SwiftShader. Check a fork the same way: replay with
  the same inputs and hash every buffer.
- **A rollout's horizon has to reach the first consequence.** At 1 s nearly every combat rollout scored 0 for
  every move (no shot lands within a second), so the choice fell to tie-breaks; at 2 s, 35 of 37 decisions
  told the moves apart.
- **Rollouts in fights only, on top of a scripted bot, are cheap and decisive.** Over 18 same-seed pairs on
  E1M4 to E1M6 the scripted bot died 16 times and the same bot with rollout fights once. On an Apple GPU a
  decision of 840 rollout tics took 434 ms. (`trm-doom-rollouts/RESULTS.md`)
- **Sustained WebGPU load on a laptop needs breaks.** Three 7 to 9 minute rollout jobs back to back on the GPU
  bridge drove a Mac to a forced shutdown, and an iPhone tab lost its WebGPU device on both jobs it took.
  Queue one long job at a time and leave cooling time, or duty-cycle the work inside the job.
- **A learned planner that is fast on a GPU can be unusable on SwiftShader.** The trm-doom TRM planner did
  not finish 77 s of game in 50 minutes on SwiftShader. Test the control flow with the exact planner it
  imitates (BFS), and keep TRM runs for a real GPU.
- **Packing a small conv OCR model: 8-bit per-channel weights cost nothing measurable, 7-bit costs at tiny size, and a CTC head wants more than 4 bits.** PP-OCRv6 tiny and small (detector and recognizer), BatchNorm folded, int8 codes with one fp16 scale per output channel: codes within ±127 left the recognizer's character error unchanged within a 95% paired bootstrap interval (tiny recognizer on 400 real form lines +0.08%, interval -0.25 to +0.42); ±63 added +2.13% on tiny (+1.38 to +2.92) and ±31 more; the tiny detector's box F1 fell from 0.993 to 0.981 going from ±127 to ±63, while the small detector held 0.999 at ±63. The CTC output layer is about half of each recognizer's weights and is also the table from features to characters, so, like a token table, 4-bit there cost +0.09% on Latin lines (tiny). Do not carry a 6-bit result from a larger model down to a tiny one, and test the output layer's bits separately from the body's. Sample size matters: "not measurable" here means intervals of about ±0.4% on 400 lines. (`ppocr-pack/RESULTS.md`)
