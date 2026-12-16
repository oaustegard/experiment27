+++
id = "tiny-voca-voices--fastspeech-style-tts-packs-like-kokoro-int8"
kind = "gotcha"
title = "FastSpeech-style TTS packs like Kokoro: int8 everywhere except the encoder and duration predictor"
source = "2026:tiny-voca-voices"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:840"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **FastSpeech-style TTS packs like Kokoro: int8 everywhere except the encoder and duration predictor.** For
  tiny-voca that gives 10.0 MB against 21.4 MB at fp32, with every duration identical and pitch p90 at 6.6 cents.
  int8 on the duration path moved 0.5% of durations and pitch p90 to 30.6 cents. (`tiny-voca-voices` Finding 3)
