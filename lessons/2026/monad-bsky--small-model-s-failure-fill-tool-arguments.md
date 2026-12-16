+++
id = "monad-bsky--small-model-s-failure-fill-tool-arguments"
kind = "gotcha"
title = "A small model's failure to fill tool arguments is usually transcription, not routing — measure the two separately before blaming the model's reasoning"
source = "2026:monad-bsky"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2600"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A small model's failure to fill tool arguments is usually transcription, not
  routing — measure the two separately before blaming the model's reasoning.**
  Fine-tuned Monad (56M) picked a defensible tool far more often than it
  reproduced the identifier the request contained: over 41 eval arguments that
  appear verbatim in the query it emitted the right string **51%** of the time,
  against **78%** for Cactus Needle's untuned base and **90%** for its LoRA.
  `austegard.com` came back as `afethew.com`, `jetstream` as `jetforek`. Score
  "did it copy the span" as its own metric; a combined arguments-correct number
  hides which half is broken. (`monad-bsky/copy_probe.py`)
