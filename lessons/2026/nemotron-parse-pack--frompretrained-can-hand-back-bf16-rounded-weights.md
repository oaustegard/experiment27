+++
id = "nemotron-parse-pack--frompretrained-can-hand-back-bf16-rounded-weights"
kind = "gotcha"
title = "`from_pretrained` can hand back bf16-rounded weights even with `torch_dtype=float32`"
source = "2026:nemotron-parse-pack"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2059"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **`from_pretrained` can hand back bf16-rounded weights even with `torch_dtype=float32`.** Nemotron Parse's
  `__init__` casts submodules to the config's bfloat16, so `.float()` afterwards holds bf16 values (0.008 absolute
  error in one embedding). Reload `model.safetensors` with `load_state_dict(strict=False)` before measuring a
  quantization against "fp32". (`nemotron-parse-pack/run/ref.py`, `run/kaggle_eval.py`)
