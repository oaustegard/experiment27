+++
id = "gliner-browser--per-word-dense-layers-belong-encoder-s"
kind = "negative"
title = "Per-word dense layers belong in the encoder's GPU submit (gliner-browser)"
source = "2026:gliner-browser"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4979"
section = "Negative results — do not re-derive"
tags = []
supersedes = []
+++
### Per-word dense layers belong in the encoder's GPU submit (gliner-browser)

GLiNER's span head runs two dense layers on every word before scoring spans against labels. On the Mac (Chrome
157, Apple GPU) a 30-token text took 139.9 ms with the head in plain JavaScript after reading back the encoder's
word rows, 126.9 ms of it in those per-word layers; with the layers and the span by label scores in the same GPU
submit as the encoder and only the scores read back, the whole text took 1.9 ms. A 100-text batch went from 8.07
to 2,445 texts a second. A CPU stage is cheap only when its work per word is small; a hidden-by-hidden matmul per
word is not. (`gliner-browser/results/bridge_gliner-web-2.json`)
