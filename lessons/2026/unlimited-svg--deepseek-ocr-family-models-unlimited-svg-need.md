+++
id = "unlimited-svg--deepseek-ocr-family-models-unlimited-svg-need"
kind = "gotcha"
title = "DeepSeek-OCR-family models (Unlimited-SVG) need two fixes to run at 2048 px on a 15 GB T4"
source = "2026:unlimited-svg"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:930"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **DeepSeek-OCR-family models (Unlimited-SVG) need two fixes to run at 2048 px on a 15 GB T4.** The published single safetensors shard has no `__metadata__`, so transformers 4.46 dies on `metadata.get("format")`; wrap `transformers.modeling_utils.safe_open` to report `{"format": "pt"}` instead of loading the state dict into RAM. The SAM encoder's global-attention layers then build a dense rel-pos bias over 16,384 tokens (12 GiB) and OOM; build the bias and run SDPA per 2,048-row query chunk, which is the same maths. bf16 works emulated on sm_75 at 19–24 tok/s. (`unlimited-svg/run.py`)
