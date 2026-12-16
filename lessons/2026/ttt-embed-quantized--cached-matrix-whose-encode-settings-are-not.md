+++
id = "ttt-embed-quantized--cached-matrix-whose-encode-settings-are-not"
kind = "method"
title = "A cached matrix whose encode settings are not recorded is not reusable, no matter how exactly its shape and provenance match"
source = "2026:ttt-embed-quantized"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:110"
section = "Cross-cutting principles"
tags = []
supersedes = []
+++
- **A cached matrix whose encode settings are not recorded is not reusable, no
  matter how exactly its shape and provenance match.** `ttt-embed-quantized`
  needed SciFact under jina-v5-nano; `rotation-decorrelation` already had a
  `jina_scifact_corpus.npy` — same corpus, same embedder, cached in a
  `claude-container-layers` release. It was declined and the 15-minute encode
  paid anyway, because nothing anywhere recorded its `dim` / `max_length` /
  prefix / pooling. The trap is that reuse would have *looked* fine: had it been
  256-dim, every shape, dtype and norm check would have passed and the
  incomparability would have been permanently silent. **"Prior art exists" and
  "prior art is usable" are different findings, and the second one needs
  recorded settings, not a matching filename.** Corollary for producers: an
  embedding artifact ships its full encode configuration next to it or it is
  write-only — `ttt-embed-quantized/data/meta.json` carries encoder repo,
  release tag, asset SHA256, dim, max_length, pooling rule, prefixes and text
  template for exactly this reason. (`ttt-embed-quantized/RESULTS.md`,
  `ERRORS.md`)
