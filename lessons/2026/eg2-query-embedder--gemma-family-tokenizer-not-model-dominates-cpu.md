+++
id = "eg2-query-embedder--gemma-family-tokenizer-not-model-dominates-cpu"
kind = "gotcha"
title = "A Gemma-family tokenizer, not the model, dominates a CPU cold start"
source = "2026:eg2-query-embedder"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2356"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A Gemma-family tokenizer, not the model, dominates a CPU cold start.** EmbeddingGemma 2's
  `tokenizer.json` (32 MB, 262,144 vocab, 514,906 merges) takes ~1.4 s to parse and build in
  `@huggingface/tokenizers`, against 0.4 s to create the onnxruntime session for the 174 MB q4 model.
  Native Rust `tokenizers` (npm 0.23.2) takes the same 1.37 s; a V8 startup snapshot of the built
  tokenizer saves only ~0.4 s for a 98 MB blob. Budget cold start from the tokenizer. Under a
  0.25-vCPU quota the whole start takes 16 s. (`eg2-query-embedder/RESULTS.md`)
