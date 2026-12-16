+++
id = "ui-sdk-preact--check-restyle-s-contrast-rendered-pages-not"
kind = "gotcha"
title = "Check a restyle's contrast on the rendered pages, not only on the token pairs"
source = "2026:ui-sdk-preact"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:895"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Check a restyle's contrast on the rendered pages, not only on the token pairs.** Every pair in the ui-sdk
  showcase palette passed 4.5:1, and axe-core still found 79 violations per theme: upstream colors keyboard
  shortcuts and group labels with `--line`, outside-month calendar days with `--line-disabled`, and mixes 60% ink
  into the surface for a highlighted row's shortcut. A dotted stage background had also left 1,920 checks
  "incomplete": axe cannot read contrast over a gradient. (`ui-sdk-preact/showcase/check.mjs`)
