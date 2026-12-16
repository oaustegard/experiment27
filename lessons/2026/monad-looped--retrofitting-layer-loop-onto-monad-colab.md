+++
id = "monad-looped--retrofitting-layer-loop-onto-monad-colab"
kind = "method"
title = "Retrofitting a layer loop onto Monad on Colab (monad-looped)"
source = "2026:monad-looped"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:6544"
section = "Not done"
tags = []
supersedes = []
+++
### Retrofitting a layer loop onto Monad on Colab (monad-looped)

- **`colab download` does not keep a `colab new` VM assigned; only `colab exec` does.** Two L4 VMs were reclaimed about
  24 minutes after the last `colab exec` while a watcher downloaded each log every 4 minutes (HTTP 200 until the VM went,
  then 404), and the CLI then pruned both sessions as stale; about an hour of training went with their disks. Run a trivial
  `colab exec` every few minutes and mirror checkpoints off the VM as they are written. (`monad-looped/colab/watch.sh`)
- **A `torch.compile`d submodule saves its weights under `_orig_mod.`.** Wrapping each layer with `torch.compile` before
  training made `state_dict()` keys `layers.0._orig_mod.q_proj.weight`, so every saved checkpoint failed a strict load.
  Strip `_orig_mod.` when saving, or save the uncompiled module. (`monad-looped/loopmodel.py`)
- **A loop retrofitted onto a trained model by continued training may never be used: check the gate, not the loss.**
  Monad (PleIAs, 56.7M parameters) had 8 of its layers rerun up to 3 times, each extra pass mixing in the previous pass's
  output through a per-channel gate initialised at zero. After 300M tokens the gate was still ~0.01 and 1-, 2- and 3-pass
  losses agreed to 0.0001. Adding a scheduled gain that forced the gate to 1.0 did not help: the learnable part moved to
  −0.92 by step 7,300, cancelling most of it. The training log reports loss separately per pass count, and those numbers
  differed by up to 0.03, but only because each pass count was drawn on different batches. (`monad-looped/RESULTS.md`) (`monad-looped/RESULTS.md`)

- **Take the GPU lease for any timing run on the shared Mac.** Two experiments measured on the M5 Max GPU at the same time without knowing it: a `llama-bench` from `bonsai-metal-bench` cut Inkling 2 Mini's single-stream decode from about 100 to 11-13 tok/s in `inkling-fact-forwarding`'s lane tests. `_lib/gpulease.py` gives an exclusive lease to timing runs and a shared one to serving and MCP calls, posts a drain request while an exclusive job waits, and lists GPU processes that hold no lease (`python3 -m _lib.gpulease status`). A result whose `unleased_gpu_processes` is not empty is contended. (`inkling-service/PLAN.md`, `inkling-fact-forwarding/ENGINE.md` §8)

- **Give a thinking lane a cap of at least 6,000 tokens, and read `finish: length` as a lost answer, not a short one.** On Inkling 2 Mini with `thinking=low`, reasoning took 841 to 2,867 tokens (80% of everything generated) before a 319-561 token answer; at a 2,000 cap 7 of 16 lanes had no complete code, and 3 of those returned nothing because the whole budget went to reasoning. A 4,000 cap finished all 16 with 17% headroom on the worst lane. Without thinking, answers were 242-400 tokens, so 2,048 is generous. (`inkling-lane-batching/RESULTS.md`)
- **Do not look for a lane-count knee below 64 on Inkling 2 Mini.** On an idle M5 Max, aggregate decode rose 1.7x per doubling from 4 to 16 lanes and 1.6x per doubling from 16 to 64 (38, 115, 195, 331, 525, 827 tok/s at 1, 4, 8, 16, 32, 64), while speed per lane fell from 38 to 13 tok/s. Pick by the latency you need: 64 for batch work, 16 to keep per-lane speed above half of single-lane. A prompt that makes the model stop early (count-up, "list 1 to 1000") gives a lower aggregate; use a prompt that always hits the cap. (`inkling-lane-batching/results/lane_sweep.json`)
- **A prompt that leaves a requirement unstated gets the requirement right at thinking low far more often than at thinking off, and stating it closes most of the gap.** A CSV-line splitter whose tests wanted a literal quote inside an unquoted field passed everything in 0 of 16 samples at off and 11 of 16 at low; one added sentence gave 8 of 16 and 12 of 16, but the longer prompt also produced new compile errors and core regressions. Judge such arms by compile plus a test harness, and check the harness against known-good code first (two test strings in it had the wrong quote count). (`inkling-lane-batching/RESULTS.md`)
- **Swift traps seen while generating code with a small model:** `"\r\n"` is one `Character`, so a per-character check for `"\r"` and `"\n"` misses CRLF; a model often compares a `String.Index` with an `Int` or calls `index(after:limitedBy:)`, which does not exist; and a sandboxed `swiftc` needs `-module-cache-path` in a writable folder because it cannot write its default cache under `/var/folders`. (`inkling-lane-batching/csvstat/`, `inkling-lane-batching/splitter/run_candidates.sh`)
