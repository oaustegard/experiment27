+++
id = "gliner-browser--gliner-library-tokenizes-each-word-without-leading"
kind = "gotcha"
title = "The `gliner` library tokenizes each word without its leading space, which costs a BPE backbone about 7 points"
source = "2026:gliner-browser"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2071"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **The `gliner` library tokenizes each word without its leading space, which costs a BPE backbone about 7 points.**
  It passes words to the tokenizer one at a time, so on a GPT-2-style BPE (Ettin, ModernBERT) every word gets the
  form the model saw only at the start of a text: `Mountain` became `M` + `ountain`. Training Ettin-17m with every
  word tokenized as `ĠMountain` raised the 7-set zero-shot F1 from 29.8 to 36.7 at threshold 0.5, all else equal.
  Check the token ids of one sentence against the tokenizer run on the whole sentence before training any GLiNER on a
  BPE encoder. (`gliner-browser/results/A4.json`
  and `A6.json`, `tokenization_check`)
