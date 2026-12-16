#!/usr/bin/env python3
"""Has this been done, or hit, before? Run it before tools/new.py, with a plain description.

  python3 tools/prior.py "about to fan out concurrent LLM calls through a gateway"
  python3 tools/prior.py -n 15 --json "..."

Ranks, with BM25, every lesson (this repo's and lessons/<year>/), every experiment here
(title, question, answer) and every row of earlier years' indexes (lessons/<year>/experiments.json).
Put what you read in exp.toml `prior`; if nothing applies, put the queries in `prior_none`.

Grep stays useful once you know the word; this finds the prior when you don't. On the
2026 repo's five documented rediscovery cases, BM25 alone found 5/5 at rank 5 (2026
hybrid-code-index); tools/tests/test_prior.py checks the same five against this corpus.
It only sees this repo. For other repos run the hub's `scripts/xr.py`; for the world,
two to four web searches (products, the technique's name, published eval sets).
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from exp import ROOT, experiment_ids, lesson_files, load_meta, split_front_matter  # noqa: E402

STOP = set("""a an the of to and or is it in on for with its be by as at this that these those from into
about are was were will would should can could do does did i we you they my our your me us so if then than
any some what which who how when where why not no yes have has had just more most very also there here
""".split())
K1, B = 1.2, 0.75


def stem(w: str) -> str:
    for suf in ("ations", "ation", "ings", "ing", "ied", "ies", "ed", "es", "s"):
        if w.endswith(suf) and len(w) - len(suf) >= 4:
            return w[: -len(suf)] + ("y" if suf in ("ied", "ies") else "")
    return w


def tokens(text: str) -> list[str]:
    return [stem(w) for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP and len(w) > 1]


def corpus() -> list[dict]:
    docs = []
    for f in lesson_files():
        fm, body, err = split_front_matter(f.read_text(encoding="utf-8"))
        if err:
            continue
        title = fm.get("title") or fm.get("applies_when") or f.stem
        lead = " ".join(f"{fm.get(k, '')}" for k in ("title", "applies_when"))
        docs.append({"kind": f"lesson/{fm.get('kind', '?')}", "id": f.stem, "where": f.relative_to(ROOT).as_posix(),
                     "title": title, "text": f"{lead} {lead} {fm.get('source', '')} {body}"})
    for eid, paths in experiment_ids().items():
        m = load_meta(paths[0])
        if m.error:
            continue
        t = " ".join(str(m.get(k, "")) for k in ("title", "question", "answer", "series"))
        t += " " + " ".join(m.get("tags") or [])
        docs.append({"kind": f"experiment/{m.get('status')}", "id": eid, "where": f"{paths[0]}/", "title": m.get("title", eid),
                     "text": f"{eid.replace('-', ' ')} {t}"})
    for f in sorted((ROOT / "lessons").glob("*/experiments.json")):
        year = f.parent.name
        for e in json.loads(f.read_text(encoding="utf-8")).get("experiments", []):
            docs.append({"kind": f"experiment/{year}", "id": f"{year}:{e['dir']}",
                         "where": f"https://github.com/oaustegard/experiments/tree/main/{e['dir']}",
                         "title": e["outcome"][:120], "text": f"{e['dir'].replace('-', ' ')} {e['outcome']} {e['origin']}"})
    return docs


class BM25:
    def __init__(self, docs: list[dict]):
        self.docs = docs
        self.tf = [Counter(tokens(d["text"])) for d in docs]
        self.len = [sum(t.values()) for t in self.tf]
        self.avg = sum(self.len) / max(1, len(self.len))
        df = Counter(w for t in self.tf for w in t)
        n = len(docs)
        self.idf = {w: math.log(1 + (n - c + 0.5) / (c + 0.5)) for w, c in df.items()}

    def search(self, query: str, n: int = 8) -> list[tuple[float, dict]]:
        q = set(tokens(query))
        scored = []
        for i, tf in enumerate(self.tf):
            s = 0.0
            for w in q:
                f = tf.get(w)
                if f:
                    s += self.idf[w] * f * (K1 + 1) / (f + K1 * (1 - B + B * self.len[i] / self.avg))
            if s > 0:
                scored.append((s, self.docs[i]))
        scored.sort(key=lambda x: -x[0])
        return scored[:n]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("query", nargs="+")
    ap.add_argument("-n", type=int, default=8)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    hits = BM25(corpus()).search(" ".join(a.query), a.n)
    if a.json:
        print(json.dumps([{"score": round(s, 2), **{k: d[k] for k in ("kind", "id", "where", "title")}} for s, d in hits],
                         indent=1))
        return 0
    if not hits:
        print("prior: nothing matched. Try other words, then record the queries in prior_none.")
    for s, d in hits:
        print(f"{s:6.2f}  {d['kind']:<22} {d['id']}\n        {d['title'][:110]}\n        {d['where']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
