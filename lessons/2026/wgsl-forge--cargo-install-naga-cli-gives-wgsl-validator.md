+++
id = "wgsl-forge--cargo-install-naga-cli-gives-wgsl-validator"
kind = "gotcha"
title = "`cargo install naga-cli` gives a WGSL validator in about 3 minutes"
source = "2026:wgsl-forge"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1114"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **`cargo install naga-cli` gives a WGSL validator in about 3 minutes** (naga 30.0.1, `naga file.wgsl`,
  milliseconds per file), quicker to loop on than a browser. It accepts naga extensions that Tint rejects
  (`int64`, `f16`, ray queries), so a shader can pass naga and fail in Chromium; check both. naga 30 also
  types `array<e, 2>`, where `e` aliases `i32`, as different from `array<i32, 2>`, and Tint does not.
  (`wgsl-forge/ERRORS.md` #5)
