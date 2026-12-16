+++
id = "embeddinggemma2-webgpu-tail--model-card-s-worked-example-free-end"
kind = "gotcha"
title = "A model card's worked example is a free end-to-end check"
source = "2026:embeddinggemma2-webgpu-tail"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1377"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A model card's worked example is a free end-to-end check.** EmbeddingGemma 2's card prints four
  cosine scores for a query and four documents; the q4 graph on CPU onnxruntime and in the browser on
  WebGPU both reproduce them to 3 places (0.684 / 0.854 / 0.752 / 0.783), which validates tokenizer,
  prompts, feeds and pooling at once. EG2 q4 ONNX inputs, for the record: `input_ids`,
  `attention_mask` (int64), `image/video/audio_features` (empty `[0, 512]` float32 for text);
  `sentence_embedding` is already unit and equals the normalized masked mean of `last_hidden_state`.
  (`embeddinggemma2-webgpu-tail/run/ref_real.py`)
