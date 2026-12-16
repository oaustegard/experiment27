+++
id = "ui-sdk-preact--preact-s-useid-repeats-across-render-roots"
kind = "gotcha"
title = "Preact's `useId` repeats across `render()` roots"
source = "2026:ui-sdk-preact"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:892"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Preact's `useId` repeats across `render()` roots.** Every root starts at `P0-0`, so a page that mounts one
  root per widget gets duplicate ids and broken `aria-controls`. React's client ids are unique per page. Number
  each container from the `options.__` root hook (`ui-sdk-preact/src/fixes.js`) or render one root.
