+++
id = "ttt-embed-quantized--hugging-face-reachability-differs-between-two-ccotw"
kind = "gotcha"
title = "Hugging Face reachability differs between two CCotw containers running the same task at the same time — state the environment with any egress claim"
source = "2026:ttt-embed-quantized"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:1583"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **Hugging Face reachability differs between two CCotw containers running the
  same task at the same time — state the environment with any egress claim.**
  Issue #33 warned that HF load-balances its LFS redirect between
  `us.gcp.cdn.hf.co` (allowlisted) and `us.aws.cdn.hf.co` (not). Two encodes of
  that issue ran concurrently on 2026-08-14: one downloaded all three SciFact
  files **first try on `us.aws.cdn.hf.co`**, the supposedly-blocked leg; the
  other found **every** HF host refused — `huggingface.co`, `hf.co`,
  `datasets-server.huggingface.co`, `cdn-lfs.hf.co` *and both CDN legs* —
  answering `connect_rejected / gateway answered 403 to CONNECT`. Same repo,
  same day, same nominal platform. So this is not merely claude.ai-vs-CCotw
  (`bekko-embedding-bench`'s reading, still correct as far as it went): **egress
  policy varies per environment configuration and must be probed, never
  inherited** — from a spec, from a prior writeup, or from a sibling run. Two
  practical corollaries: `curl` alone hides the reason as bare exit 56, so read
  the proxy's own error to distinguish a policy denial from a transient failure;
  and **a policy denial is not to be retried or routed around** — find a
  sanctioned source instead. Keep retry loops for the environments that need
  them, and label which environment any egress claim came from, the same
  discipline `nproc`-with-throughput already gets.
  (`ttt-embed-quantized/RESULTS.md`)
