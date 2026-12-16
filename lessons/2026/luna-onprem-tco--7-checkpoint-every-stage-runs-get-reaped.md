+++
id = "luna-onprem-tco--7-checkpoint-every-stage-runs-get-reaped"
kind = "method"
title = "7. Checkpoint every stage — runs get reaped"
source = "2026:luna-onprem-tco"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:379"
section = "Cross-cutting principles"
tags = []
supersedes = []
+++
### 7. Checkpoint every stage — runs get reaped

- `phase-a-bridges`, `te-bridges` — numbered idempotent stage scripts, each
  reading the prior stage's JSON and writing its own atomically
  (tmp-then-rename), safe to re-run.
- **Validate a negative set with the positives' own nearest neighbours before
  reporting an AUC.** `msd-context-classifier` round 3: bibliography positives
  vs 20 hand-written topic queries scored AUC 0.98; vs PubMed's "similar
  articles" of each positive 0.82; the uncurated population vs its neighbours
  0.75; nonlinear classifiers on the same vectors all lower. A query-built
  negative set measures how well the classifier separates your queries from
  your positives. PubMed elink `neighbor_score` gives the hard set for free;
  PMC full-text search gives the label-noise rate of any negative set (0.5–1.7%
  here). (`msd-context-classifier/RESULTS-paper.md` checks 1 and 5, ERRORS #13)
- **Before designing a vocabulary-bound task, measure how often the vocabulary
  is in the input.** `msd-context-classifier` round 3: 11% of MSD's own
  bibliography names the platform in title + abstract (predicted 30–60%), so
  an abstract-level "does this paper use MSD" filter is topic recognition, and
  a domain-adapted encoder that knows the platform's terms scores the same
  AUC (0.98) as the stock one. Compute the cue rate on the positives first;
  it decides whether adaptation, a regex, or full text is the lever.
  (`msd-context-classifier/RESULTS-paper.md`, ERRORS.md #9)
- **A delegate brief that allows "launch it in the background" produces an
  untracked process that dies with the container.** Twice in one session, both
  workers ran their long job under plain background bash despite a
  checkpoint-and-resume instruction. Brief the worker to write the script and
  hand back; the parent launches it as `Bash run_in_background:true`.
  (`msd-context-classifier/ERRORS.md` #2, #12)
- **Token-level masked-LM loss cannot see a vocabulary gap; mask whole terms.**
  `msd-context-classifier` round 2: under 15% random masking, domain-term tokens
  were *easier* than ordinary tokens for every stock encoder (ettin-150m CE 1.24
  vs 1.60) because one masked piece of `IL-6` is predicted from the other two.
  Masking every piece of a term at once and scoring exact recovery showed the
  gap (0.32 vs 0.39 on ordinary words for ettin-32m) and the adaptation (0.32 →
  0.83 after two epochs with whole-term masking). Score one target per pass or
  keep co-listed terms apart; report a per-type table from the same counters
  the aggregate uses (ERRORS.md #5). (`msd-context-classifier/mlm_ppl.py`)
- **A new BPE vocabulary cannot merge across what the pre-tokenizer splits.** ModernBERT/Ettin (and GPT-2-style) byte-level pre-tokenization separates letters, digits and hyphens first, so `GLP-1`, `IL-6`, `SARS-CoV-2` stay 3-5 pieces under any retrained vocab: a 50K PubMed BPE saved 8% of tokens, the same budget with whitespace-only splitting 21%. Decide the pre-tokenizer before the vocab size. BioClinical-ModernBERT and Clinical_ModernBERT reuse the stock tokenizer. (`lifesci-vocab-probe/RESULTS.md`)
- **Continued MLM pretraining teaches vocabulary and produces neither an
  embedding nor a better classifier.** Whole-term recovery +51 points; mean-
  pooled retrieval at chance before and after over 3,028 docs while gte-small,
  with a worse tokenizer, scores 0.96 recall@10; classifiers within two points
  of stock. Vocabulary expansion (300 tokens, mean-of-pieces init) is a length
  optimisation (−5% tokens/page), not a knowledge one. The objective decides
  what the model can do; adapt the vocabulary inside the objective you will
  deploy. (`msd-context-classifier/RESULTS-vocab.md`)
- **A site-section classifier trained on pages routes questions to the FAQ
  section.** `msd-context-classifier`: four fine-tuned encoders and a frozen
  probe at 0.91–0.96 page accuracy sent 65–76% of question-shaped inputs to
  `support`, the one section whose pages are questions. Page-fitted temperature
  and abstention thresholds were void on questions (realized error 0.59–0.77 at
  the dev-chosen threshold). 140 questions beat 617 pages by 53 macro-F1 points
  on the question task and adding the pages back cost 12. Train, calibrate and
  threshold on the distribution you will classify; a free corpus in the wrong
  shape is worse than a one-sentence label description (0.51 zero-shot by
  cosine). (`msd-context-classifier/RESULTS.md`, `ERRORS.md`)
- **Unweighted cross-entropy at 14:1 imbalance on ~600 rows leaves the small
  classes at 0.00 F1 after three epochs; a logistic regression on the same
  frozen features does not.** Run `class_weight='balanced'` / inverse-frequency
  loss weights before concluding that fine-tuning lost to a probe.
  (`msd-context-classifier/ERRORS.md` #3)
- **A shipped encoder ONNX export usually ends in the masked-LM vocab head;
  cut it before timing a classifier backbone.** `answerdotai/ModernBERT-*`,
  `onnx-community/{ettin,mmBERT}-*` `model_int8.onnx` / `model_quantized.onnx`
  all output `[b, s, vocab]`. At 512 tokens on 4 vCPU the head is 38% of
  ModernBERT-base's time and 3x for mmBERT-small (256k vocab). Check the output
  shape first; `encoder-platform-survey/cut_heads.py` truncates the graph at the
  final norm and keeps the quantized weights. `onnx-community` files also name
  their external-data sidecar by original basename, so keep the filename.
  (`encoder-platform-survey/ERRORS.md`)
- `q4-official-vs-ours`, `jina-int8-remax_kb` — CCotw silently reaps
  long-running background jobs on idle; multi-minute embedding runs must
  checkpoint to memmap/`.npz` mid-run.

- **Before reporting a ratio between a marginal cost and a price, compute the
  marginal cost's share of total cost — otherwise the ratio is true and decides
  nothing.** `luna-onprem-tco` was asked to compare the electricity cost of
  local inference against an API's per-token price, computed it carefully
  (electricity is **57×** cheaper per million input tokens), and the answer was
  useless: electricity is **3%** of the cost of owning the hardware. What
  actually decides on-prem-vs-API is a **capacity floor** — matching a closed
  model's capability forces a specific open model, whose weights force a
  minimum GPU count, whose capex you pay at 5% utilisation exactly as at 85%.
  The tell was present in the first pass and printed as a footnote *underneath*
  the headline it invalidated ("electricity is 15.7% of hardware TCO"). Generic
  form: **a per-unit comparison is only a decision input when the unit cost is
  a large share of total cost; otherwise report the share first and the ratio
  second, or not at all.** Same shape as `account-routing-tier`'s "cost the
  baseline before optimizing against it", one level up — there the error was
  optimising a cheap path, here it was *measuring* one.
  **What replaces the ratio is duty cycle**: run the same model at two scales
  and it answers oppositely for the same reason. An 800-seat fleet loses by
  2.7× because a $450 k node is bought whole and filled 17%; a single $6,000
  RTX 5090 *wins* above ~4 h/day of flat-out generation. Neither turns on
  $/token. Both turn on what fraction of a fixed capacity is used — so the
  question to ask a buy-vs-rent proposal is "what duty cycle", not "what does
  a token cost". And define the duty cycle in the unit that bills: **hours of
  flat-out generation, not hours the tool is open.** Interactive chat emits
  tokens ~5–10% of wall-clock time, so "I use it 4 hours a day" is off by an
  order of magnitude from "4 hours of generation", and it is off in the
  direction that justifies the purchase.
  (`luna-onprem-tco/RESULTS.md`, `ERRORS.md` "the framing error")

- **Any model that compares "buy capacity" against "rent per unit" must reject
  configurations that cannot serve the load, structurally — every instance of
  that error flatters buying.** `luna-onprem-tco/model.py` cheerfully returned
  `verdict: self-host` at **845% peak utilisation**, comparing one node's cost
  against a token bill that needs nine. It is not a caveat, it is a missing
  constraint: `nodes = max(1, ceil(peak_utilisation))`, with capex *and*
  throughput-derived capacity both scaling on it. Two properties make this
  class dangerous — it is invisible in aggregate annual figures (which balance
  fine), and it is **one-directional**, so it never shows up as an implausible
  result in the direction you are watching for. Assert `per-node peak ≤ 100%`
  in the checker, not in prose. The sibling error in the same file: applying a
  *serving* power floor (idle + 35% of the load delta, correct for a lightly
  loaded GPU) to genuinely **parked** hours, inflating annual kWh 35% on a box
  that is parked three-quarters of the year. (`luna-onprem-tco/ERRORS.md` #3–4)

- **Check a quoted tok/s against the decode roofline before building anything
  on it: `bandwidth / weight_bytes` is a hard single-stream ceiling.** A dense
  model reads every weight once per output token, so no amount of tuning beats
  bandwidth ÷ bytes — only a different decoding scheme (multi-token prediction,
  speculative decoding) or batching. Qwen3.8-27B at ~4.25 effective bits is
  14.8 GB against an RTX 5090's 1,792 GB/s: **121 tok/s at 100% MBU, ~97 at a
  realistic 80%**. A quoted "180–200 TPS" is therefore **1.56× the hard
  ceiling** — true, but only via MTP, speculation or concurrency, which is a
  materially different claim from what the bare number implies. The check is
  one division and it tells you *which mechanism* you are being quoted.
  Corollary for the same box: **prefill and decode contend for one GPU**, so
  sustained output is `1/(1/decode + fresh_ratio/prefill)`, not the decode rate.
  With prefix caching, `fresh_ratio = (1 − hit_rate) × billed_ratio` — the local
  mirror of the API's cache reads. On a 5090 that turned 190 tok/s into 123–167
  depending on input intensity. (`luna-onprem-tco/hourly.py`, `ERRORS.md` #5–6)

- **Prompt caching has a break-even hit rate, and below it caching costs more
  than re-sending.** Providers that price cache *writes* above uncached input
  make this non-obvious. Luna: input $0.20/M, cached read $0.02/M, cache write
  **$0.25/M** (1.25×). Effective price is `h·0.02 + (1−h)·0.25`, which crosses
  plain input at **h = (0.25 − 0.20)/(0.25 − 0.02) = 21.7%**. Any workload with
  a lower reuse rate — one-shot bulk generation, high-cardinality prompts —
  should have caching *off*. Compute the crossing from the provider's own three
  numbers rather than assuming caching is free money; the general form is
  `h* = (write − input)/(write − read)`.
  (`luna-onprem-tco/params.json:api_prices`, `hourly.py::cache_breakeven_hit_rate`)

- **Rack-scale MoE inference benchmarks do not transfer to single nodes —
  decode is off by ~6×, prefill by almost nothing.** Measured on DeepSeek V4
  Pro (1.6 T, 49 B active): a GB200 NVL72 rack does **6,644 tok/s/GPU** decode
  where an 8×B200 node does **976** at the same interactivity, because MoE
  decode is all-to-all bound and scales with NVLink-domain size. In energy
  terms that is **$0.014 vs $0.083 per million output tokens** on identical
  GPUs at the same electricity price. Prefill, being compute-bound, is
  effectively flat between them (**$0.0035 vs $0.0030/M** — the small node is
  *better*, on PUE alone). So: **quote rack numbers for rack deployments only;
  a single node is a fine prefill engine and a poor decode engine**, and anyone
  sizing on-prem inference from published rack benchmarks will overestimate
  decode economics by most of a decimal order.
  (`luna-onprem-tco/params.json:hardware`, `RESULTS.md`)
