+++
id = "temporal-routing-headroom--traceback-generated-prompt-leaks-answer-leaks-asymmetrically"
kind = "gotcha"
title = "A traceback in a generated prompt leaks the answer, and leaks it asymmetrically"
source = "2026:temporal-routing-headroom"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4133"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **A traceback in a generated prompt leaks the answer, and leaks it asymmetrically.**
  The same experiment needs bug reports whose text does not reveal where the bug lives —
  that is the premise it tests. Assertion failures name only the test file, but a
  task whose bug raises an exception produces a traceback naming the source file. So the
  presence of a source path in the report correlated with one difficulty class and
  handed away the label. An invariant test asserting the report never names the bug's file
  caught it on one task of fourteen. If a prompt is generated from tool output, enumerate
  what that output can contain across all of your inputs before trusting the one you
  read.
  (`temporal-routing-headroom/tests/test_harness.py::test_issue_does_not_leak_the_bug_site`)
