+++
id = "tiny-voca-voices--source-filter-tts-whose-network-predicts-cepstra"
kind = "gotcha"
title = "A source-filter TTS whose network predicts cepstra exposes formant, tilt and breath controls without retraining"
source = "2026:tiny-voca-voices"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:827"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A source-filter TTS whose network predicts cepstra exposes formant, tilt and breath controls without
  retraining.** rfft of a complex cepstrum gives log-magnitude (real part) and an already-continuous phase
  (imaginary part), so resampling both linearly along frequency warps every formant by an exact factor (measured
  0.90 → 0.90 at the filter). In ONNX the warp is a hat-function interpolation matrix built from a scalar input and
  multiplied into the fixed cepstrum-to-spectrum matrices. tiny-voca, DDSP and neural-homomorphic vocoders all have
  this shape. (`tiny-voca-voices` Finding 4)
