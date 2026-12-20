# experiment27: standards and structure

Draft 2026-12-16. Design by Fable (architectural consult) from a survey of the 2026 repo; amended by Muninn where marked **[amended]**. Open decisions for Oskar are at the end.

Checked against the 2026 clone: README.md 587 KB, METHODS.md 565 KB (806 bullets, about 4,500 lines), pages.json 85 entries. `ane-workloads` is ten timestamped `results/<run>/` dirs, one holding 5,883 files. `swarm-decomp` is vendored third-party source (lua, neatroff, neatcc) plus test suites. `paper-watch` is a scheduled job committing a review file per day. `pages.yml` carries a path line for one experiment.

The design rests on three decisions: every fact about an experiment lives in its own directory, no agent ever edits a shared file, and every rule ships as a check on day one.

## 1. Scope

An experiment is a bounded question or build with an end state. Anything another system calls, deploys or schedules is not one.

| Kind | Home | 2026 examples |
|---|---|---|
| Experiment (study, build, port, replication) | `experiment27` | sparseup-tag-probe, glow-garden-three |
| Deployed service or relay | own repo | modal-relay, gpu-bridge, session-relay, inkling-service |
| Scheduled job and its output | own repo (or `claude-workspace`) | paper-watch, repo-index CI |
| Library imported by another repo or site | own repo | `_lib/wgsl` (vendored into sites), `gpulease.py` |
| Helpers used by 2+ experiments, repo tooling | `experiment27/lib/`, `experiment27/tools/` | `pipeline.py`, `textnorm.py`, lints |
| Third-party source under test | not committed; `vendor.lock` (URL + commit) and a fetch script | swarm-decomp `src/` |

Root workflows are `check.yml` and `publish.yml` only. An experiment that needs its own workflow has become a product and moves out.

## 2. Layout and naming

```
experiment27/
  CLAUDE.md  README.md  LICENSE  .gitignore        # README is static, links the generated index
  tools/  lib/  .githooks/  .github/workflows/
  lessons/<exp-id>--<slug>.md                      # one lesson per file
  lessons/2026/*.md                                # frozen import
  2027-01/<exp-id>/                                # month the experiment started; never moved
```

- **Month buckets, globally unique slug.** Roughly 800 dirs a year would pass GitHub's 1,000-entry listing limit in a flat root. Buckets also keep cone-mode sparse clones small: `sparse-checkout set 2027-03/<id> lessons tools lib`.
- `exp-id` is kebab-case, at most 40 characters, unique across all months (checked). Page URLs use the id without the month.
- **Series are metadata** (`series`, `follows`), not directories. A new round in a later month is a new experiment that `follows` the old one.
- Root is an allowlist; any other root file fails the check.

Required skeleton:

| Path | Rule |
|---|---|
| `exp.toml` | first commit, `status = "running"`; this claims the id |
| `README.md` | the one writeup. `kind = study`: H2 `Answer` / `Findings` / `Method` / `Log`. Other kinds: `What it is` / `Try it` / `How it works` / `Log` |
| `results/` | small summarised JSON/CSV that the writeup cites with `@evidence` |
| `web/` | optional; page files and `og.jpg` (1200x630) |
| `artifacts.lock.json` | optional; pointers to R2 objects |

Fixed names replace the 2026 drift: `results/` (not `results.json`, `out/`, `outputs/`), `tests/`, no `run/` or `runs/` in git. `PLAN.md` and `ERRORS.md` stay optional.

## 3. Metadata: `exp.toml`

TOML, because `tomllib` is in the standard library.

```toml
id = "sparseup-tag-probe"          # must equal the directory name
title = "..."                      # <= 80 chars
question = "..."                   # one sentence
kind = "study"                     # study | build | port | replication
status = "running"                 # running | done | abandoned
started = 2027-01-14
origin = "Oskar, 2027-01-14: '...'" # or an issue URL
series = "sparseup"                # optional
follows = ["sparseup-v2"]          # ids, either year ("2026:<dir>")
tags = ["retrieval", "sparse"]     # from tools/tags.txt
prior = ["2026:phase-a-bridges", "gateway-concurrency"]   # lessons/experiments read before starting
prior_none = ""                    # or "4 searches, nothing: <queries>"
answer = "..."                     # <= 240 chars; required when done
lessons = ["sparseup-tag-probe--fold-leak"]   # or [] with no_lessons = "<why>"
cost_usd = 3.10
[[pages]]
path = "web/"; title = "..."; blurb = "..."; added = 2027-01-20
# or: unlisted = "bench harness"
```

`tools/build_index.py` reads every `exp.toml` and lesson and writes `INDEX.md` (newest first, one line each from `answer`), `index.json`, `series/<name>.md`, `LESSONS.md` (by tag), `pages.json` and `STALE.md` (`running` with no commit for 14 days). There is no hand-edited registry. Last-updated dates come from git.

**[amended]** Tags are free-form, not a controlled `tools/tags.txt`: that file would be the one shared hand-edited file left in the design. `check.py` warns (does not fail) when a new tag is within edit distance 2 of an existing one, and the monthly consolidation pass merges them.

## 4. Successor to METHODS.md and ANCHORS.md

One lesson per file in `lessons/`, with front matter:

```
---
id: gateway-concurrency
kind: gotcha            # method | gotcha | negative | anchor
applies_when: fanning out concurrent LLM calls through the CF gateway
tags: [llm-pipeline, concurrency]
source: 2027-02/te-bridges
supersedes: []
# kind = anchor also requires: value, citation, covered_range, gap
---
Claim, number, what to do instead. 150 words max.
```

- Files rather than one ledger, because the ledger was the second-hottest file (422 commits) and outgrew grep.
- Kept at the root rather than inside experiments, so one `sparse-checkout set lessons` gives `grep -ril` over everything.
- `applies_when` is written in the words of someone about to make the mistake; it is what the semantic index embeds.
- **The "never looked" failure becomes a checked field.** `tools/prior.py "<plain description>"` searches lessons and experiment answers for both years (lexical plus embeddings, built by CI). `exp.toml` must carry `prior` or `prior_none`.
- Anchors are lessons with `kind: anchor`; the covered-range and gap columns become required fields.
- 2026 METHODS.md and ANCHORS.md are split mechanically by script into `lessons/2026/`, read-only, with no rewriting.

## 5. Artifacts and data

| Rule | Limit |
|---|---|
| Any file | 256 KB |
| File under `web/` | 2 MB; larger assets load from R2 |
| Experiment dir | 200 files, 10 MB |
| Never in git | `.o .pyc .log .npz .onnx .safetensors .bin .pt .mp3 .wav .mp4` outside `web/`, `__pycache__/`, per-run dirs, model generations, vendored source |

Raw run output goes to R2 at `austegard-media/experiment27/<id>/<run>/` with `tools/artifacts.py put <dir>`, which writes `artifacts.lock.json` (key, sha256, bytes, date). `get` restores it. Git holds only the summaries the writeup cites. A root `.gitignore` covers the common junk; per-experiment ones are optional.

## 6. Concurrency

- **No shared hand-edited files.** A commit touches one experiment dir plus lesson files prefixed with that experiment's id. `tools/` and `lib/` change in separate commits.
- **[amended] Generated output is committed to `main` by CI, never by agents.** `publish.yml` regenerates `INDEX.md`, `index.json`, `LESSONS.md`, `series/`, `pages.json` and `STALE.md` and commits them with `[skip ci]`, retrying on a non-fast-forward. Agents never touch these paths (the scope check enforces it), so an agent's rebase over a bot commit cannot conflict. This keeps the listing on the repo landing page and readable in any sparse clone, and removes Fable's risk 2. oaustegard.github.io already runs this pattern for its listings. Fable proposed an orphan `index` branch instead; it avoids bot commits on `main`, at the cost of an invisible index that can go stale silently.
- One clone or worktree per agent. `tools/push.sh` is the only push path: fetch, rebase, run checks, push, retry up to five times. It refuses `reset` onto `origin/main` and force pushes (the 2026-11-20 incident).
- Lesson filenames carry the experiment id, so two agents cannot create the same file.

## 7. Enforcement from day one

`tools/check.py` is one entry point, run by `.githooks/pre-commit` (staged files), by `tools/push.sh`, and by `check.yml` on every push.

| Check | Fails when |
|---|---|
| layout | root file outside the allowlist; dir not `YYYY-MM/<id>`; duplicate id |
| meta | `exp.toml` missing or invalid; unknown tag; `done` without `answer`, `lessons`/`no_lessons`, or `prior`/`prior_none` |
| writeup | README missing, or a `RESULTS.md` beside it; README sections wrong for `kind`; Answer over 250 words or without a number (from `results_lint.py`) |
| evidence | `@evidence` dangling or mismatched (from `evidence.py`); required for `done` studies |
| size | any section 5 limit; banned extension; absolute `/home/...` path in code |
| pages | `web/*.html` with neither `[[pages]]` nor `unlisted`; missing `web/og.jpg`; a URL or link that names `web/` (it is served at `<id>/`) |
| vendor | a vendored webgpu-kit copy differs from its `webgpu-kit.lock.json`, holds other files, or is pinned to anything but a release tag; a jsDelivr webgpu-kit import not pinned to a tag or full sha |
| lessons | bad front matter; anchor without range and gap; over 150 words |
| scope | commit touches more than one experiment dir, or touches a generated path |

No PRs means CI cannot block a push. **[amended]** Two write paths bypass every local hook: Claude.ai sessions commit through the Muninn `github` tool (`commit_files`), and Oskar's Mac agent pushes with its own git. For them `check.yml` is the only gate, so it must be complete on its own, never a subset of pre-commit. When `main` is red, CI opens or updates one issue naming the commit and experiment, and `INDEX.md` marks that experiment as failing. The claude-workspace hub adds a PreToolUse guard that denies `git push` in this repo unless it goes through `tools/push.sh`.

## 8. Carry-over and linking

| 2026 item | 2027 |
|---|---|
| `results_lint.py`, `evidence.py` + tests | `tools/`, folded into `check.py` |
| `pages_site.py`, `og_cards.mjs` | `tools/site.py`, `tools/og.mjs`, reading `exp.toml` |
| `pipeline.py`, `textnorm.py`, `paths.py` | `lib/` |
| `_lib/wgsl`, `gpulease.py` | own repo, with gpu-bridge |
| `ANCHORS.md`'s 2026 rows | `lessons/2026/` as `kind: anchor`; range and gap columns map to the required fields |
| METHODS.md, ANCHORS.md | split into `lessons/2026/` |
| `repo-index/ask.py` | `tools/prior.py`, corpus is lessons and answers only |
| README index, pages.json, `og/`, experiments-atlas | not carried; generated |
| Experiment dirs | none moved; referenced as `2026:<dir>` |

Pages: experiment27 deploys its own Pages site at `experiment27.austegard.com/<id>/` and publishes `pages.json` in the 2026 schema. The 2026 `pages_site.py` merges that file as `url` entries (a type it already supports) on a daily schedule, so `austegard.com/experiments/` stays the single listing, the search crawler is unchanged and no 2026 URL moves. The 2026 repo gets a README banner and is otherwise frozen to maintenance of existing pages.

## 9. Day-one bootstrap, in order

1. `.gitignore`, `LICENSE`, `tools/tags.txt`
2. `tools/check.py` and `tools/tests/` (ports of the lint and evidence tests, one failing fixture per check)
3. `.githooks/pre-commit`, `tools/setup.sh` (sets `core.hooksPath`), `tools/push.sh`
4. `tools/new.py <id>` (scaffolds the dir, runs `sparse-checkout add`, commits the claim)
5. `tools/artifacts.py` (R2 put/get/lock)
6. `tools/build_index.py`, `tools/site.py`, `tools/og.mjs`
7. `.github/workflows/check.yml`, `publish.yml` (index branch and Pages)
8. `lib/` with its tests
9. `tools/import_2026.py`, then the `lessons/2026/` import commit
10. `tools/prior.py` and its index build step in `publish.yml`
11. `CLAUDE.md` (under 80 lines: clone command, `new.py`, `prior.py`, `push.sh`, the check table) and a static `README.md`
12. One real experiment end to end as the reference; then the 2026 listing merge and the hub guard

## Top three risks (Fable's; risk 2 is resolved by the amendment in section 6)

1. **No server-side gate.** A session that skips `setup.sh` and `push.sh` can land a violating commit; CI only reports it, and an oversized blob stays in history. Blobless clones limit the cost. I did not verify whether GitHub push rulesets (file size and extension limits) are available on this plan; if they are, enable them.
2. **The index is off `main`.** If `publish.yml` breaks, the index and `prior.py` corpus go stale silently, and visitors to the repo see no listing. It needs a staleness stamp in `INDEX.md` and a check in `push.sh` that warns when `origin/index` lags `main` by more than a day.
3. **`prior` and `lessons` can be filled in perfunctorily, and lessons can fragment** into hundreds of near-duplicates. The checks prove the fields exist, not that anyone read anything. It needs a monthly consolidation pass using `supersedes`, and a measured recall test for `prior.py` on the known 2026 rediscoveries before trusting it.

## Further amendments (Muninn)

- **Size limits are provisional.** Fable set 256 KB per file and 10 MB per experiment from file counts, not a blob-size distribution. Before day one, measure the 2026 distribution (`git cat-file --batch-check` on a full blobless fetch, or the GitHub tree API) and set limits at the 2026 p95 of *summary* files. An `exp.toml` `size_waiver = "<reason>"` lets one experiment exceed them, visibly; waivers are listed in `STALE.md`.
- **Yearly rollover is designed now, not in December 2027.** `experiment28` will face the same question this repo faces. The id form `2026:<dir>` already generalises to `<year>:<id>`; `prior.py` takes a list of repos to search; `lessons/<year>/` imports are frozen snapshots, so each year's repo carries the lessons of all prior years without editing them.
- **Push rulesets.** Probe whether GitHub push rulesets (max file size, blocked extensions) apply to a public user-owned repo before relying on CI alone. If they do, they are the only server-side gate available without PRs.
- **`prior.py` must earn its place.** Before the hub's CLAUDE.md tells sessions to trust it, measure recall on the 2026 documented rediscoveries (te-bridges ← phase-a-bridges; recall-per-byte ← remax#46), the same test `repo-index/ask.py` passed 5/5.

## Open decisions for Oskar

| Decision | Recommendation |
|---|---|
| Pages URL: `experiment27.austegard.com/<id>/` (own Pages site, merged into the `/experiments/` listing) or under `/experiments/` (cross-repo deploy) | `/experiment27/<id>/`: no cross-repo deploy, no 2026 URL moves |
| Visibility | public, as 2026: Pages and blog links need it |
| Month buckets `2027-MM/<id>/` or a flat root | buckets: 324 dirs in the 2026 repo's first 4.6 months (about 70 a month) puts a flat root past 800 by year end |
| Where shared WebGPU code (`_lib/wgsl`, `gpulease.py`) goes | a new `oaustegard/webgpu-kit` repo, alongside the gpu-bridge infra moving out |

## Build record (2026-12-16)

Steps 1 to 11 of the bootstrap list are built. Where the build differs from the design above:

| Item | As built |
|---|---|
| Size limits | 1 MiB per file (2 MiB under `web/`), 200 files and 10 MiB per experiment. 1 MiB is the p99 of 2,693 results files in 137 mid-size 2026 experiments; Fable's 256 KB would have failed 202 of them, most of them ordinary JSON summaries. The 31 files over 1 MiB were caches, videos and raw JSONL. |
| Lesson front matter | TOML between `+++` lines, parsed with the standard library's `tomllib`, like `exp.toml`. |
| `tools/tags.txt` | not created: tags are free-form. The near-duplicate tag warning is not built yet. |
| 2026 import | 629 lessons: 600 METHODS.md units (bullets inside an H3 block stay with that block, which is why the count is below Fable's 806 bullets) and 29 ANCHORS.md rows and sections. Every non-blank METHODS.md line outside the three skipped sections is in exactly one lesson. The 314 rows of the 2026 README index are in `lessons/2026/experiments.json`, so `prior.py` also finds 2026 experiments. |
| `prior.py` | BM25 only. On the five 2026 rediscovery cases, judged strictly, it finds 4/5 at rank 5 and 5/5 at rank 10 (`tools/tests/test_prior.py`). The miss is the ITQ case at rank 7, a vocabulary gap that the 2026 dense arm closed. Adding a dense arm is open. |
| Red `main` | `check.yml` opens or comments on one issue titled "main is red" and closes it on the next green run. INDEX.md does not mark failing experiments. |
| Page URLs | an experiment's `web/` is served at `experiment27.austegard.com/<id>/`; `site.py` reuses the 2026 listing template. |
| Pages | `publish.yml` deploys to the Cloudflare Pages project `experiment27` with the repo secrets `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID`. |
| Shared WebGPU code | `oaustegard/webgpu-kit` (v0.1.0, 2026-12-16), split from the 2026 `_lib/wgsl/` with its history. An experiment vendors a pinned release into `web/webgpu-kit/` with that repo's `vendor.py`; `check.py`'s ninth check, `vendor`, verifies the copy against its lock. `gpulease.py` stays in the 2026 repo. |

Open: step 12 (one real experiment end to end, merging `pages.json` into the 2026 listing at
austegard.com/experiments/, and the hub guard that denies a push bypassing `tools/push.sh`), the
push-ruleset probe, and the dense arm for `prior.py`.
