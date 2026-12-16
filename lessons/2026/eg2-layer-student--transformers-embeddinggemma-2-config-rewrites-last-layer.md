+++
id = "eg2-layer-student--transformers-embeddinggemma-2-config-rewrites-last-layer"
kind = "gotcha"
title = "transformers' EmbeddingGemma 2 config rewrites the last layer of a cut model"
source = "2026:eg2-layer-student"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1242"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **transformers' EmbeddingGemma 2 config rewrites the last layer of a cut model.**
  `EmbeddingGemma2TextConfig.__post_init__` forces the last entry of `layer_types` to
  `full_attention`, editing the list you passed in place, so a model cut after a sliding
  layer silently gets RoPE theta 1e6 on its last layer. Copy the list, build the config,
  then assign the copy. (`eg2-layer-student/ERRORS.md` 3)
