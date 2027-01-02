+++
id = "hardin-census--a-size-cap-in-a-checker-must-say-unknown"
kind = "gotcha"
title = "A size or precision cap inside a checker must answer unknown, never false"
applies_when = "You write a verifier that decides claims by exact arithmetic with a modulus, a bound or a time limit, and report its refutations"
source = "2027-01/hardin-census"
tags = ["verification", "exact-arithmetic"]
supersedes = []
+++
A program checked claims such as "this sequence satisfies a recurrence of order 75". It searched for the
recurrence modulo a 127-bit prime, and treated any coefficient above 2^100 as a failed search. The calling
code read a failed search as "no such recurrence", so three true claims (OEIS A232960, A269294, A256731)
were reported as false. Their coefficients were above the cap.

Return three values (true, false, unknown), let only an exact counterexample produce false, and count
the unknowns in the report. Test with an input whose answer lies beyond each cap. My own tests had
missed this fault. Have someone else review the code: an agent that was not told what to expect found it.
