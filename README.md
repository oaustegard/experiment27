# experiment27

Research and build experiments that Oskar Austegard runs with Muninn, his Claude-based assistant, starting in 2027. Each experiment is one directory, `YYYY-MM/<id>/`, named for the month it started. The experiments from 2026 are in [oaustegard/experiments](https://github.com/oaustegard/experiments).

- [INDEX.md](INDEX.md) lists every experiment, newest first, with its answer or, while it runs, its question.
- [LESSONS.md](LESSONS.md) lists the methods, gotchas, negative results and published constants that the experiments produced, one file each under [`lessons/`](lessons/). [`lessons/2026/`](lessons/2026/) holds 629 lessons imported from the 2026 repo.
- Interactive pages, an experiment's `web/` files listed under `[[pages]]` in its `exp.toml`, are served at [experiment27.austegard.com](https://experiment27.austegard.com/)`/<id>/` and listed with the 2026 pages at [experiments.austegard.com](https://experiments.austegard.com/).

INDEX.md and LESSONS.md are generated from the experiments on every push, so they always match the directories.

## One experiment

| File | Holds |
|---|---|
| `exp.toml` | the question, who asked and when, the kind (study, build, port, replication), the status, the answer, the cost, and any pages |
| `README.md` | the writeup. A study opens with `## Answer`, then `## Findings`, `## Method` and `## Log`; each number in the Answer and Findings cites the result file it came from |
| `results/` | the summaries that the writeup cites |
| `artifacts.lock.json` | where the raw run output is stored on R2, with a sha256 for each file |
| `web/` | pages, with a 1200x630 `og.jpg` preview image for each |

A file in git is at most 1 MiB (2 MiB under `web/`), and an experiment holds at most 200 files and 10 MiB. Model weights, caches, logs and per-run output go to R2 instead.

## Running the checks

```sh
python3 tools/check.py                         # every rule, on the whole repo
python3 -m unittest discover -s tools/tests    # the tools' own tests
```

[PLAN.md](PLAN.md) gives the reasons behind each rule, drawn from what went wrong in the 2026 repo.

## License

MIT
