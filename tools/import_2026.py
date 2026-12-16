#!/usr/bin/env python3
"""Split the 2026 repo's METHODS.md and ANCHORS.md into one file per lesson under lessons/2026/.

  python3 tools/import_2026.py <path-to-oaustegard/experiments-checkout> [--out lessons/2026]

Mechanical and lossless: every unit's text is copied verbatim as the lesson body. A unit is
a top-level bullet under an H2 of METHODS.md, or a whole H3 block (its bullets included), or
the prose of an H2 that precedes its first bullet or H3; every row of an ANCHORS.md table is
an anchor. The three METHODS.md sections about the file itself and the 2026 `_lib/` are
skipped. Front matter records the kind (from the section), the title, the source experiment
when the text names one, and the file, section and line it came from.

The output is frozen: lessons/2026/ is never edited, and a correction is a new lesson whose
`supersedes` names the old one.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

SKIP_H2 = ("Why this is one file", "Adding to it", "Shared code")
KIND_BY_H2 = [("Negative results", "negative"), ("gotchas", "gotcha"), ("hygiene", "gotcha"),
              ("Cross-cutting", "method"), ("Portable code", "method")]


def toml_str(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)


def slugify(text: str, n: int = 7) -> str:
    text = re.sub(r"[`*_\[\]()]", "", text.lower())
    words = re.findall(r"[a-z0-9]+", text)
    stop = {"a", "an", "the", "of", "to", "and", "or", "is", "it", "in", "on", "for", "with", "its", "be", "by", "as"}
    keep = [w for w in words if w not in stop][:n] or words[:n] or ["untitled"]
    return "-".join(keep)[:60].strip("-")


def lead(text: str) -> str:
    """The unit's title: the bold lead of a bullet, the heading of an H3, else its first sentence."""
    m = re.match(r"\s*-\s+\*\*(.+?)\*\*", text, re.S)
    if m:
        return " ".join(m.group(1).split()).rstrip(".")
    m = re.match(r"#+\s+(.+)", text)
    if m:
        return m.group(1).strip()
    first = " ".join(text.strip().split())
    return re.split(r"(?<=[.!?])\s", first, maxsplit=1)[0][:160]


def source_of(text: str, title: str, dirs: set[str]) -> str | None:
    """The 2026 experiment the unit names: one in the title's parentheses, else the last one cited."""
    for m in re.finditer(r"\(([^()]*)\)\s*$", title):
        for tok in re.findall(r"[a-z0-9][a-z0-9-]+", m.group(1)):
            if tok in dirs:
                return tok
    hits = [tok for tok in re.findall(r"`?([a-z0-9][a-z0-9-]{2,})[/`]", text) if tok in dirs]
    if hits:
        return hits[-1]
    hits = [tok for tok in re.findall(r"[a-z0-9][a-z0-9-]{2,}", text) if tok in dirs and "-" in tok]
    return hits[-1] if hits else None


def kind_of(h2: str) -> str:
    for needle, kind in KIND_BY_H2:
        if needle.lower() in h2.lower():
            return kind
    return "method"


def methods_units(text: str):
    """Yield (h2, line_no, unit_text) for METHODS.md."""
    lines = text.splitlines()
    h2, cur, cur_line, mode = "", [], 0, None

    def flush():
        body = "\n".join(cur).strip("\n")
        if h2 and body.strip() and not any(h2.startswith(s) for s in SKIP_H2):
            return (h2, cur_line, body)
        return None

    out = []
    for i, line in enumerate(lines, 1):
        if line.startswith("## "):
            if (u := flush()):
                out.append(u)
            h2, cur, cur_line, mode = line[3:].strip(), [], i + 1, "prose"
            continue
        if line.startswith("### "):
            if (u := flush()):
                out.append(u)
            cur, cur_line, mode = [line], i, "h3"
            continue
        if mode != "h3" and line.startswith("- "):
            if (u := flush()):
                out.append(u)
            cur, cur_line, mode = [line], i, "bullet"
            continue
        if mode == "bullet" and line and not line.startswith(" "):
            if (u := flush()):
                out.append(u)
            cur, cur_line, mode = [line], i, "prose"
            continue
        if not cur and not line.strip():
            cur_line = i + 1
            continue
        cur.append(line)
    if (u := flush()):
        out.append(u)
    return out


def cells(row: str) -> list[str]:
    row = row.strip().strip("|")
    return [c.strip() for c in re.split(r"(?<!\\)\|", row)]


def anchors_units(text: str):
    """Yield (h2, line_no, fields, body) for ANCHORS.md: table rows as anchors, prose as one unit per H2."""
    lines = text.splitlines()
    h2, header, prose, prose_line = "", None, [], 1
    out = []
    for i, line in enumerate(lines, 1):
        if line.startswith("## "):
            if "".join(prose).strip():
                out.append((h2 or "Conventions", prose_line, None, "\n".join(prose).strip()))
            h2, header, prose, prose_line = line[3:].strip(), None, [], i + 1
            continue
        if line.startswith("|"):
            c = cells(line)
            if header is None:
                header = [re.sub(r"[*]", "", h).split("—")[0].strip().lower() for h in c]
            elif not set(line.replace("|", "").strip()) <= set("-: "):
                out.append((h2, i, dict(zip(header, c)), line))
            continue
        header = None if not line.strip() else header
        if not prose and not line.strip():
            prose_line = i + 1
            continue
        if line.strip() == "---":
            continue
        prose.append(line)
    if "".join(prose).strip():
        out.append((h2 or "Conventions", prose_line, None, "\n".join(prose).strip()))
    return out


def plain(md: str) -> str:
    md = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", md)
    return " ".join(re.sub(r"[*`]", "", md).split())


def experiments_index(readme: str) -> list[dict]:
    """Rows of the 2026 README index: | [`dir/`](...) | started | status | results | origin |. Prose cells may
    hold pipes, so the outcome is everything between the date and the last two cells."""
    rows = []
    for line in readme.splitlines():
        m = re.match(r"^\| \[`([^`/]+)/?`\]", line)
        if not m:
            continue
        c = cells(line)
        rows.append({"dir": m.group(1), "started": c[1] if len(c) > 1 else "",
                     "outcome": plain(" | ".join(c[2:-2])) if len(c) > 4 else plain(" | ".join(c[2:])),
                     "origin": plain(c[-1]) if len(c) > 4 else ""})
    return rows


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("src", help="checkout of oaustegard/experiments")
    ap.add_argument("--out", default=str(Path(__file__).resolve().parents[1] / "lessons" / "2026"))
    a = ap.parse_args(argv)
    src, out = Path(a.src), Path(a.out)
    sha = subprocess.run(["git", "-C", str(src), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    tree = subprocess.run(["git", "-C", str(src), "ls-tree", "-d", "--name-only", "HEAD"], capture_output=True, text=True)
    dirs = {d for d in tree.stdout.split() if not d.startswith((".", "_"))}
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    used: dict[str, int] = {}

    def write(source, title, kind, file, section, line, body, extra=None):
        base = f"{source or 'general'}--{slugify(re.sub(r'[(][^()]*[)]$', '', title))}"
        used[base] = used.get(base, 0) + 1
        lid = base if used[base] == 1 else f"{base}-{used[base]}"
        fm = [f"id = {toml_str(lid)}", f"kind = {toml_str(kind)}", f"title = {toml_str(title)}",
              f"source = {toml_str('2026:' + source if source else '2026')}",
              f"origin = {toml_str(f'oaustegard/experiments@{sha[:12]}:{file}:{line}')}",
              f"section = {toml_str(section)}", "tags = []", "supersedes = []"]
        for k, v in (extra or {}).items():
            fm.append(f"{k} = {toml_str(v)}")
        (out / f"{lid}.md").write_text("+++\n" + "\n".join(fm) + "\n+++\n" + body.rstrip() + "\n", encoding="utf-8")

    n_methods = n_anchors = 0
    for h2, line, body in methods_units((src / "METHODS.md").read_text(encoding="utf-8")):
        t = lead(body)
        write(source_of(body, t, dirs), t, kind_of(h2), "METHODS.md", h2, line, body)
        n_methods += 1
    for h2, line, row, body in anchors_units((src / "ANCHORS.md").read_text(encoding="utf-8")):
        if row is None:
            write(None, f"ANCHORS.md: {h2}", "method", "ANCHORS.md", h2, line, body)
            n_anchors += 1
            continue
        name = re.sub(r"[*`]", "", row.get("anchor", "")).strip()
        value = row.get("value") or row.get("statement") or row.get("how it is made") or ""
        extra = {"value": value or "not recorded in 2026 ANCHORS.md",
                 "citation": row.get("source") or f"2026 ANCHORS.md, {h2}",
                 "covered_range": row.get("covered range") or "not recorded (2026 ANCHORS.md had no column for it)",
                 "gap": row.get("gap") or "not recorded (2026 ANCHORS.md had no column for it)"}
        fields = "\n".join(f"- **{k}**: {v}" for k, v in row.items() if v)
        write(source_of(row.get("used in", "") + " " + body, name, dirs), name, "anchor", "ANCHORS.md", h2, line,
              fields, extra)
        n_anchors += 1
    exps = experiments_index((src / "README.md").read_text(encoding="utf-8"))
    (out / "experiments.json").write_text(json.dumps({"_doc": "The 2026 README index, one row per experiment, for "
                                                      "tools/prior.py. Source: oaustegard/experiments@" + sha[:12],
                                                      "experiments": exps}, ensure_ascii=False, indent=1) + "\n")
    print(f"import_2026: {n_methods} units from METHODS.md, {n_anchors} from ANCHORS.md, {len(exps)} index rows "
          f"-> {out} (source {sha[:12]})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
