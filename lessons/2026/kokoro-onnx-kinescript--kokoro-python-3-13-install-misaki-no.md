+++
id = "kokoro-onnx-kinescript--kokoro-python-3-13-install-misaki-no"
kind = "gotcha"
title = "Kokoro on Python 3.13: install misaki with `--no-deps --ignore-requires-python`, never `misaki[en]`"
source = "2026:kokoro-onnx-kinescript"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:805"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Kokoro on Python 3.13: install misaki with `--no-deps --ignore-requires-python`, never `misaki[en]`.**
  misaki 0.9.4's `<3.13` pin is stale (it runs on 3.13). But `misaki[en]` pulls `spacy-curated-transformers`,
  whose 2.x needs thinc 9 while spaCy 3.8 uses 8.3. With the pin bypassed, pip then falls back to an old spaCy
  source build that fails on blis. Install spacy, num2words, phonemizer-fork, espeakng-loader, addict and regex
  normally. Only `G2P(trf=True)` needs curated-transformers. (`kokoro-onnx-kinescript` Finding 2)
