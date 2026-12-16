+++
id = "kokoro-onnx-kinescript--model-random-noise-inside-kokoro-s-vocoder"
kind = "gotcha"
title = "A model with random noise inside (Kokoro's vocoder, any NSF source) needs a second run of the reference arm as the floor"
source = "2026:kokoro-onnx-kinescript"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:823"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A model with random noise inside (Kokoro's vocoder, any NSF source) needs a second run of the reference arm as
  the floor.** Two PyTorch Kokoro runs correlate at 0.985, not 1.0. Seed with `torch.manual_seed` for exact A/B
  tests of a component swap. (`kokoro-onnx-kinescript` round 3)
