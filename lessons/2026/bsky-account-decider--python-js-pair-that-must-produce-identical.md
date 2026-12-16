+++
id = "bsky-account-decider--python-js-pair-that-must-produce-identical"
kind = "gotcha"
title = "A Python/JS pair that must produce identical text needs Python's rounding and whitespace in JS"
source = "2026:bsky-account-decider"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1997"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **A Python/JS pair that must produce identical text needs Python's rounding and whitespace in JS.**
  `f"{x:.1f}"` rounds an exact binary tie to even (2.25 -> "2.2") where `toFixed` rounds up; exact tenths
  ties only happen when `x*4` is an odd integer. `str.split()` does not treat U+FEFF as whitespace and JS
  `\s` does. With both handled, 25,589 of 25,589 strings matched. (`bsky-account-decider/web/state.js`)
