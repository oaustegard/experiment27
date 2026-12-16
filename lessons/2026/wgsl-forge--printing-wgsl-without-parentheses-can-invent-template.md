+++
id = "wgsl-forge--printing-wgsl-without-parentheses-can-invent-template"
kind = "gotcha"
title = "Printing WGSL without parentheses can invent a template list"
source = "2026:wgsl-forge"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1123"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Printing WGSL without parentheses can invent a template list.** `f((a<b), c>d)` printed as
  `f(a<b,c>d)` lexes as `a<b,c>` followed by `d`, because WGSL decides `<` by a lexical scan. A WGSL
  printer or code generator should re-lex its output and keep the parentheses where a relational `<`
  turned into a template start. (`wgsl-forge/forge/printer.py`)
