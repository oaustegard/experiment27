+++
id = "remex-proptest--9-property-test-library-at-shapes-own"
kind = "method"
title = "9. Property-test a library at shapes its own suite never uses, and split the hunt by area"
source = "2026:remex-proptest"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:538"
section = "Cross-cutting principles"
tags = []
supersedes = []
+++
### 9. Property-test a library at shapes its own suite never uses, and split the hunt by area

remex's ~600 tests all passed while the two `.npz` writers disagreed whenever
`d * bits` is not a multiple of 8: no test loaded one class's file with the
other at such a width, so cross-class reads were silently wrong. Generating small odd `d` found it at once.
Four agents, one per area (search paths, containers, stateful caches, encode),
produced 68 failing regression cases covering 21 distinct defects, and three of
the four found the same warm-cache guard bypass independently, which is a
useful confidence signal. Practicalities: tell each agent to wait on long runs
with a background job and its completion notice, never a `sleep` loop (three of
four were stopped by an auto-mode denial for one); expect Sonnet agents doing
this to cost ~450k tokens each; and reproduce every finding yourself before
fixing, since agents mark their own ambiguity well but not always their
harness bugs. (`remex-proptest/RESULTS.md`)

**Use when:** a library with a passing suite whose inputs cluster on a few
shapes or settings.
