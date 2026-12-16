+++
id = "wgsl-image-diffusion--clean-fid-0-1-35-calls-scipy"
kind = "gotcha"
title = "clean-fid 0.1.35 calls `scipy.linalg.sqrtm(..., disp=False)`, which current scipy rejects"
source = "2026:wgsl-image-diffusion"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2103"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **clean-fid 0.1.35 calls `scipy.linalg.sqrtm(..., disp=False)`, which current scipy rejects** (TypeError).
  Take its Inception features (`fid.get_folder_features` with `build_feature_extractor("clean", device)`)
  and compute the Fréchet distance yourself; keep the real features to reuse for a nearest-neighbour copy
  check. FID-5k reads higher than published FID-50k, so report it beside a real-vs-real floor at the same n
  (AFHQv2: 1.45; CelebA: 2.55). (`wgsl-image-diffusion/train/eval.py`)
