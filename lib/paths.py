"""Path resolution, so no script hardcodes an absolute path (tools/check.py fails one that does).

The 2026 repo split out of claude-workspace and 32 scripts that hardcoded
/home/user/claude-workspace stopped running. Everything here resolves from this
file's location or from an environment variable.

* `experiment(id)` finds a sibling experiment in any month bucket of this repo.
* `spoke(name)` finds a checkout of another repo (remex, remax, ...) under
  EXPERIMENTS_SPOKES_ROOT, else under ~/.spokes.
* `work(file)` is a script's gitignored scratch directory, <exp>/.work/.
"""
from __future__ import annotations

import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_BUCKET = re.compile(r"^\d{4}-(?:0[1-9]|1[0-2])$")


def experiment(exp_id: str) -> Path:
    """The directory of experiment `exp_id`, whichever month it started in.

    Raises FileNotFoundError when absent: a typo, or a sibling outside your sparse
    checkout (`git sparse-checkout add <bucket>/<id>`).
    """
    hits = [b / exp_id for b in ROOT.iterdir() if b.is_dir() and _BUCKET.match(b.name) and (b / exp_id).is_dir()]
    if len(hits) != 1:
        raise FileNotFoundError(f"no experiment {exp_id!r} under {ROOT}/YYYY-MM/"
                                if not hits else f"experiment {exp_id!r} is in {len(hits)} buckets")
    return hits[0]


def spokes_root() -> Path:
    env = os.environ.get("EXPERIMENTS_SPOKES_ROOT")
    return Path(env).expanduser().resolve() if env else Path.home() / ".spokes"


def spoke(name: str) -> Path:
    """The checkout of another repo. Not checked for existence: the caller reports a missing path with context."""
    return spokes_root() / name


def work(script_file: str) -> Path:
    """<experiment>/.work/ for a script inside it: gitignored scratch space, created on first use."""
    here = Path(script_file).resolve().parent
    while here != ROOT and not (here / "exp.toml").is_file():
        here = here.parent
    if here == ROOT:
        raise FileNotFoundError(f"{script_file} is not inside an experiment directory")
    d = here / ".work"
    d.mkdir(exist_ok=True)
    return d
