#!/usr/bin/env python3
"""Every rule of this repo, as one check. Run by .githooks/pre-commit, tools/push.sh and CI.

  python3 tools/check.py                    every experiment on disk, every lesson, the layout
  python3 tools/check.py --exp ID [ID ...]  those experiments (id or path), plus the layout
  python3 tools/check.py --staged           what the staged commit touches, plus its scope
  python3 tools/check.py --range A..B       what commits A..B touch, plus each commit's scope

Checks: layout, meta, writeup, evidence, size, pages, vendor, lessons, scope. Exit 1 on any
failure. Each failure prints as `FAIL <check> <path>: <reason>`; under GitHub Actions
it is also an ::error annotation.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import evidence  # noqa: E402
from pages import page_image  # noqa: E402
from exp import (ANCHOR_FIELDS, BUCKET_RE, ID_MAX, ID_RE, KINDS, LESSON_KINDS, ROOT, ROOT_ALLOWED,  # noqa: E402
                 STATUSES, Meta, as_date, classify, experiment_ids, git, lesson_files, lesson_ids, load_meta,
                 root_entries, split_front_matter)

# ---- limits (section 5 of PLAN.md; measured on the 2026 repo's results files, p99 = 1.1 MB) ----
MiB = 1024 * 1024
MAX_FILE = 1 * MiB
MAX_WEB_FILE = 2 * MiB
MAX_EXP_FILES = 200
MAX_EXP_BYTES = 10 * MiB
BANNED_EXT = {".o", ".a", ".so", ".dylib", ".pyc", ".npy", ".npz", ".pt", ".pth", ".ckpt", ".safetensors",
              ".onnx", ".gguf", ".bin", ".h5", ".pkl", ".pickle", ".log", ".zip", ".tar", ".tgz", ".7z"}
MEDIA_EXT = {".mp4", ".mov", ".webm", ".wav", ".mp3", ".flac", ".ogg", ".m4a", ".gz", ".br"}  # web/ only
BANNED_DIRS = {"__pycache__", "node_modules", ".venv", "venv", "run", "runs", ".ipynb_checkpoints"}
CODE_EXT = {".py", ".js", ".mjs", ".ts", ".sh", ".ipynb", ".toml"}
ABS_PATH = re.compile(r"/home/user/|/root/|/Users/[A-Za-z]|[A-Z]:\\Users\\")
TITLE_MAX, ANSWER_MAX, APPLIES_MAX, LESSON_WORDS = 80, 240, 200, 150
STUDY_H2 = ["Answer", "Findings", "Method", "Log"]
BUILD_H2 = ["What it is", "Try it", "How it works", "Log"]
ANSWER_MAX_WORDS = 250
# web/ is served at experiment27.austegard.com/<id>/, so a public URL never has a web/ segment.
SITE_WEB = re.compile(r"experiment27\.austegard\.com/(?:[\w.~-]+/)*web(?![\w.~-])")
ROOT_WEB = re.compile(r"""["'(]/(?:[\w.~-]+/)+web(?![\w.~-])""")  # a root-relative link, in a page's own files
QUOTES = "\"'("
URL_TEXT_EXT = {".md", ".html", ".htm", ".js", ".mjs", ".css", ".json", ".toml", ".py", ".txt", ".svg", ".webmanifest"}


class Report:
    def __init__(self):
        self.fails: list[tuple[str, str, str]] = []

    def fail(self, check: str, where: str, msg: str):
        self.fails.append((check, where, msg))

    def print(self) -> int:
        gha = os.environ.get("GITHUB_ACTIONS") == "true"
        for check, where, msg in self.fails:
            print(f"FAIL {check} {where}: {msg}")
            if gha:
                print(f"::error file={where},title={check}::{msg}")
        return 1 if self.fails else 0


# ---------------------------------------------------------------------- layout
def check_layout(r: Report):
    for name in sorted(root_entries()):
        if name not in ROOT_ALLOWED and not BUCKET_RE.match(name):
            r.fail("layout", name, "not allowed at the root; experiments go in YYYY-MM/<id>/, tools in tools/")
    for b in sorted(n for n in root_entries() if BUCKET_RE.match(n)):
        d = ROOT / b
        if d.is_dir():
            for f in d.iterdir():
                if f.is_file():
                    r.fail("layout", f"{b}/{f.name}", "a month bucket holds experiment directories only")
    for exp_id, paths in experiment_ids().items():
        if len(paths) > 1:
            r.fail("layout", paths[0], f"id {exp_id!r} is used more than once: {', '.join(paths)}")
        if not ID_RE.match(exp_id) or len(exp_id) > ID_MAX:
            r.fail("layout", paths[0], f"id must be kebab-case a-z0-9, at most {ID_MAX} characters")


# ------------------------------------------------------------------------ meta
def check_meta(r: Report, m: Meta, known: set[str]):
    w = f"{m.path}/exp.toml"
    if m.error:
        r.fail("meta", w, m.error)
        return
    def need(k, typ, msg=None):
        v = m.get(k)
        if v is None or (isinstance(v, str) and not v.strip()):
            r.fail("meta", w, msg or f"`{k}` is required")
            return None
        if typ and not isinstance(v, typ):
            r.fail("meta", w, f"`{k}` must be {typ.__name__ if isinstance(typ, type) else 'a list'}")
            return None
        return v
    if m.get("id") != m.id:
        r.fail("meta", w, f"`id` must equal the directory name {m.id!r}")
    title = need("title", str)
    if title and len(title) > TITLE_MAX:
        r.fail("meta", w, f"`title` is {len(title)} characters; limit {TITLE_MAX}")
    need("question", str)
    need("origin", str, "`origin` is required: who asked, when, in their words (or an issue URL)")
    kind, status = m.get("kind"), m.get("status")
    if kind not in KINDS:
        r.fail("meta", w, f"`kind` must be one of {', '.join(KINDS)}")
    if status not in STATUSES:
        r.fail("meta", w, f"`status` must be one of {', '.join(STATUSES)}")
    started = as_date(m.get("started"))
    if started is None:
        r.fail("meta", w, "`started` must be a date, YYYY-MM-DD")
    elif started.strftime("%Y-%m") != m.bucket:
        r.fail("meta", w, f"started {started} belongs in bucket {started:%Y-%m}/, not {m.bucket}/")
    for k in ("tags", "follows", "prior", "lessons"):
        v = m.get(k)
        if v is not None and not (isinstance(v, list) and all(isinstance(x, str) and x.strip() for x in v)):
            r.fail("meta", w, f"`{k}` must be a list of non-empty strings")
    for t in m.get("tags") or []:
        if not ID_RE.match(t):
            r.fail("meta", w, f"tag {t!r} must be kebab-case")
    for f in m.get("follows") or []:
        if not (re.fullmatch(r"20\d\d:[\w.-]+", f) or f in known):
            r.fail("meta", w, f"follows {f!r}: not an experiment here, and not `<year>:<dir>` for an earlier repo")
    if not (m.get("prior") or (isinstance(m.get("prior_none"), str) and m.get("prior_none").strip())):
        r.fail("meta", w, "set `prior` (what you read before starting) or `prior_none` (the searches that found nothing); "
                          "run tools/prior.py first")
    if status in ("done", "abandoned"):
        ans = need("answer", str, f"`answer` is required once status is {status} (for abandoned: why)")
        if ans and len(ans) > ANSWER_MAX:
            r.fail("meta", w, f"`answer` is {len(ans)} characters; limit {ANSWER_MAX}")
    if status == "done":
        if not (m.get("lessons") or (isinstance(m.get("no_lessons"), str) and m.get("no_lessons").strip())):
            r.fail("meta", w, "a done experiment sets `lessons` (lesson ids) or `no_lessons` (why none)")
    have = lesson_ids()
    for l in m.get("lessons") or []:
        if l not in have:
            r.fail("meta", w, f"lesson {l!r} has no file in lessons/")
    cost = m.get("cost_usd")
    if cost is not None and not isinstance(cost, (int, float)):
        r.fail("meta", w, "`cost_usd` must be a number")


# --------------------------------------------------------------------- writeup
def _h2(text: str) -> list[tuple[int, str]]:
    return [(mm.start(), mm.group(1).strip()) for mm in re.finditer(r"^## (.+)$", _uncode(text), re.M)]


def _uncode(text: str) -> str:
    """The text with fenced code blocks blanked (same length), so a `## ` inside code is not a heading."""
    return re.sub(r"^(```|~~~).*?^\1[^\n]*$", lambda mm: re.sub(r"[^\n]", " ", mm.group(0)), text, flags=re.M | re.S)


def _section(text: str, h2: list[tuple[int, str]], name: str) -> str | None:
    for i, (pos, n) in enumerate(h2):
        if n == name:
            return text[pos:h2[i + 1][0] if i + 1 < len(h2) else len(text)]
    return None


def writeup_errors(text: str, kind: str, status: str, listed_pages: bool) -> list[str]:
    first = next((l for l in text.splitlines() if l.strip()), "")
    errs = [] if first.startswith("# ") else ["the writeup opens with an H1 title"]
    if status == "running":
        return errs
    h2 = _h2(text)
    names = [n for _, n in h2]
    if status == "abandoned":
        if not names or names[0] != "Answer":
            errs.append("an abandoned experiment's first H2 is `Answer`: what was learned and why it stopped")
        if not names or names[-1] != "Log":
            errs.append("`Log` must be the last H2")
        return errs
    if kind in ("study", "replication"):
        for i, want in enumerate(STUDY_H2):
            if i >= len(names) or names[i] != want:
                errs.append(f"H2 #{i + 1} must be '{want}', found {names[i]!r}" if i < len(names)
                            else f"H2 #{i + 1} must be '{want}', found nothing")
        ans = _section(text, h2, "Answer")
        if ans is not None:
            ans = re.sub(r"<!--.*?-->", "", ans, flags=re.S)
            words = len(re.findall(r"\b\w+\b", ans))
            if words > ANSWER_MAX_WORDS:
                errs.append(f"Answer is {words} words; limit {ANSWER_MAX_WORDS}")
            if not re.search(r"\d", ans.split("\n", 1)[-1]):
                errs.append("Answer carries no number")
        fnd = _section(text, h2, "Findings")
        if fnd is not None:
            if not re.search(r"^\s*1\. ", fnd, re.M):
                errs.append("Findings is not a numbered list")
            if not re.search(r"\(Round|\(ERRORS|\(`|@evidence", fnd):
                errs.append("Findings cite no round, artefact or @evidence ref")
    else:
        want = [h for h in BUILD_H2 if h != "Try it" or listed_pages]
        idx = [names.index(h) if h in names else -1 for h in want]
        for h, i in zip(want, idx):
            if i < 0:
                errs.append(f"a {kind} writeup needs an H2 '{h}'")
        present = [i for i in idx if i >= 0]
        if present != sorted(present):
            errs.append(f"H2 order must be {' / '.join(want)}")
    if names and names[-1] != "Log":
        errs.append("`Log` must be the last H2; rounds go under it as H3")
    if re.search(r"^## Round", text, re.M):
        errs.append("a round is an H2; demote it under Log")
    return errs


def check_writeup(r: Report, m: Meta):
    f = ROOT / m.path / "README.md"
    if not f.is_file():
        r.fail("writeup", f"{m.path}/README.md", "every experiment has a README.md writeup")
        return
    for g in exp_files(m):
        if g.name.lower() == "results.md":
            r.fail("writeup", g.relative_to(ROOT).as_posix(),
                   "the writeup is README.md: put the answer and findings there, not in a RESULTS.md")
    listed = any(not p.get("unlisted") for p in m.get("pages") or [] if isinstance(p, dict))
    for e in writeup_errors(f.read_text(encoding="utf-8"), m.get("kind"), m.get("status"), listed):
        r.fail("writeup", f"{m.path}/README.md", e)


# -------------------------------------------------------------------- evidence
def check_evidence(r: Report, m: Meta):
    f = ROOT / m.path / "README.md"
    if not f.is_file():
        return
    refs = evidence.check_file(f)
    for ref in refs:
        if ref.status in evidence.FAILING:
            r.fail("evidence", f"{m.path}/README.md:{ref.line}", f"{ref.status}: {ref.target} — {ref.detail}")
    if m.get("status") == "done" and m.get("kind") in ("study", "replication") \
            and not any(ref.status == "resolved" for ref in refs):
        r.fail("evidence", f"{m.path}/README.md", "a done study cites at least one number with a resolved "
                                                   "<!-- @evidence[[results/x.json#key]] --> ref")


# ------------------------------------------------------------------------ size
def exp_files(m: Meta) -> list[Path]:
    """Files that are or would be committed: tracked plus untracked-not-ignored."""
    out = git("ls-files", "-co", "--exclude-standard", "--", m.path) or ""
    return [ROOT / l for l in out.splitlines() if l and (ROOT / l).is_file()]


def check_size(r: Report, m: Meta):
    files = exp_files(m)
    total = 0
    for f in files:
        rel = f.relative_to(ROOT).as_posix()
        inner = f.relative_to(ROOT / m.path).parts
        in_web = inner[0] == "web"
        size = f.stat().st_size
        total += size
        ext = f.suffix.lower()
        if set(inner[:-1]) & BANNED_DIRS:
            r.fail("size", rel, f"{(set(inner[:-1]) & BANNED_DIRS).pop()}/ is never committed")
        elif ext in BANNED_EXT:
            r.fail("size", rel, f"{ext} files are never committed; put run output on R2 with tools/artifacts.py")
        elif ext in MEDIA_EXT and not in_web:
            r.fail("size", rel, f"{ext} belongs on R2 (tools/artifacts.py), or under web/ if a page plays it")
        limit = MAX_WEB_FILE if in_web else MAX_FILE
        if size > limit:
            r.fail("size", rel, f"{size / MiB:.2f} MiB; limit {limit // MiB} MiB. Raw output goes to R2 "
                                "(tools/artifacts.py put); git keeps the summary the writeup cites")
        if ext in CODE_EXT and size < MAX_FILE:
            try:
                text = f.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                text = ""
            mm = ABS_PATH.search(text)
            if mm:
                line = text[:mm.start()].count("\n") + 1
                r.fail("size", f"{rel}:{line}", f"absolute path {mm.group(0)!r}: use Path(__file__) or lib.paths")
    waiver = m.get("size_waiver")
    if not (isinstance(waiver, str) and waiver.strip()):
        if len(files) > MAX_EXP_FILES:
            r.fail("size", m.path, f"{len(files)} files; limit {MAX_EXP_FILES} (or set `size_waiver` with a reason)")
        if total > MAX_EXP_BYTES:
            r.fail("size", m.path, f"{total / MiB:.1f} MiB; limit {MAX_EXP_BYTES // MiB} MiB "
                                   "(or set `size_waiver` with a reason)")


# ----------------------------------------------------------------------- pages
def check_pages(r: Report, m: Meta):
    w = f"{m.path}/exp.toml"
    pages = m.get("pages") or []
    if not isinstance(pages, list) or not all(isinstance(p, dict) for p in pages):
        r.fail("pages", w, "`pages` must be [[pages]] tables")
        return
    covered = []
    for p in pages:
        path = p.get("path")
        if not path:
            r.fail("pages", w, "every [[pages]] entry has a `path` under web/")
            continue
        if not path.startswith("web/") and path != "web":
            r.fail("pages", w, f"page path {path!r} must be under web/")
        target = ROOT / m.path / path
        if not target.exists():
            r.fail("pages", w, f"page path {path!r} does not exist")
            continue
        covered.append(target)
        if p.get("unlisted"):
            continue
        for k in ("title", "blurb"):
            if not (isinstance(p.get(k), str) and p.get(k).strip()):
                r.fail("pages", w, f"page {path!r} needs `{k}` (or `unlisted = \"<why>\"`)")
        if as_date(p.get("added")) is None:
            r.fail("pages", w, f"page {path!r} needs `added`, the date it first shipped")
        if target.is_dir() and not (target / "index.html").is_file():
            r.fail("pages", w, f"page directory {path!r} has no index.html")
        img = page_image(m, p)
        if not (ROOT / m.path / img).is_file():
            r.fail("pages", w, f"page {path!r} has no link-preview image at {img} "
                               f"(1200x630; node tools/og.mjs {m.path})")
    web = ROOT / m.path / "web"
    if web.is_dir():
        for html in sorted(web.rglob("*.htm*")):
            if any(part in BANNED_DIRS for part in html.relative_to(web).parts):
                continue
            if not any(html == c or c in html.parents for c in covered):
                r.fail("pages", html.relative_to(ROOT).as_posix(),
                       "no [[pages]] entry covers this page: list it, or add one with `unlisted = \"<why>\"`")
    check_web_urls(r, m)


def check_web_urls(r: Report, m: Meta):
    """web/ is deployed as the experiment's path, so no URL or link names it: <id>/x.html, not <id>/web/x.html."""
    for f in exp_files(m):
        if f.suffix.lower() not in URL_TEXT_EXT or f.stat().st_size >= MAX_WEB_FILE:
            continue
        try:
            text = f.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        inner = f.relative_to(ROOT / m.path).parts
        hit = SITE_WEB.search(text) or (ROOT_WEB.search(text) if inner[0] == "web" else None)
        if hit:
            line = text[:hit.start()].count("\n") + 1
            r.fail("pages", f"{f.relative_to(ROOT).as_posix()}:{line}",
                   f"{hit.group(0).lstrip(QUOTES)!r} names web/, which is served at "
                   f"experiment27.austegard.com/{m.id}/: drop the web/ segment")


# ---------------------------------------------------------------------- vendor
# Shared WebGPU kernels live in oaustegard/webgpu-kit. An experiment depends on a pinned release by vendoring
# it (that repo's vendor.py) into web/webgpu-kit/ with webgpu-kit.lock.json: tag, full sha, sha256 per file.
WEBGPU_KIT = "https://github.com/oaustegard/webgpu-kit"
VENDOR_LOCK = "webgpu-kit.lock.json"
RELEASE_TAG = re.compile(r"v\d+\.\d+\.\d+")
FULL_SHA = re.compile(r"[0-9a-f]{40}")
CDN_PIN = re.compile(r"cdn\.jsdelivr\.net/gh/oaustegard/webgpu-kit(@[^/\"'`\s]*)?")


def vendor_errors(d: Path) -> list[tuple[str, str]]:
    """(where, why) for a vendored webgpu-kit directory that does not match its lock."""
    lf, rel = d / VENDOR_LOCK, d.relative_to(ROOT).as_posix()
    try:
        lock = json.loads(lf.read_text(encoding="utf-8"))
        files = dict(lock["files"])
    except (ValueError, KeyError, TypeError) as e:
        return [(f"{rel}/{VENDOR_LOCK}", f"unreadable lock ({e})")]
    errs, v = [], lock.get("version")
    if lock.get("source") != WEBGPU_KIT:
        errs.append((f"{rel}/{VENDOR_LOCK}", f"source must be {WEBGPU_KIT}"))
    if not RELEASE_TAG.fullmatch(str(v)):
        errs.append((f"{rel}/{VENDOR_LOCK}", f"version {v!r} is not a release tag (vX.Y.Z)"))
    if not FULL_SHA.fullmatch(str(lock.get("commit"))):
        errs.append((f"{rel}/{VENDOR_LOCK}", "commit must be the full 40-character sha"))
    for f, h in files.items():
        p = d / f
        if not p.is_file():
            errs.append((f"{rel}/{f}", "in the lock, missing on disk"))
        elif "sha256:" + hashlib.sha256(p.read_bytes()).hexdigest() != h:
            errs.append((f"{rel}/{f}", f"differs from webgpu-kit {v}: change kernels in webgpu-kit, release, "
                                       "and vendor the new tag; never edit the copy"))
    for p in sorted(d.rglob("*")):
        f = p.relative_to(d).as_posix()
        if p.is_file() and f != VENDOR_LOCK and f not in files:
            errs.append((f"{rel}/{f}", f"not part of webgpu-kit {v}; the experiment's own code goes outside {rel}/"))
    return errs


def check_vendor(r: Report, m: Meta):
    for lf in sorted((ROOT / m.path).rglob(VENDOR_LOCK)):
        for where, why in vendor_errors(lf.parent):
            r.fail("vendor", where, why)
    for f in exp_files(m):
        if f.suffix.lower() not in CODE_EXT | {".html", ".htm"} or f.name == VENDOR_LOCK:
            continue
        try:
            text = f.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for mm in CDN_PIN.finditer(text):
            pin = (mm.group(1) or "@")[1:]
            if not (RELEASE_TAG.fullmatch(pin) or FULL_SHA.fullmatch(pin)):
                line = text[:mm.start()].count("\n") + 1
                r.fail("vendor", f"{f.relative_to(ROOT).as_posix()}:{line}",
                       f"webgpu-kit from jsDelivr at {pin or 'no version'!r}: pin a release tag (@vX.Y.Z) or a full sha")


# --------------------------------------------------------------------- lessons
def check_lessons(r: Report, only: set[str] | None = None):
    known_exps = experiment_ids()
    all_lessons = lesson_ids()
    stems = Counter(p.stem for p in lesson_files())
    for f in lesson_files():
        rel = f.relative_to(ROOT).as_posix()
        frozen = f.parent.name.isdigit()  # lessons/2026/: imported, kept as written
        if only is not None and rel not in only:
            continue
        if stems[f.stem] > 1:
            r.fail("lessons", rel, f"lesson id {f.stem!r} is used more than once")
        fm, body, err = split_front_matter(f.read_text(encoding="utf-8"))
        if err:
            r.fail("lessons", rel, err)
            continue
        if fm.get("id") != f.stem:
            r.fail("lessons", rel, "`id` must equal the file name without .md")
        if fm.get("kind") not in LESSON_KINDS:
            r.fail("lessons", rel, f"`kind` must be one of {', '.join(LESSON_KINDS)}")
        if fm.get("kind") == "anchor":
            for k in ANCHOR_FIELDS:
                if not (isinstance(fm.get(k), str) and fm[k].strip()):
                    r.fail("lessons", rel, f"an anchor needs `{k}`; `covered_range` and `gap` say where it stops")
        for s in fm.get("supersedes") or []:
            if s not in all_lessons:
                r.fail("lessons", rel, f"supersedes {s!r}, which is not a lesson")
        if frozen:
            continue
        if f.parent != ROOT / "lessons" or "--" not in f.stem:
            r.fail("lessons", rel, "a lesson lives at lessons/<exp-id>--<slug>.md")
            continue
        exp_id = f.stem.split("--")[0]
        if exp_id not in known_exps:
            r.fail("lessons", rel, f"{exp_id!r} is not an experiment here")
        elif fm.get("source") != known_exps[exp_id][0]:
            r.fail("lessons", rel, f"`source` must be {known_exps[exp_id][0]!r}")
        aw = fm.get("applies_when")
        if not (isinstance(aw, str) and aw.strip()):
            r.fail("lessons", rel, "`applies_when` is required: the situation, in the words of someone about to make "
                                   "the mistake")
        elif len(aw) > APPLIES_MAX:
            r.fail("lessons", rel, f"`applies_when` is {len(aw)} characters; limit {APPLIES_MAX}")
        if not isinstance(fm.get("tags"), list):
            r.fail("lessons", rel, "`tags` must be a list")
        words = len(re.findall(r"\b\w+\b", body))
        if words == 0:
            r.fail("lessons", rel, "the lesson body is empty")
        elif words > LESSON_WORDS:
            r.fail("lessons", rel, f"{words} words; limit {LESSON_WORDS}. One lesson per file: split it")


# ----------------------------------------------------------------------- scope
def _is_bot(sha: str) -> bool:
    author = git("log", "-1", "--format=%an", sha) or ""
    return author.strip() == "github-actions[bot]"


def scope_errors(paths: list[str], bot: bool = False) -> list[str]:
    classes = [classify(p) for p in paths]
    exps = {v for k, v in classes if k == "exp"}
    lessons = {v for k, v in classes if k == "lesson"}
    infra = sorted({v for k, v in classes if k == "infra"})
    generated = sorted({v for k, v in classes if k == "generated"})
    other = sorted({v for k, v in classes if k == "other"})
    errs = []
    if generated and not bot:
        errs.append(f"touches generated {', '.join(generated)}; only publish.yml writes those")
    if other:
        errs.append(f"touches paths outside the layout: {', '.join(other[:5])}")
    if len(exps) > 1:
        errs.append(f"touches {len(exps)} experiments ({', '.join(sorted(exps)[:5])}); one commit, one experiment")
    if lessons - exps and (exps or len(lessons) > 1):
        errs.append(f"lesson files must be named for the experiment this commit touches: {', '.join(sorted(lessons))}")
    if infra and (exps or lessons):
        errs.append(f"changes {', '.join(infra)} together with an experiment; infra goes in its own commit")
    return errs


def commit_paths(sha: str) -> list[str] | None:
    parents = (git("rev-list", "--parents", "-n", "1", sha) or "").split()[1:]
    if len(parents) > 1:
        return None  # merge commit: its parents were checked on their own
    out = git("diff-tree", "--no-commit-id", "--name-only", "-r", "--no-renames", "--root", sha)
    return [l for l in (out or "").splitlines() if l]


def check_scope_range(r: Report, rng: str) -> set[str]:
    touched = set()
    shas = (git("rev-list", "--reverse", rng) or "").split()
    for sha in shas:
        paths = commit_paths(sha)
        if paths is None:
            continue
        touched |= set(paths)
        for e in scope_errors(paths, _is_bot(sha)):
            r.fail("scope", sha[:10], e)
    return touched


# ------------------------------------------------------------------------ main
def run_experiments(r: Report, ids: list[str] | None):
    all_ids = experiment_ids()
    known = set(all_ids)
    targets = sorted(all_ids) if ids is None else ids
    for i in targets:
        if i not in all_ids:
            continue  # deleted in this change
        path = all_ids[i][0]
        if not (ROOT / path).is_dir():
            continue  # outside the sparse checkout
        m = load_meta(path)
        check_meta(r, m, known)
        if m.error:
            continue
        check_writeup(r, m)
        check_evidence(r, m)
        check_size(r, m)
        check_pages(r, m)
        check_vendor(r, m)


def touched_ids(paths) -> tuple[list[str], set[str]]:
    exps, lessons = set(), set()
    for p in paths:
        k, v = classify(p)
        if k == "exp":
            exps.add(v)
        elif p.startswith("lessons/") and p.endswith(".md"):
            lessons.add(p)
    return sorted(exps), lessons


def main(argv: list[str]) -> int:
    r = Report()
    check_layout(r)
    if not argv:
        run_experiments(r, None)
        check_lessons(r)
    elif argv[0] == "--exp":
        ids = [a.rstrip("/").split("/")[-1] for a in argv[1:]]
        run_experiments(r, ids)
        check_lessons(r, {p.relative_to(ROOT).as_posix() for p in lesson_files()
                          if p.stem.split("--")[0] in ids})
    elif argv[0] == "--staged":
        paths = (git("diff", "--cached", "--name-only", "--no-renames") or "").split()
        for e in scope_errors(paths, os.environ.get("E27_BOT") == "1"):
            r.fail("scope", "staged", e)
        ids, lessons = touched_ids(paths)
        run_experiments(r, ids)
        check_lessons(r, lessons)
    elif argv[0] == "--range" and len(argv) == 2:
        paths = check_scope_range(r, argv[1])
        ids, lessons = touched_ids(paths)
        run_experiments(r, ids)
        check_lessons(r, lessons)
    else:
        print(__doc__.strip())
        return 2
    code = r.print()
    if not code:
        print("check: ok")
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
