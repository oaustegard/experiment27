+++
id = "haiku-cc--cmd-tail-n-20-git-commit-commits"
kind = "gotcha"
title = "`cmd | tail -n 20 && git commit` commits even when `cmd` fails"
source = "2026:haiku-cc"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1504"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **`cmd | tail -n 20 && git commit` commits even when `cmd` fails.** Without
  `pipefail` only the last command's exit status reaches `&&`, and `tail` succeeds. Gate a
  commit on the command's own exit code (`set -o pipefail`, or `${PIPESTATUS[0]}`), never on
  a pipeline that ends in `tail`, `grep` or `tee`. (`haiku-cc/RESULTS.md` Finding 12)
