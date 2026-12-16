+++
id = "adapter-library--snapshotdownload-jhu-clsp-ettin-encoder-17m-allowpatterns"
kind = "gotcha"
title = "`snapshot_download(\"jhu-clsp/ettin-encoder-17m\", allow_patterns=[...\"*.safetensors\"])` fetches no weights: the repo ships `pytorch_model.bin`"
source = "2026:adapter-library"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:932"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **`snapshot_download("jhu-clsp/ettin-encoder-17m", allow_patterns=[..."*.safetensors"])` fetches no
  weights: the repo ships `pytorch_model.bin`.** A warm local HF cache hid this in a CPU smoke test,
  and the Colab run died at load. Include `"*.bin"`, or smoke-test with `HF_HUB_CACHE` pointed at an
  empty directory. (`adapter-library/run/lora.py`)
