+++
id = "general--remaxkb-s-kbwriter-commit-embeds-every-pending"
kind = "gotcha"
title = "`remax_kb`'s `KBWriter.commit()` embeds every pending chunk in ONE `encode()` call"
source = "2026"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1829"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **`remax_kb`'s `KBWriter.commit()` embeds every pending chunk in ONE
  `encode()` call.** At 1,871 chunks the Jina ONNX attention mask asks for a
  23,542,628,352-byte buffer and onnxruntime dies at `attn_mask_reformat_full`.
  Batch inside `encode()` by SUBCLASSING the embedder, not wrapping it —
  `read_v2._validate_embedder` checks `fingerprint()` against the manifest, so a
  wrapper that does not forward `fingerprint`/`prompts`/`full_dim` cannot open
  the `.kb` it just wrote. Also: q4 Jina ONNX on 4 vCPU does ~4 chunks/s on real
  ~400-char text, not the ~160/s a short-string microbenchmark suggests.
  (`toc-path-remax_kb/run_arms.py`)
