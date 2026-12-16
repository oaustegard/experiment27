+++
id = "downskill-shots--8-property-suite-that-finds-nothing-first"
kind = "method"
title = "8. A property suite that finds nothing is first a coverage question; plant a bug to find out"
source = "2026:downskill-shots"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:556"
section = "Cross-cutting principles"
tags = []
supersedes = []
+++
### 8. A property suite that finds nothing is first a coverage question; plant a bug to find out

Before reading a quiet run as "correct", plant a plausible defect (drop a file
from a walk, skip a normalisation step, omit a cache invalidation) and check that
the suite goes red, then revert. Also count what the generator actually produced:
use small key and name pools so operations collide, and record events (k < N,
documents with nonzero scores, overwrites) with Hypothesis `event()` and
`--hypothesis-show-statistics`. In `bm25-proptest`, a 4-name pool with an
8-word vocabulary reached a stale cache in 4 steps; both planted mutants were
caught on the first example. The suite also rejected a plausible first fix
(returning `[]` for an empty vocabulary) that a hand-written regression accepted.
Hash file *content*, not `(size, mtime)`, for a cache key over files: a
same-size edit within one coarse mtime tick keeps the key unchanged.
(`bm25-proptest/RESULTS.md`)

**Use when:** testing a cache, index or other derived state with Hypothesis
`RuleBasedStateMachine` or proptest.

---

- **A prompt comparison run zero-shot can be decided by output *shape* rather
  than by the framing you meant to test — anchor the output slot in every
  condition before reading the result.** `nl2sh-instantiate` asked Gemma 3 270M
  to substitute literals into a documented example instead of generating a
  command freely, and the substitution prompt lost 0.146 to 0.500 on routing.
  It was not losing at substitution: on **0.774 of rows** it answered in the
  shape of the source lines it had just been shown — `- go — Go to my home
  directory`, bullet and em-dash included — which the scorer reads as the
  utility `-`. Appending a bare `Command:` cue to *both* conditions separates
  the two questions. One epoch of fine-tuning erases the imitation completely
  (0.774 -> 0.000), which is the same shape as `nl2sh-retrieval`'s 0.026 ->
  0.706 and `monad-bsky`'s 0.000 -> 0.481: **a zero-shot format failure in a
  small instruct model is weak evidence about the task and strong evidence
  about the output slot.** (`nl2sh-instantiate/prompts.py`, `score.py`)
- **When two arms tie on your headline metric, check whether they separate on
  the failure mode — the tie may be the less interesting half of the result.**
  Fine-tuned under either prompt, the two arms route identically (23 wins to
  20, p = 0.76). They separate on degeneracy: token-repeat loops fall
  **0.183 -> 0.049** and *usable* — routes correctly **and** is not a loop —
  goes 31 to 16, p = 0.040. `nl2sh-selfhist/MODELS.md` had named degeneracy the
  real ceiling after `repetition_penalty=1.3` bought a comparable reduction at
  a cost of 0.118 routing; the prompt change buys it for free. Report the
  garbage rate as its own column, always. (`nl2sh-instantiate/RESULTS.md`)

- **Certify a coding-benchmark grader in both directions before spending agent
  tokens: reference solution must PASS, untouched stub must FAIL.** On the first
  pilot draw this rejected `go/markdown` (a refactoring exercise whose stub
  already passes, so it carries no signal) and caught two grader bugs that both
  inflate scores. A shared `CARGO_TARGET_DIR` across graded trees let a
  `todo!()` stub reuse the gold arm's compiled test binary and report
  `23 passed`; and `cargo test` without `-- --include-ignored` scores any
  Exercism Rust stub green at `1 passed; 11 ignored`. Both fail silently in the
  direction that flatters the weakest arm, which is the arm an ablation rests
  on. The check costs one compile per task and no model calls.
  (`harness-bench/harness/certify.py`, `ERRORS.md`)

- **Aider Polyglot discriminates where authored task banks do not.** Two
  experiments here went vacuous because the cheap arm never failed —
  `orchestrated-coding-pareto` (haiku-solo 14/14 = opus-solo 14/14) and the
  PR #76 stage-1 pilot (sonnet-low 14/14). On 12 Aider Polyglot exercises, Haiku
  4.5 writing one file with no test access scores **3/12**. Aider selected those
  225 exercises from the Exercism tracks because the models of the day failed
  them, and selection for difficulty is doing something authoring for difficulty
  did not. Reach for it before writing a task bank by hand.
  (`harness-bench/RESULTS.md`)

- **Most of what a test-execution loop buys on single-file tasks is not
  reasoning.** Same model, same first attempt: handing back the test output once
  takes 3/12 to 8/12, and letting the agent run the suite itself takes it to
  11/12 (paired, 8 recovered, 0 regressed, exact McNemar p = 0.0078). Four of the
  first five recoveries were an unused Go import that would not compile, line
  capitalisation, a sign parsed in the wrong order, and a `reset()` that did not
  reseed — each stated verbatim by one build or one run. Budget an arm that gets
  to see its own failures before concluding anything about model capability from
  a one-shot score. (`harness-bench/RESULTS.md`)

- **Before believing a combinatorial decoder buys anything, measure the score
  matrix's rank-1 energy.** If `M[i,j] = a_i * b_j` with `b` monotone in
  position, the maximum-weight assignment is exactly `argsort(-a)` by the
  rearrangement inequality, so the solver is a fixed-cost identity on a sort —
  confirmed 500/500 on synthetic rank-1 draws. `spd-hungarian-decoder` found
  arXiv:2609.01807's learned matrix at 0.809 of its Frobenius energy in one
  singular value (0.960 for a head with no cross-item path), and sorting one
  column of it matched the Hungarian solve to +0.0008 [-0.0028, +0.0044] NDCG@10
  across three seeds and four Sinkhorn temperatures. One `np.linalg.svd` per
  matrix, and it predicts the metric result before the metric is computed.
  (`spd-hungarian-decoder/decoders.py:rank1_energy`)

- **When a paper names one alternative to its mechanism, the ablation it is
  missing is the cheap one it did not name.** arXiv:2609.01807 argues its
  Hungarian decoder against row-argmax-with-repair and beats it (+0.0076
  [+0.0039, +0.0113] NDCG@10, reproduced). Sorting a single column of the same
  matrix, which the paper never tries, ties the solver. Both readings are true
  and only one is in the paper. Write the comparator list from what a
  practitioner would actually reach for, not from the alternatives the target
  chose to argue against. (`spd-hungarian-decoder/RESULTS.md`)

- **Headline the hyperparameter-free baseline.** In `spd-hungarian-decoder` the
  softmax-expected-position decoder beat the Hungarian by +0.0042 [+0.0013,
  +0.0070] NDCG@10 at one temperature and lost to it at others; sweeping its
  decode temperature from 0.05 to 10 crossed zero twice. The column-0 sort,
  which has no hyperparameter, tied the solver at every training temperature.
  A baseline with a knob can be tuned into or out of a result, so the claim
  that survives review is the one made by the baseline with no knob.
  (`spd-hungarian-decoder/adversarial.py`)

- **Ablate a few-shot prompt three ways, not two: with examples, rules only, and
  bare.** Stripping the examples from a distilled Haiku 5.5 prompt and keeping its
  rules scored 15/24 on judgment items, below the bare prompt with no rules at all
  (20/24) and the prompt as shipped (22/24); rule-determined items were 40/40 either
  way. Rules written next to examples get read literally once the examples are
  gone. A with/without comparison credits the examples with work that is really
  undoing their own rules. Split the test items into rule-determined and
  example-settled before reading any score. (`downskill-shots/RESULTS.md`)

- **A fact list in the prompt is a content filter, in both directions; test the
  step it belongs to by removing it.** A "list the source's facts first" step was
  credited with keeping Haiku 5.5 from inventing in rewrites; with the step hidden,
  visible, supplied or absent, 0 of 64 rewrites invented anything, so the step was
  doing nothing there. What it did change was content: a list the model writes
  itself counts the source's self-description as fact and the rewrite repeats it
  (8/8), while a list supplied in the prompt is followed so closely that a fact it
  omitted dropped out of 2 of 8 rewrites. Before keeping a process step, run the arm
  without it; before supplying a list, check it against the source.
  (`downskill-shots/RESULTS.md`, round 3)
