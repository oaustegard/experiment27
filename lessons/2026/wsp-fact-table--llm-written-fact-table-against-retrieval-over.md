+++
id = "wsp-fact-table--llm-written-fact-table-against-retrieval-over"
kind = "method"
title = "An LLM-written fact table against retrieval over its own text (wsp-fact-table)"
source = "2026:wsp-fact-table"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:6567"
section = "Not done"
tags = []
supersedes = []
+++
### An LLM-written fact table against retrieval over its own text (wsp-fact-table)

- **Before reading "structure X beats retrieval" as a claim about structure, rerun it with a dense retriever.** Ok & Lee
  (arXiv 2611.22055) show an LLM-designed lookup over an LLM-written fact table beating BM25 over the same text by 5.9
  points on ARC (54.4% vs 48.6%, reproduced per question). Float cosine with jina-v5-nano over the same lines scores
  59.3%, and a 23M-parameter embedder (leaf-mt) ties the table. The table uses no pretrained weights and the
  embedders do, so this does not touch the paper's training-free claim; it says the lookup did no more than a dense
  index of the same lines. (`wsp-fact-table/RESULTS.md`, findings 1-4)
- **remax_kb's fused scores cannot rank anything across queries.** Reciprocal-rank fusion and the min-max weighted
  fusion are normalized inside one query, so the top hit of every query scores about the same. To compare the best hit
  of several queries (answer options, candidate labels, a confidence threshold), keep the two legs' raw scores and
  fuse them with constants fixed across queries, for example each leg z-scored by its top-1 distribution on held-out
  queries. (`wsp-fact-table/arm1.py`)
- **remax_kb's lexical leg is 7 points below a task-shaped BM25 on short-fact question answering.** `bm25s` with no
  stemming, stopwords kept and no rule that the line share a word with both the question and the option scored 41.5%
  where the paper repo's stemmed BM25 scored 48.6%, and fusing it at equal weight pulled float cosine from 59.3% to
  57.1%. The validation-tuned dense weight was 0.7 to 0.8 on every text. Check the lexical leg alone before fusing at
  0.5. (`wsp-fact-table/RESULTS.md`, finding 5)
- **Rewriting a corpus as self-contained facts helped a small embedder and tied with a larger one.** On
  FictionalQA (300 documents, 1,500 four-option questions) a table Opus compiled from the documents beat the documents'
  own sentences by 7.7 points under leaf-mt fusion and by 0.9 (CI -0.8 to +2.6) under jina-v5-nano, at 4.8x fewer
  characters, for $3.74. A 0.6B reader scored 94.8% from either. Against remax_kb's default 500-character chunks the
  compiled file led by 4.1 with jina. Two embedders and one dataset whose 15 documents per event repeat each other. Agrees with the earlier entry on rewriting the shell-documentation
  corpus, and adds the dependence on the embedder. (`wsp-fact-table/RESULTS.md`, findings 9-10)
- **Base checkpoints differ sharply in whether they can read context at all.** Scored by answer-letter logits with a
  plain prompt, Qwen3-0.6B-Base went from 32.8% to 94.8% on invented-event questions when the facts were in the
  prompt; SmolLM2-360M stayed at chance in every condition on two datasets. Eight irrelevant lines cost
  Qwen3.5-0.8B-Base 4.1 points on ARC and cost Qwen3-0.6B-Base nothing. Run a random-context control for each reader.
  (`wsp-fact-table/RESULTS.md`, findings 6-7)
- **A paper repo that sandboxes with bubblewrap still runs here: execute its runner in-process inside
  `scripts/jail.sh`.** `bwrap` is not installed in CCotw. The jail already gives no network and an unprivileged user,
  so importing the repo's `build.py`/`arch.py` and calling its encoder and accuracy function directly reproduced the
  stored numbers exactly. Have the gate save per-question scores so later arms can pair against it.
  (`wsp-fact-table/gate_table.py`)
- **Two numeric jobs on 4 vCPU stall each other unless one is single-threaded.** A numpy per-query loop next to an
  onnxruntime encoder made no visible progress in three minutes; with `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1` on the
  numpy job it ran at 460 queries a second beside the encoder. Separately, a `run_in_background` command is stopped at
  30 minutes unless `timeout` is passed (up to 7,200,000 ms), so checkpoint and pass it. (`wsp-fact-table/RESULTS.md`, log)
- **Qwen3.5 base checkpoints on a Kaggle T4:** `AutoModelForCausalLM` loads `Qwen/Qwen3.5-0.8B-Base` after
  `pip install -U transformers`, but without `flash-linear-attention` it falls back to a reference implementation
  that asked for 9 GB in one allocation at batch 16 on 400-token prompts. Batch 4 ran. A 285 KB script with its data
  embedded as base64 pushes and runs fine. (`wsp-fact-table/reader_job.py`)
