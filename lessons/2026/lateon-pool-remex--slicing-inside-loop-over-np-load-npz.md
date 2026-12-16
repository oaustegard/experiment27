+++
id = "lateon-pool-remex--slicing-inside-loop-over-np-load-npz"
kind = "gotcha"
title = "Slicing inside a loop over an `np.load(...npz)` handle re-reads the whole array each time"
source = "2026:lateon-pool-remex"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:851"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Slicing inside a loop over an `np.load(...npz)` handle re-reads the whole array each time.**
  `NpzFile.__getitem__` decompresses the member on every `z["T"]` (here the token-vector array), and a slice of each copy is a view that pins
  it: merging 1,000 per-document slices from a 130 MB chunk took 13 GB and an OOM (exit 137). Read each member
  once (`with np.load(f) as z: T = z["T"]`) and slice the local array. (`lateon-pool-remex/ERRORS.md` #1)
