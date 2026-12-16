+++
id = "mojo-port-haiku--snowballstemmer-stemmerlang-silently-returns-pystemmer-s-c"
kind = "gotcha"
title = "`snowballstemmer.stemmer(lang)` silently returns PyStemmer's C stemmer when PyStemmer is installed"
source = "2026:mojo-port-haiku"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1900"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **`snowballstemmer.stemmer(lang)` silently returns PyStemmer's C stemmer when
  PyStemmer is installed.** Use `snowballstemmer.<lang>_stemmer.<Lang>Stemmer`
  for the pure-Python baseline. PyStemmer caches stems by default; benchmark it
  with `Stemmer.Stemmer(lang, 0)` or repeated words flatter C. jellyfish's
  Rust `jaro_similarity` compares grapheme clusters on non-ASCII, unlike its
  Python fallback. (`mojo-port-haiku/`)
