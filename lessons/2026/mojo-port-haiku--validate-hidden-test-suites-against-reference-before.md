+++
id = "mojo-port-haiku--validate-hidden-test-suites-against-reference-before"
kind = "method"
title = "Validate hidden test suites against a reference before any model sees the task"
source = "2026:mojo-port-haiku"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:5288"
section = "Not done"
tags = []
supersedes = []
+++
### Validate hidden test suites against a reference before any model sees the task

Author spec, tests, and a reference implementation together; the suite must pass
against the reference before it grades anything else. In
`orchestrated-coding-pareto` this caught authoring bugs in 3 of 14 suites — one
wrong test expectation that would have failed every arm on correct code, one
reference/spec disagreement that would have graded spec-compliant code as wrong,
one mangled-but-accidentally-correct reference. A hidden suite that has never
passed a known-good solution is an unvalidated measuring instrument.
(`orchestrated-coding-pareto/ERRORS.md`)

A suite can also lose tests without failing any. Patching
`difflib.SequenceMatcher` before `doctest.DocTestSuite(difflib)` runs makes
doctest skip the class, because its `__module__` is no longer `difflib`: 57
tests became 48, all green. Compare the test count against the reference
run, not just the failures; collect such suites before patching, with
`extraglobs`. (`mojo-port-haiku/oracle/difflib/run_upstream.py`)
