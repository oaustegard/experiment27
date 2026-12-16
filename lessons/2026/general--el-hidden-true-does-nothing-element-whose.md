+++
id = "general--el-hidden-true-does-nothing-element-whose"
kind = "gotcha"
title = "`el.hidden = true` does nothing to an element whose own rule sets `display`"
source = "2026"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:911"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **`el.hidden = true` does nothing to an element whose own rule sets `display`.** An author `display: grid` on
  `.overlay` outranks the browser's default `[hidden] { display: none }`, so a title card stayed over a running
  game. Pages outside the Artifact skeleton (which adds the reset) need `[hidden] { display: none !important; }`.
  (oaustegard.github.io `games/tiltgrid/ERRORS.md`)
