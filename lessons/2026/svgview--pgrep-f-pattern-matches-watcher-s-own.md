+++
id = "svgview--pgrep-f-pattern-matches-watcher-s-own"
kind = "gotcha"
title = "`pgrep -f <pattern>` matches the watcher's own command line"
source = "2026:svgview"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4310"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **`pgrep -f <pattern>` matches the watcher's own command line.** A wait loop
  written as `until ! pgrep -f trainer; do sleep 30; done` never exits, because
  the shell running it contains "trainer" in its own argv. A second attempt
  with a malformed predicate exited *immediately* and reported the job finished
  while it was still running — the more dangerous failure. Wait on a PID
  (`while kill -0 $PID`), which cannot self-match. This is "a check that cannot
  fail is not a check" (see `svgview` below) in wait-loop form.
