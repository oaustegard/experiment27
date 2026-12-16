+++
id = "embedding-inversion--tokenizers-padding-enabled-lenencoding-ids-batch-s"
kind = "gotcha"
title = "With `tokenizers` padding enabled, `len(encoding.ids)` is the batch's padded length, not the string's"
source = "2026:embedding-inversion"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1519"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **With `tokenizers` padding enabled, `len(encoding.ids)` is the batch's
  padded length, not the string's.** Count `sum(encoding.attention_mask)`. A
  ≤ 40-token filter dropped an entire corpus because every string reported the
  longest one's length. (`embedding-inversion/ERRORS.md` #1)
