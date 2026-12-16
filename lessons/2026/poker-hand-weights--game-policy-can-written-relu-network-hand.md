+++
id = "poker-hand-weights--game-policy-can-written-relu-network-hand"
kind = "gotcha"
title = "A game policy can be written as a ReLU network by hand; calibrate the per-opponent share against one opponent (poker-hand-weights)"
source = "2026:poker-hand-weights"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3755"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
### A game policy can be written as a ReLU network by hand; calibrate the per-opponent share against one opponent (poker-hand-weights)

`poker-hand-weights/` (the site's `games/poker/net.js`) wrote a poker policy for eight variants as a 1,677-unit ReLU
network with every weight set by a line of code. The kit:
- An integer threshold is two ReLUs read as their difference, `relu(x − k + 1) − relu(x − k)`. AND of binary signals is
  `relu(Σ − (n − 1))`; OR of non-negative integers is `Σ − relu(Σ − 1)`; a value v in [0, B] gated by a binary flag g is
  `relu(v + B·g − B)`; a curve is a sum of ReLU ramps at fixed knots, with slopes interpolated from a formula.
- A builder that names every unit, lets later units refer to named linear combinations, and refuses a unit that reads its
  own layer made the 1,677 units writable. An exact check against the game's own evaluator (20,000 of 20,000 random
  hands) found both wiring bugs before any match was played.

The traps, each of which cost a revision:
- An AND fed a count is not an AND: `relu(trips + two-pairs + Σ pairs − 2)` fired on plain two pair because Σ pairs was 2.
  Weight the binary inputs so the sum clears only when all hold: `relu(10a + 10b + c − 20)`.
- If the share against n opponents is E^n, E has to be the share against one opponent. Values written against "the field"
  are discounted twice: a top set read as 9% of a four-way Omaha pot.
- Evidence about one opponent enters once. A bet strengthens the bettor's range, so it adds to the exponent (k = n + 0.6a);
  multiplying every opponent's exponent (n(1 + 0.6a)) made the network fold small pairs heads-up at a fifth of the pot.
- In a split pot, each half needs its own curve: raising a blended high-low share to the power n folded nut lows multiway.
- A tie-break bias is a threshold shift of bias/slope: −0.25 at slope 6 moved every value-bet threshold by 0.04.
- A policy with no opponent model, which reads every bet as strength, can lose to a uniformly random bettor (Stud Hi-Lo,
  −9.1 ± 3.8 bb/100) while the Monte Carlo bot with a per-seat table model beats the same player.

- **Fine-tuning a small model on new facts in one phrasing each stores the question strings, not the facts.**
  Monad (56M) trained on 10 Q/A rows per paper answered all 45 training questions verbatim and 8% of reworded
  held-out questions. Adding 40 paraphrases per paper (each fact asked several ways, the paper named differently each
  time) raised held-out to 29% at the same number of rows seen per paper. This is Allen-Zhu & Li's knowledge
  augmentation result ("Physics of Language Models 3.1", arXiv 2309.14316). Spend the budget on phrasings, not
  epochs, and test with a verbatim-recall probe next to the held-out one: it tells "not stored" from "stored but not
  extractable". (`monad-skygest-finetune/RESULTS.md`, findings 1-2)
- **A full fine-tune undoes a training-free weight edit, and re-applying the edit does not restore it.** A8p
  (Monad with a loop direction projected out of 8 attention output matrices) went from 6% to 23% dev loops after 8
  epochs of fine-tuning, though only a tenth of the direction came back in those matrices; projecting it out again
  gave 19% loops and lower MMLU. Measure the edit's target behaviour after any fine-tune. (`monad-skygest-finetune`, finding 4)
- **The Monad chat page's 8-bit graph is reproducible.** onnxruntime-genai 0.18.0 builder in fp32 (`-e webgpu`),
  the logits-index surgery, then onnxruntime `MatMulNBitsQuantizer(bits=8, block_size=32, is_symmetric=True,
  accuracy_level=4)` gives byte-identical tensors to the published `base_q8`; node names differ, so write new tensors
  into the published graph's data layout (`monad-skygest-finetune/assemble.py`) to keep `graph_sha256`. The builder's
  own `-p int8` gives a different graph (fp16 I/O, quantized embeddings).
