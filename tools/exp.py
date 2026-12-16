"""The repo model shared by every tool: where experiments live, what exp.toml holds,
how lessons are parsed, and which paths are generated.

Standard library only (tomllib), so a fresh container can run every check without
installing anything.
"""
from __future__ import annotations

import re
import subprocess
import tomllib
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

BUCKET_RE = re.compile(r"^\d{4}-(?:0[1-9]|1[0-2])$")
ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
ID_MAX = 40
KINDS = ("study", "build", "port", "replication")
STATUSES = ("running", "done", "abandoned")
LESSON_KINDS = ("method", "gotcha", "negative", "anchor")
ANCHOR_FIELDS = ("value", "citation", "covered_range", "gap")

# Written only by .github/workflows/publish.yml. An agent commit that touches one fails the scope check.
GENERATED = ("INDEX.md", "index.json", "LESSONS.md", "STALE.md", "pages.json", "series")
# Repo infrastructure: changed in commits of their own, never together with an experiment.
INFRA = ("CLAUDE.md", "README.md", "PLAN.md", "LICENSE", ".gitignore", ".githooks", ".github", "tools", "lib")
ROOT_ALLOWED = set(GENERATED) | set(INFRA) | {"lessons"}


def git(*args: str, cwd: Path = ROOT) -> str | None:
    """stdout of a git command, or None when git fails (not a repo, unknown ref, ...)."""
    r = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def _lines(out: str | None) -> list[str]:
    return [l for l in (out or "").splitlines() if l]


def root_entries() -> set[str]:
    """Top-level names in HEAD plus the working tree (minus ignored files), so a sparse clone sees everything."""
    names = {p.split("/")[0] for p in _lines(git("ls-tree", "--name-only", "HEAD"))}
    names |= {p.split("/")[0] for p in _lines(git("ls-files", "-co", "--exclude-standard"))}
    names |= {p.name for p in ROOT.iterdir() if p.name != ".git" and not _ignored(p)}
    return names


def _ignored(p: Path) -> bool:
    return git("check-ignore", "-q", str(p)) is not None


def experiment_paths() -> list[str]:
    """Every `<bucket>/<name>` in HEAD or on disk, as repo-relative paths. Duplicated names are kept."""
    found = set()
    for b in sorted(n for n in root_entries() if BUCKET_RE.match(n)):
        found |= {f"{b}/{n}" for n in _lines(git("ls-tree", "--name-only", f"HEAD:{b}")) if "." not in n[:1]}
        d = ROOT / b
        if d.is_dir():
            found |= {f"{b}/{p.name}" for p in d.iterdir() if p.is_dir() and not _ignored(p)}
    return sorted(found)


def experiment_ids() -> dict[str, list[str]]:
    ids: dict[str, list[str]] = {}
    for p in experiment_paths():
        ids.setdefault(p.split("/")[1], []).append(p)
    return ids


@dataclass
class Meta:
    path: str                      # repo-relative experiment dir, e.g. 2027-01/foo
    data: dict = field(default_factory=dict)
    error: str | None = None       # set when exp.toml is missing or unparseable

    @property
    def id(self) -> str:
        return self.path.split("/")[1]

    @property
    def bucket(self) -> str:
        return self.path.split("/")[0]

    def get(self, k, default=None):
        return self.data.get(k, default)


def load_meta(path: str) -> Meta:
    f = ROOT / path / "exp.toml"
    if not f.is_file():
        return Meta(path, error="no exp.toml")
    try:
        return Meta(path, tomllib.loads(f.read_text(encoding="utf-8")))
    except tomllib.TOMLDecodeError as e:
        return Meta(path, error=f"exp.toml does not parse: {e}")


def split_front_matter(text: str) -> tuple[dict | None, str, str | None]:
    """(front matter, body, error) for a lesson file fenced by `+++` lines of TOML."""
    if not text.startswith("+++\n"):
        return None, text, "front matter must open the file with a +++ line"
    end = text.find("\n+++", 4)
    if end < 0:
        return None, text, "front matter has no closing +++ line"
    try:
        fm = tomllib.loads(text[4:end])
    except tomllib.TOMLDecodeError as e:
        return None, text, f"front matter does not parse: {e}"
    return fm, text[end + 4:].lstrip("\n"), None


def lesson_files() -> list[Path]:
    d = ROOT / "lessons"
    return sorted(d.rglob("*.md")) if d.is_dir() else []


def lesson_ids() -> set[str]:
    return {p.stem for p in lesson_files()}


def classify(path: str) -> tuple[str, str]:
    """('exp', id) | ('lesson', exp-id) | ('generated', name) | ('infra', name) | ('other', name) for a changed path."""
    parts = path.split("/")
    top = parts[0]
    if BUCKET_RE.match(top) and len(parts) >= 3:
        return "exp", parts[1]
    if top == "lessons" and len(parts) == 2 and "--" in parts[1]:
        return "lesson", parts[1].split("--")[0]
    if top == "lessons":
        return "infra", "lessons/" + "/".join(parts[1:2])
    if top in GENERATED:
        return "generated", top
    if top in INFRA:
        return "infra", top
    return "other", path


def as_date(v) -> date | None:
    if isinstance(v, date):
        return v
    try:
        return date.fromisoformat(str(v))
    except ValueError:
        return None
