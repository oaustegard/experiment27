#!/usr/bin/env python3
"""The published pages of an experiment, resolved to source files and public URLs.

  python3 tools/pages.py <exp-dir>    print the experiment's listed pages as JSON (used by tools/og.mjs)

An experiment's web/ directory is served at https://experiment27.austegard.com/<id>/,
so `path = "web/"` is that URL and `path = "web/demo.html"` is <id>/demo.html.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from exp import ROOT, Meta, as_date, load_meta  # noqa: E402

SITE = "https://experiment27.austegard.com/"


def page_image(m: Meta, p: dict) -> str:
    """The page's link-preview image, relative to the experiment dir: `image`, else og.jpg beside the page."""
    if p.get("image"):
        return p["image"]
    path = p.get("path", "")
    base = path.rstrip("/") if (ROOT / m.path / path).is_dir() else str(Path(path).parent)
    return f"{base}/og.jpg"


def site_rel(m: Meta, rel: str) -> str:
    """Where a file of the experiment is served, relative to the site root."""
    rel = rel.rstrip("/")
    if rel == "web" or rel.startswith("web/"):
        rest = rel[4:]
        return f"{m.id}/{rest}" if rest else f"{m.id}/"
    return f"{m.id}/_files/{rel}"


def pages_of(m: Meta) -> list[dict]:
    out = []
    for i, p in enumerate(m.get("pages") or []):
        if not isinstance(p, dict) or p.get("unlisted") or not p.get("path"):
            continue
        path = p["path"]
        is_dir = (ROOT / m.path / path).is_dir()
        sp = site_rel(m, path) + ("/" if is_dir and not site_rel(m, path).endswith("/") else "")
        img = page_image(m, p)
        added = as_date(p.get("added"))
        out.append({
            "experiment": m.id, "dir": m.path, "slug": m.id if i == 0 else f"{m.id}-{i + 1}",
            "title": p.get("title", ""), "blurb": p.get("blurb", ""),
            "added": added.isoformat() if added else None,
            "src": f"{m.path}/{path}", "site_path": sp, "url": SITE + sp,
            "image_src": f"{m.path}/{img}", "image_site_path": site_rel(m, img), "image": SITE + site_rel(m, img),
            "og": p.get("og") or {},
        })
    return out


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__.strip())
    d = Path(sys.argv[1]).resolve()
    meta = load_meta(d.relative_to(ROOT).as_posix())
    if meta.error:
        sys.exit(f"pages: {meta.error}")
    print(json.dumps(pages_of(meta), indent=1))
