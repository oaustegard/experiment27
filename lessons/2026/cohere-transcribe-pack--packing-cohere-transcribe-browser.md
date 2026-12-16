+++
id = "cohere-transcribe-pack--packing-cohere-transcribe-browser"
kind = "method"
title = "Packing Cohere Transcribe for the browser (cohere-transcribe-pack)"
source = "2026:cohere-transcribe-pack"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:6446"
section = "Not done"
tags = []
supersedes = []
+++
### Packing Cohere Transcribe for the browser (cohere-transcribe-pack)

- **Count a multilingual vocabulary's script split before planning a per-language pack.** Cohere Transcribe 2 Nano's
  14 languages share 16,384 tokens, 10,130 of them pure ASCII. English needs only those, so an English-only pack
  could drop the other rows and save about 6 MB of a 216 MB pack. (`cohere-transcribe-pack/RESULTS.md`, Model)
- **4-bit codes with one scale per 128 weights kept a 456M speech model's accuracy on 14 languages.** With one scale
  per row, the same codes cost +0.28 WER points on English and +0.72 on 13 FLEURS languages; with one scale per 128
  weights and the clip range chosen by mean-squared error, +0.06 and −0.01, intervals including zero, for 38 MB more
  than per-row. Whisper at per-row 4 bits scored over 80 WER (`whisper-pack` Finding 3).
  (`cohere-transcribe-pack/results/table.json`)
- **R2's REST upload answers a burst of PUTs with a JSON error carrying code 971 ("please wait").** curl exits 0 on
  it, so check the body for the code and back off, 10 s doubling. (`cohere-transcribe-pack/run/shard.py`)
