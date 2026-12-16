+++
id = "code-index-duplication--report-configuration-tool-ships-not-one-harness"
kind = "gotcha"
title = "Report the configuration the tool ships, not the one the harness finds most flattering"
source = "2026:code-index-duplication"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3071"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Report the configuration the tool ships, not the one the harness finds most
  flattering.** The same experiment first scored 9/9 excluding only the query
  *file* — but in real CLI use, same-directory neighbours filled every result
  slot, so `--file` excludes the query's whole *directory*. The harness was
  changed to match before any number was written down. Headline was unchanged
  here; the discipline is what matters, because the gap between "what I measured"
  and "what it does" is invisible in the writeup unless you go looking.
  (`code-index-duplication/RESULTS.md`)
