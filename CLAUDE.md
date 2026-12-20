# CLAUDE.md — oaustegard/experiment27

Experiments for 2027, one directory each at `YYYY-MM/<id>/`. Every rule here is a check in
`tools/check.py`; the pre-commit hook, `tools/push.sh` and CI all run it. PLAN.md says why each exists.

## Clone and set up

```sh
git clone --filter=blob:none --sparse https://github.com/oaustegard/experiment27
cd experiment27 && git sparse-checkout set tools lib lessons && sh tools/setup.sh
git sparse-checkout add 2027-03/<id>          # each experiment you touch
```

`setup.sh` points git at `.githooks/`. Commit as Oskar (`git -c user.email=oskar@austegard.com
-c user.name='Oskar Austegard' commit`), on `main`, no branches or PRs.

## Start an experiment

1. **Look first.** `python3 tools/prior.py "<what you are about to do, in plain words>"` ranks every
   lesson and experiment of 2026 and 2027. Also `python3 /home/user/claude-workspace/scripts/xr.py
   "<same>"` for the other repos, and two to four web searches (products, the technique's name,
   published eval sets). On the 2026 rediscovery cases prior.py finds 4/5 in its top 5 and 5/5 in
   its top 10, so read ten results, and try other words before concluding there is nothing.
2. `python3 tools/new.py <id> --kind study|build|port|replication --title ... --question ...
   --origin "Oskar, <date>: '<his words>'" (--prior <ids you read> | --prior-none "<the queries>")`.
   It refuses a taken id. Commit and `sh tools/push.sh` at once: the first push claims the id.

## While it runs

- **One commit, one experiment.** A commit touches one `YYYY-MM/<id>/` plus that experiment's
  lessons. `tools/`, `lib/` and root files change in commits of their own.
- **Push only with `sh tools/push.sh`.** It rebases, checks every commit and retries. Never
  `git reset` onto origin, never force: a soft reset in a shared checkout makes the next commit
  silently revert other sessions' work.
- **Raw output goes to R2.** `python3 tools/artifacts.py put <exp-dir> <dir> --run <name>` uploads it
  and writes `artifacts.lock.json`; `get` restores it. The bucket is public: nothing private goes
  there. Git takes the summaries the writeup cites: at most 1 MiB a file, 200 files and 10 MiB per
  experiment. Scratch goes in `<exp>/.work/` (gitignored; `lib.paths.work(__file__)`).
- **No absolute paths.** `lib.paths.experiment(id)`, `spoke(name)`, `Path(__file__)`.
- Code moves into `lib/` only when a second experiment needs it.
- **WebGPU kernels come from [oaustegard/webgpu-kit](https://github.com/oaustegard/webgpu-kit), vendored at a
  release tag.** With `<tag>` the latest on its releases page,
  `curl -sSfL https://raw.githubusercontent.com/oaustegard/webgpu-kit/<tag>/vendor.py | python3 - <exp>/web/webgpu-kit --version <tag>`
  copies the library into the page with `webgpu-kit.lock.json` (tag, commit, sha256 per file), and the page
  imports `./webgpu-kit/runtime.js` and `./webgpu-kit/kernels.js`. `tools/check.py` fails an edited copy, a
  stray file in it, or a lock that names no release: change kernels in webgpu-kit, release, vendor the new tag.
  webgpu-kit's README covers partial copies and CDN imports. Never import from `_lib/wgsl/` in
  oaustegard/experiments, the 2026 repo.
- Never edit INDEX.md, index.json, LESSONS.md, STALE.md, pages.json or series/: publish.yml
  generates them from every `exp.toml`.

## Finish

1. **Every experiment has a `README.md`, and it is the writeup.** There is no `RESULTS.md`: what the 2026
   repo put in RESULTS.md goes in the README, which is what GitHub shows when someone opens the folder.
   A study's README: `## Answer` (under 250 words, with its numbers, rewritten each round),
   `## Findings` (numbered, by weight), `## Method`, `## Log` (append-only, one H3 per round). For a
   build or port: `## What it is`, `## Try it` (if it has a page), `## How it works`, `## Log`.
   Put `<!-- @evidence[[results/x.json#key]] -->` after each number; `tools/check.py` compares the
   number with the file.
2. Have a fresh subagent read the writeup as a stranger would, fix what it reports, once more.
3. A lesson for anything that would change what a *different* experiment does:
   `lessons/<id>--<slug>.md`, TOML front matter between `+++` lines (`id`, `kind` =
   method|gotcha|negative|anchor, `applies_when` in the words of someone about to make the mistake,
   `tags`, `source = "YYYY-MM/<id>"`, `supersedes`), body under 150 words. An anchor also needs
   `value`, `citation`, `covered_range` and `gap`. `lessons/2026/` is frozen: correct it with a new
   lesson that `supersedes` the old id.
4. `exp.toml`: `status = "done"` (or `"abandoned"`, with the reason as the answer), `answer` (under
   240 characters), `lessons = [...]` or `no_lessons = "why"`, `cost_usd`.
5. A page: `[[pages]]` with `path` under `web/`, `title`, `blurb`, `added`; then
   `NODE_PATH=$(npm root -g) node tools/og.mjs <exp-dir>` for its preview image. A web page that is
   not for readers gets `[[pages]] path = "web/x.html"` and `unlisted = "why"`.
   **`web/` never appears in a URL.** publish.yml deploys the contents of `web/` as the experiment's
   path: `web/index.html` is `experiment27.austegard.com/<id>/` and `web/demo.html` is `<id>/demo.html`.
   Links in the README, the pages and anywhere else drop the `web/` segment.

## When CI is red

`check.yml` opens an issue titled "main is red" naming the failing commit; fix it in a new commit.
Commits made through the Muninn `github` tool skip the local hooks, so run `python3 tools/check.py
--exp <id>` before such a commit.
