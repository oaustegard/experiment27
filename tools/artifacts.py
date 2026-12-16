#!/usr/bin/env python3
"""Raw run output on R2, with a lock file in git: git keeps summaries, R2 keeps the bulk.

  python3 tools/artifacts.py put <exp-dir> <src-dir> [--run NAME]   upload, then update <exp-dir>/artifacts.lock.json
  python3 tools/artifacts.py get <exp-dir> [--run NAME] [--dest DIR] download and verify every sha256
  python3 tools/artifacts.py ls  <exp-dir>                           list what the lock file holds

Objects go to austegard-media/experiment27/<id>/<run>/<path>. The bucket is PUBLIC
(served from r2.dev): never upload anything that is not fit for a public repo.
Writes need CF_ACCOUNT_ID and CF_API_TOKEN (R2 write); reads need nothing. The token is
passed in a 0600 header file, never on a command line. One request carries one object,
and Cloudflare's REST upload stops at 300 MB; split anything larger.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from exp import ROOT  # noqa: E402

BUCKET = "austegard-media"
PUBLIC = "https://pub-38421218e82c4d4ba2bc53974c28b55d.r2.dev"
PREFIX = "experiment27"
UA = "experiment27-artifacts/1 (+https://github.com/oaustegard/experiment27)"  # r2.dev 403s urllib's default UA
LOCK = "artifacts.lock.json"


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _put(key: str, path: Path) -> None:
    if not os.environ.get("CF_ACCOUNT_ID") or not os.environ.get("CF_API_TOKEN"):
        sys.exit("artifacts: CF_ACCOUNT_ID / CF_API_TOKEN not set")
    url = f"https://api.cloudflare.com/client/v4/accounts/{os.environ['CF_ACCOUNT_ID']}/r2/buckets/{BUCKET}/objects/{key}"
    fd, hdr = tempfile.mkstemp()
    try:
        os.chmod(hdr, 0o600)
        with os.fdopen(fd, "w") as h:
            h.write(f"Authorization: Bearer {os.environ['CF_API_TOKEN']}\n")
        r = subprocess.run(["curl", "-sS", "-X", "PUT", "-H", f"@{hdr}", "-H", "Content-Type: application/octet-stream",
                            "--data-binary", f"@{path}", url], capture_output=True, text=True)
    finally:
        os.unlink(hdr)
    if r.returncode != 0 or '"success":true' not in r.stdout.replace(" ", ""):
        sys.exit(f"artifacts: PUT {key} failed: {r.stdout[:300]} {r.stderr[:300]}")


def _get(key: str, dest: Path) -> None:
    req = urllib.request.Request(f"{PUBLIC}/{key}", headers={"User-Agent": UA})
    dest.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(req) as resp, dest.open("wb") as out:
        while chunk := resp.read(1 << 20):
            out.write(chunk)


def exp_of(d: str) -> tuple[Path, str]:
    p = (ROOT / d).resolve() if not Path(d).is_absolute() else Path(d)
    if not (p / "exp.toml").is_file():
        sys.exit(f"artifacts: {d} is not an experiment directory (no exp.toml)")
    return p, p.name


def load_lock(exp_dir: Path) -> dict:
    f = exp_dir / LOCK
    return json.loads(f.read_text()) if f.is_file() else {"bucket": BUCKET, "public": PUBLIC, "objects": []}


def put(exp_dir: Path, exp_id: str, src: Path, run: str) -> int:
    files = sorted(p for p in src.rglob("*") if p.is_file())
    if not files:
        sys.exit(f"artifacts: nothing to upload in {src}")
    lock = load_lock(exp_dir)
    by_key = {o["key"]: o for o in lock["objects"]}
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    sent = 0
    for f in files:
        rel = f.relative_to(src).as_posix()
        key = f"{PREFIX}/{exp_id}/{run}/{rel}"
        digest = sha256(f)
        if by_key.get(key, {}).get("sha256") == digest:
            continue
        _put(key, f)
        by_key[key] = {"key": key, "run": run, "path": rel, "bytes": f.stat().st_size, "sha256": digest, "uploaded": now}
        sent += 1
        print(f"  put {key} ({f.stat().st_size:,} B)")
    lock["objects"] = sorted(by_key.values(), key=lambda o: o["key"])
    (exp_dir / LOCK).write_text(json.dumps(lock, indent=1) + "\n")
    total = sum(o["bytes"] for o in lock["objects"] if o["run"] == run)
    print(f"artifacts: {sent} uploaded, run {run!r} holds {total:,} B; commit {LOCK}")
    return 0


def get(exp_dir: Path, run: str | None, dest: Path) -> int:
    objs = [o for o in load_lock(exp_dir)["objects"] if run is None or o["run"] == run]
    if not objs:
        sys.exit("artifacts: the lock file lists nothing" + (f" for run {run!r}" if run else ""))
    bad = 0
    for o in objs:
        out = dest / o["run"] / o["path"]
        if out.is_file() and sha256(out) == o["sha256"]:
            continue
        _get(o["key"], out)
        if sha256(out) != o["sha256"]:
            bad += 1
            print(f"  sha256 MISMATCH {o['key']}", file=sys.stderr)
    print(f"artifacts: {len(objs) - bad}/{len(objs)} verified in {dest}")
    return 1 if bad else 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("put"); p.add_argument("exp"); p.add_argument("src")
    p.add_argument("--run", default=datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ"))
    g = sub.add_parser("get"); g.add_argument("exp"); g.add_argument("--run"); g.add_argument("--dest")
    l = sub.add_parser("ls"); l.add_argument("exp")
    a = ap.parse_args(argv)
    exp_dir, exp_id = exp_of(a.exp)
    if a.cmd == "put":
        return put(exp_dir, exp_id, Path(a.src), a.run)
    if a.cmd == "get":
        return get(exp_dir, a.run, Path(a.dest) if a.dest else exp_dir / ".work" / "artifacts")
    for o in load_lock(exp_dir)["objects"]:
        print(f"{o['run']}  {o['bytes']:>12,}  {o['path']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
