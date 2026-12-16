+++
id = "kokoro-onnx-kinescript--kokoro-onnx-exports-kokoro-onnx-s-any"
kind = "gotcha"
title = "Kokoro ONNX exports (kokoro-onnx's, or any traced with `KModel(disable_complex=True)`) sound different from PyTorch Kokoro"
source = "2026:kokoro-onnx-kinescript"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:810"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Kokoro ONNX exports (kokoro-onnx's, or any traced with `KModel(disable_complex=True)`) sound different from
  PyTorch Kokoro.** kokoro's `CustomSTFT`, the STFT used for export, gets two things wrong against
  `torch.stft`/`torch.istft`. Its inverse omits the one-sided ×2 and the overlap-window normalisation, giving
  +2.9 dB below 1 kHz and about −2.2 dB above relative to PyTorch. Its forward Nyquist sine row is 4e-15 instead of
  0, which flips that bin's phase between ±π in 308 of 955 frames. Fix both at load time by passing corrected
  weights for the `kmodel.decoder.generator.stft.*` initializers to `onnxruntime.SessionOptions.add_initializer`
  (formulas in `kokoro-onnx-kinescript/stft_probe.py`, `stft_correction`). (`kokoro-onnx-kinescript` Findings 4, 5)
