+++
id = "nl2sh-instantiate--execution-scored-eval-capped-what-container-may"
kind = "gotcha"
title = "An execution-scored eval is capped by what the container may run, and no wider fixture lifts it — pick the corpus for the scorer"
source = "2026:nl2sh-instantiate"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1791"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **An execution-scored eval is capped by what the container may run, and no
  wider fixture lifts it — pick the corpus for the scorer.** Building the
  `funceq` fixture from every path the *gold* commands name (113 files) still
  leaves **0.22 coverage** on the cyber corpus: 48 of 164 golds exit 127
  because `nmap`, `john`, `fcrackzip` and `msfconsole` are absent by design, 34
  golds and 19 predictions hit the deny list (`curl`, `ssh`, `scp`, `kill`),
  and 19 more exit 1 in a fixture that cannot hold their real state. Installing
  offensive tooling to score an eval is not a trade worth making. NL2SH-ALFA
  writes its paths under `/testbed` precisely so its rows execute, which is why
  it is the corpus where functional equivalence decides.
  (`nl2sh-instantiate/funceq_ext.py`, `funceq_alfa.py`)
