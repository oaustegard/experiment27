#!/usr/bin/env python3
"""Start an experiment: create YYYY-MM/<id>/ with exp.toml and a README.md skeleton, and stage both.

  python3 tools/new.py <id> --kind study --title "..." --question "..." --origin "Oskar, 2027-01-14: '...'" \\
      (--prior ID_OR_REF [...] | --prior-none "4 searches, nothing: <queries>") \\
      [--series NAME] [--follows ID [...]] [--tags a b] [--date YYYY-MM-DD]

Run `python3 tools/prior.py "<what you are about to do>"` first: `--prior` lists what
you read, `--prior-none` the searches that found nothing. Then commit the two files and
push with tools/push.sh at once; the first commit claims the id.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from exp import ID_MAX, ID_RE, KINDS, ROOT, experiment_ids, git  # noqa: E402

STUDY = """# {title}

{question}

## Answer

Not answered yet. Rewrite this section every time a round changes the answer:
the answer as it stands, the two or three numbers that carry it, and what would change it.

## Findings

1. (none yet; one finding per item, ordered by weight, each citing its round or artefact)

## Method

Fixture, arms, metrics, controls. Written once; per-round changes go in the Log.

## Log

### Round 1 ({today})

What was asked, what ran, the table, predictions against measurements.
"""

BUILD = """# {title}

{question}

## What it is

## How it works

## Log

### {today}

"""


def toml_str(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)  # a JSON string is a valid TOML basic string


def toml_list(xs) -> str:
    return "[" + ", ".join(toml_str(x) for x in xs) + "]"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("id")
    ap.add_argument("--kind", choices=KINDS, required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--question", required=True)
    ap.add_argument("--origin", required=True)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--prior", nargs="+")
    g.add_argument("--prior-none")
    ap.add_argument("--series")
    ap.add_argument("--follows", nargs="+", default=[])
    ap.add_argument("--tags", nargs="+", default=[])
    ap.add_argument("--date", default=date.today().isoformat())
    a = ap.parse_args(argv)

    if not ID_RE.match(a.id) or len(a.id) > ID_MAX:
        sys.exit(f"new: id must be kebab-case a-z0-9, at most {ID_MAX} characters")
    git("fetch", "-q", "origin", "main")
    taken = set(experiment_ids())
    taken |= {l.split("/")[1] for l in (git("ls-tree", "-r", "-d", "--name-only", "origin/main") or "").split()
              if l.count("/") == 1 and l[:4].isdigit()}
    if a.id in taken:
        sys.exit(f"new: id {a.id!r} is taken; pick another (ids are unique across all months)")
    started = date.fromisoformat(a.date)
    rel = f"{started:%Y-%m}/{a.id}"
    d = ROOT / rel
    if (git("config", "core.sparseCheckout") or "").strip() == "true":
        subprocess.run(["git", "sparse-checkout", "add", rel], cwd=ROOT, check=True)
    d.mkdir(parents=True)
    lines = [
        f"id = {toml_str(a.id)}",
        f"title = {toml_str(a.title)}",
        f"question = {toml_str(a.question)}",
        f"kind = {toml_str(a.kind)}",
        'status = "running"',
        f"started = {started.isoformat()}",
        f"origin = {toml_str(a.origin)}",
    ]
    if a.series:
        lines.append(f"series = {toml_str(a.series)}")
    if a.follows:
        lines.append(f"follows = {toml_list(a.follows)}")
    lines.append(f"tags = {toml_list(a.tags)}")
    lines.append(f"prior = {toml_list(a.prior)}" if a.prior else f"prior_none = {toml_str(a.prior_none)}")
    lines += ["", "# Set when done: answer (<= 240 chars), lessons = [...] or no_lessons = \"why\", cost_usd.",
              "# A page: [[pages]] with path (under web/), title, blurb, added; or path + unlisted = \"why\"."]
    (d / "exp.toml").write_text("\n".join(lines) + "\n", encoding="utf-8")
    tpl = STUDY if a.kind in ("study", "replication") else BUILD
    (d / "README.md").write_text(tpl.format(title=a.title, question=a.question, today=started.isoformat()),
                                 encoding="utf-8")
    subprocess.run(["git", "add", "--", rel], cwd=ROOT, check=True)
    print(f"new: {rel}/ staged. Commit it now and push with tools/push.sh: that claims the id.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
