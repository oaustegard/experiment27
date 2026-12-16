+++
id = "browser-decider--partial-token-table-fetch-miss-does-not"
kind = "negative"
title = "A partial token table with fetch-on-miss does not suit open text (browser-decider)"
source = "2026:browser-decider"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4895"
section = "Negative results — do not re-derive"
tags = []
supersedes = []
+++
### A partial token table with fetch-on-miss does not suit open text (browser-decider)

Shipping the most frequent rows of Ettin-17m's 4-bit table and fetching missing rows by range keeps
answers exact, but on 626 held-out Bluesky accounts a 16K-row core (2.0 of 6.4 MB) left 99.8% of accounts
needing fetches (median 27 rows), and every row seen in 675 other accounts (26K) still left 99.4%. The
benchmark's synthetic text needed one in 29% to 42% of cases. Measure coverage on real, held-out input
before building the loader. (`browser-decider/results/vocab_fallback.json`)
