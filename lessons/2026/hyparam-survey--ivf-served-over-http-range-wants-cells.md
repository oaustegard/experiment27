+++
id = "hyparam-survey--ivf-served-over-http-range-wants-cells"
kind = "gotcha"
title = "An IVF served over HTTP Range wants its cells physically contiguous and its cell ids renumbered by centroid proximity"
source = "2026:hyparam-survey"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3618"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **An IVF served over HTTP Range wants its cells physically contiguous and its
  cell ids renumbered by centroid proximity.** A hash-partitioned IVF
  (`remex.IVFCoarseIndex`, both `lsh` and `rotated_prefix` modes) scatters the
  `nprobe` visited cells across the file and carries an `int64` permutation of
  8 bytes per vector, which is free for an in-memory scan and expensive for a
  reader that must range-fetch. hypvector does two things instead: it sorts
  rows by cluster id at write time so each cell is one contiguous byte range
  and only per-cluster counts need storing, and it renumbers cluster ids by a
  greedy nearest-neighbour walk in Hamming space so the nearest cells to any
  query land in adjacent id ranges that merge into fewer requests. Both are
  build-time-only and cost nothing per query. (`hyparam-survey/README.md`)
