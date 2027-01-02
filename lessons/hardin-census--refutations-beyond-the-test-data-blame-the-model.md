+++
id = "hardin-census--refutations-beyond-the-test-data-blame-the-model"
kind = "method"
title = "A generated program that matches every test value can still be wrong beyond them, for example at a fixed limit"
applies_when = "You accept programs or models written by a swarm because they reproduce all the given data, and then use them outside that data"
source = "2027-01/hardin-census"
tags = ["swarm", "haiku", "verification"]
supersedes = []
+++
Haiku workers wrote counting programs for about 13,000 OEIS sequences from each title and its first nine
terms. Each program had to give all the listed terms, and was then used to test formulas that fit those terms. Ten true
formulas seemed to fail at n = 63 or 64, because one worker had written `range(60)` and no listed term
reaches that limit. Another 35 formulas really are
wrong, and each disagrees with a listed term.

- When a program disagrees with a well-fitted formula only outside the test data, suspect the program first.
- List every number in the program that is larger than the numbers in the task, and ask why it is there
  (`2027-01/hardin-census/caps.py` does this).
- Have another worker write a second program, and compare the two beyond the test data.
- Tell the workers not to use fixed limits.
