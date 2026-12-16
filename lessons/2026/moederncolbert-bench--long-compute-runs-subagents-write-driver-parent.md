+++
id = "moederncolbert-bench--long-compute-runs-subagents-write-driver-parent"
kind = "gotcha"
title = "Long compute runs: subagents write the driver, the parent runs it"
source = "2026:moederncolbert-bench"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:3673"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
### Long compute runs: subagents write the driver, the parent runs it

- A multi-hour sweep placed inside an Opus subagent's turn stalled: its compute
  was bound to per-call tool timeouts and it went silent with no journal on disk.
  What worked: the subagent delivers a per-unit-checkpointed, resumable trainer
  plus a smoke test; the parent launches `nohup ./run_all.sh` once and arms an
  hourly `send_later` that reads the journal, relaunches if the process is gone,
  and finishes the writeup when the journal says done. Sweep completed in
  55 minutes against a 3-4 hour estimate. (`alta-superposition/run_all.sh`)

- **A near-rank-1 cost matrix is the shortest-augmenting-path assignment
  solver's worst case, not its easy one.** `scipy.optimize.linear_sum_assignment`
  on 4 vCPU: at N=2,000, 3,072 ms for `outer(a, b)` against 225 ms for iid
  random and 126 ms for banded — 13.6x. Near-ties lengthen every augmenting-path
  search. The empirical exponent on random matrices from N=50 to N=1,000 is
  2.16, matching LAPJV's O(N^2) average case rather than the O(N^3) worst case
  usually quoted. Both matter only above N ~ 250; at N=50 every structure solves
  in 0.064-0.067 ms. If a design's matrices are near rank-1 (see the rank-1
  energy entry above) and the slate might grow, budget from the rank-1 column.
  (`spd-hungarian-decoder/solver_bench.py`)

- **A dense `sgemm`/`sgemv` encode is not byte-reproducible across machines,
  even with a byte-identical matrix.** Forcing four OpenBLAS kernel families
  (`OPENBLAS_CORETYPE`) on one CPU gave four code hashes for the same remex
  `rht` encode (flip rate 3e-7 to 1e-6), and x86, ARM and Apple Silicon all
  differ. A transform made only of gathers, sign multiplies and pairwise
  add/sub in a fixed order hashes identically on all of them, and a NumPy
  reference with the same operation order matches the C build bit for bit.
  Build with `-ffp-contract=off` so no multiply is fused into an add.
  (`rht-operator-native/RESULTS.md`)
- **A float32 table derived from float64 intermediates inherits their ulp
  noise, even when the float32 results of those intermediates agree.**
  `remex.codebook.lloyd_max_codebook` iterates through `scipy.stats.norm`,
  whose values differ by an ulp across NumPy's SIMD dispatch (x86-64-v4 vs
  v3). Its float32 centroids came out identical on four machines; its
  boundaries, midpoints of the float64 centroids, differed on all four at 4
  and 8 bits (the 4-bit middle boundary is 0.0 on one level and 3.6e-17 on
  another). Midpoints of the float32 centroids agree everywhere. Reproduce a
  suspected dispatch dependence locally with
  `NPY_DISABLE_CPU_FEATURES="X86_V4"`; `numpy.show_runtime()` lists the
  names. (`rht-operator-native/check_simd_codebook.py`)

- **Do not standardize calibrated-probability features before a linear probe.** Jev Noul
  probabilities are 2-decimal and 87.5% of them sit at ≤ 0.02; StandardScaler gives a rare tag
  wandering between 0.01 and 0.03 unit variance and the probe fits that noise. On 24 arXiv labels
  the same 256-d features scored micro-F1 0.347 standardized vs 0.566 raw at 50 labels, 0.620 vs
  0.697 at 500; dense unit-norm embeddings lost only at 50 labels (0.471 vs 0.517). Give raw
  features a C grid that reaches 100 to 1000. Quantizing to 1 to 3 bits recovers part of the loss,
  which is how it surfaced: a coarser code beat the floats. (`jev-tag-encoder/probe_codes.py`)
- **Quantizing skewed probabilities: cut in logit space, not uniformly.** Sign bit plus
  confidence buckets over Jev tag probabilities: 3 logit-spaced bits (cuts .03/.1/.25/.5/…)
  matched the floats on Bernoulli-score retrieval (−0.011 [−0.031, +0.009] nDCG@10) and cost
  0.043 micro-AP; 3 uniform bits cost 0.053 and 0.080. A threshold decision at 0.5 needs only the
  sign bit, and F1 at 0.5 was identical under every code. (`jev-tag-encoder/quant_eval.py`)

- **Model families with one tokenizer and one head width need not share a vector space; measure it
  before mixing sizes.** SauerkrautLM-MoEdernColBERT 1.5M/27M/115M share tokenizer and 128-d head, and
  every mixed query/document pair scores at chance on NanoBEIR (0.002–0.005 vs 0.59–0.64). With a shared
  tokenizer the check is one line: cosine of the same document token row across sizes (≈0 here).
  An orthogonal map recovers 27M→115M only to 0.444. (`moederncolbert-bench/RESULTS.md` findings 1–3)
- **A top-k MoE router makes cross-device parity a near-tie lottery.** MoEdernColBERT-1.5M has a
  top-2/top-3 router gap of 5.6e-8 on one of 41k fixture tokens; the same WGSL engine is at cosine 1.0
  on Metal and SwiftShader and 0.9958 min on an iPhone. Report per-row counts, and check router margins
  before chasing a kernel bug. (`moederncolbert-bench/RESULTS.md` finding 6)
- **sentence-transformers 6.2 `preprocess(task="query")` omits a legacy ColBERT marker that
  `encode_query` inserts.** For PyLate-era checkpoints with `query_prefix: "[Q] "`, build reference
  inputs through `encode_query`/`encode_document`, not `preprocess`; MoEdernColBERT's forward also keys
  full query attention on that marker. (`moederncolbert-bench/RESULTS.md` finding 8)
