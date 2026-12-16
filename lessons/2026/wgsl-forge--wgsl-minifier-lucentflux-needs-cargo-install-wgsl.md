+++
id = "wgsl-forge--wgsl-minifier-lucentflux-needs-cargo-install-wgsl"
kind = "gotcha"
title = "`wgsl-minifier` (LucentFlux) needs `cargo install wgsl-minifier --features bin`, and exits 0 without writing anything when it fails"
source = "2026:wgsl-forge"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1119"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **`wgsl-minifier` (LucentFlux) needs `cargo install wgsl-minifier --features bin`, and exits 0
  without writing anything when it fails.** Version 0.7.0 rejected or crashed on 36 of 86 current
  shaders (it embeds an older naga). Treat a missing output file as a failure.
  (`wgsl-forge/tests/bench_minify.py`)
