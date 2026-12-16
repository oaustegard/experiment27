+++
id = "ui-sdk-preact--no-build-esm-library-many-entry-points"
kind = "gotcha"
title = "For a no-build ESM library with many entry points, chunk with rolldown, not esbuild"
source = "2026:ui-sdk-preact"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:888"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **For a no-build ESM library with many entry points, chunk with rolldown, not esbuild.** esbuild's
  `splitting` assigns whole files to chunks, so with 136 entries over a library whose barrels re-export most of
  it, one button pulled 248 KB minified through bare side-effect imports. rolldown chunks by what each entry
  uses: 45.6 KB, close to a single-entry bundle (28 KB). (`ui-sdk-preact/esm.mjs`)
