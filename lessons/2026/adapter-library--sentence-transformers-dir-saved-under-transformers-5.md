+++
id = "adapter-library--sentence-transformers-dir-saved-under-transformers-5"
kind = "gotcha"
title = "A sentence-transformers dir saved under transformers 5 does not load under 4.57.1's AutoTokenizer"
source = "2026:adapter-library"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:936"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A sentence-transformers dir saved under transformers 5 does not load under 4.57.1's AutoTokenizer.**
  The 10 MB Ettin embedder (`e17c`, ettin-native release) fails with `ValueError: Tokenizer class
  TokenizersBackend does not exist`; experiments pin 4.57.1. Use `PreTrainedTokenizerFast(tokenizer_file=...,
  pad_token="[PAD]")` and pass `return_token_type_ids=False` for ModernBERT. (`adapter-library/run/knn.py`)
