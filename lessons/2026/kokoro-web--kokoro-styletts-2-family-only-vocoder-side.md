+++
id = "kokoro-web--kokoro-styletts-2-family-only-vocoder-side"
kind = "gotcha"
title = "Kokoro (StyleTTS 2 family): only the vocoder side packs to int8"
source = "2026:kokoro-web"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:764"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Kokoro (StyleTTS 2 family): only the vocoder side packs to int8.** The parts that set durations (BERT, the
  duration encoder, its LSTM) move word times under int8, and the F0 predictor and the LSTM feeding it move pitch
  (p90 31 and 27 cents against a 14-cent run-to-run floor) without moving a word. The vocoder, the acoustic text
  encoder and the N (energy) predictor pack for free. Check pitch with Praat, not waveform correlation, which falls
  for any pitch change. (`kokoro-web` Finding 1)
