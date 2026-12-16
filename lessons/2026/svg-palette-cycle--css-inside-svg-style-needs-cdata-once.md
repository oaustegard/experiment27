+++
id = "svg-palette-cycle--css-inside-svg-style-needs-cdata-once"
kind = "gotcha"
title = "CSS inside an SVG `<style>` needs CDATA once it contains `<`"
source = "2026:svg-palette-cycle"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1906"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **CSS inside an SVG `<style>` needs CDATA once it contains `<`.**
  `@property --x{syntax:'<color>'}` is invalid XML in a standalone .svg, and
  inlined in HTML the parser reads `<color>` as an element: the stylesheet
  ends up with zero rules and every fill renders black, with no error. Wrap
  the CSS in `<![CDATA[ ]]>`, which both parsers accept. Also, `var()` works
  in CSS but not in presentation attributes (`fill="var(--b)"` is black), so
  put it in a class. (`svg-palette-cycle/`)
