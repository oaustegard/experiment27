+++
id = "svgview--check-that-cannot-fail-not-check-gui"
kind = "gotcha"
title = "**A check that cannot fail is not a check.** The GUI smoke test in `svgview/` originally asserted \"the screenshot contains at least N distinct colours\" after ea"
source = "2026:svgview"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1770"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
**A check that cannot fail is not a check.** The GUI smoke test in `svgview/`
originally asserted "the screenshot contains at least N distinct colours" after
each keypress. It passed for all seven bindings while *none* of the keystrokes
were being delivered, because the assertion was equally true of the unchanged
frame. Two symptoms should have been read as failure and were not: every state
reported the identical colour count, and the pass came on the first try.

The generalizable form: an assertion whose truth does not *depend on* the thing
under test will report success on a no-op. Prefer differential checks — the
frame must change when it should, and a toggle pressed twice must return to the
byte-identical frame it started from — and when a fresh test suite passes
first-try, deliberately break the subject and confirm it goes red. This is
principle 1 (verify with a disjoint code path) applied to the *test* rather than
the result.
