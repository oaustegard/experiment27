+++
id = "wgsl-diffusion--build-torch-reference-from-exported-weight-file"
kind = "gotcha"
title = "Build a torch reference from the exported weight file, not from the checkpoint beside it"
source = "2026:wgsl-diffusion"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:920"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Build a torch reference from the exported weight file, not from the checkpoint beside it.** A mirror
  loop replaced `ema.pt` between the export and the reference copy, and a correct GPU result read as a
  28 dB mismatch until the reference was rebuilt from `weights.bin` (142 dB). (`wgsl-diffusion/ERRORS.md`,
  `run/ref_from_bin.py`)
