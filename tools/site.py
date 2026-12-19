#!/usr/bin/env python3
"""Build the site, served at https://experiment27.austegard.com/ (Cloudflare Pages), from every experiment's [[pages]].

  python3 tools/site.py [OUT]     (default OUT: _site)

For each experiment with at least one listed page, copies its web/ directory's web files to
OUT/<id>/ (so relative links between its pages keep working) and its link-preview images.
A listed HTML page without og:image gets Open Graph tags; a page without a charset gets one.
Writes OUT/index.html (the listing), OUT/sitemap.xml, OUT/pages.json (every listed page with
title and blurb, the schema the austegard.com search crawler reads) and OUT/404.html.
Exits 1 when a listed page or its image is missing. Ported from the 2026 repo's pages_site.py.
"""
from __future__ import annotations

import html
import json
import re
import shutil
import sys
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

sys.path.insert(0, str(Path(__file__).resolve().parent))
from exp import ROOT, experiment_ids, load_meta  # noqa: E402
from pages import SITE, pages_of  # noqa: E402

REPO = "https://github.com/oaustegard/experiment27"
HOME = "https://austegard.com"  # the main site, whose CSS, fonts and scripts the listing borrows
EXPERIMENTS = "https://experiments.austegard.com/"  # the index of every set, 2026 and 2027
INDEX_CARD = "og.jpg"  # the listing's link preview, served from tools/index-card.jpg (node tools/og.mjs --index)
WEB = {".html", ".htm", ".js", ".mjs", ".css", ".json", ".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".avif",
       ".ico", ".woff", ".woff2", ".ttf", ".otf", ".wasm", ".mp3", ".mp4", ".webm", ".txt", ".pdf", ".gz", ".ktx2",
       ".glb", ".webmanifest", ".wav", ".ogg"}


def og_tags(p: dict) -> str:
    d, t = html.escape(p["blurb"], quote=True), html.escape(p["title"], quote=True)
    return (f'<meta property="og:type" content="website">\n<meta property="og:title" content="{t}">\n'
            f'<meta property="og:description" content="{d}">\n<meta property="og:image" content="{p["image"]}">\n'
            f'<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
            f'<meta property="og:image:alt" content="{t}">\n<meta name="twitter:card" content="summary_large_image">\n')


def add_og(text: str, p: dict) -> str:
    if "og:image" in text:
        return text
    for pat in (r"<head[^>]*>", r"<html[^>]*>", r"<!doctype[^>]*>"):
        m = re.search(pat, text, re.I)
        if m:
            return text[:m.end()] + "\n" + og_tags(p) + text[m.end():]
    return og_tags(p) + text


def copy_file(src: Path, out: Path, page: dict | None = None):
    out.parent.mkdir(parents=True, exist_ok=True)
    if src.suffix.lower() in (".html", ".htm"):
        text = src.read_text(encoding="utf-8")
        if page is not None:
            text = add_og(text, page)
        if "charset" not in text[:2048].lower():
            text = '<meta charset="utf-8">\n' + text
        out.write_text(text, encoding="utf-8")
    else:
        shutil.copy2(src, out)


def build(out: Path) -> int:
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    rows, errors = [], []
    for eid, paths in sorted(experiment_ids().items()):
        m = load_meta(paths[0])
        if m.error:
            continue
        pages = pages_of(m)
        if not pages:
            continue
        web = ROOT / m.path / "web"
        by_src = {(ROOT / p["src"]).resolve(): p for p in pages}
        for f in sorted(web.rglob("*")) if web.is_dir() else []:
            if f.is_file() and f.suffix.lower() in WEB and not any(x.startswith((".", "_")) for x in f.relative_to(web).parts):
                page = by_src.get(f.resolve()) or (by_src.get(f.parent.resolve()) if f.name == "index.html" else None)
                copy_file(f, out / eid / f.relative_to(web), page)
        for p in pages:
            src, img = ROOT / p["src"], ROOT / p["image_src"]
            if not src.exists():
                errors.append(f"{p['src']} does not exist")
            if not img.is_file():
                errors.append(f"{p['image_src']} (link-preview image) does not exist")
            else:
                copy_file(img, out / p["image_site_path"])
            rows.append(p)
    card = ROOT / "tools" / "index-card.jpg"
    if card.is_file():
        shutil.copy2(card, out / INDEX_CARD)
    else:
        errors.append("tools/index-card.jpg (the index page's link-preview image) does not exist: node tools/og.mjs --index")
    if errors:
        print("site: errors\n  " + "\n  ".join(errors), file=sys.stderr)
        return 1
    # Without a top-level 404.html, Cloudflare Pages serves index.html with status 200 for every missing path.
    (out / "404.html").write_text(NOT_FOUND, encoding="utf-8")
    (out / "index.html").write_text(index_html(rows), encoding="utf-8")
    urls = [SITE] + [p["url"] for p in rows]
    xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    xml += [f"  <url><loc>{xml_escape(u)}</loc></url>" for u in dict.fromkeys(urls)]
    (out / "sitemap.xml").write_text("\n".join(xml + ["</urlset>"]) + "\n", encoding="utf-8")
    crawl = [{"url": p["url"], "title": p["title"], "blurb": p["blurb"], "experiment": p["experiment"],
              "added": p["added"], "image": p["image"], "external": False, "primary": True} for p in rows]
    (out / "pages.json").write_text(json.dumps({"pages": crawl}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    files = [f for f in out.rglob("*") if f.is_file()]
    print(f"site: {len(rows)} pages, {len(files)} files, {sum(f.stat().st_size for f in files) / 1e6:.1f} MB -> {out}")
    return 0


def index_html(rows):
    """The listing at experiment27.austegard.com, in austegard.com's style (its CSS, fonts and scripts load from
    there), ported from the 2026 repo's pages_site.py. experiments.austegard.com stays the one listing on
    the site; this page is the 2027 repo's own."""
    esc = html.escape
    rows = sorted(rows, key=lambda p: p["title"].lower())
    rows = sorted(rows, key=lambda p: p["added"] or "9999-99-99", reverse=True)

    def item(p):
        return (f'      <li data-added="{esc(p["added"] or "")}"><a href="{esc(p["site_path"])}">'
                f'<img class="thumb" src="{esc(p["image_site_path"])}" alt="" width="1200" height="630" loading="lazy" decoding="async">'
                f'<span class="nm">{esc(p["title"])}</span><span class="sub">{esc(p["blurb"])}</span></a></li>')

    items = "\n".join(item(p) for p in rows)
    dirs = sorted({p["dir"] for p in rows})
    writeups = "\n".join(f'      <li><a class="ext" rel="noopener" href="{REPO}/tree/main/{esc(d)}/">{esc(d.split("/")[1])}</a></li>' for d in dirs)
    n = len(rows)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="ai-disclosure" content="ai-assisted">
<title>Experiments 2027 | Oskar Austegard</title>
<meta name="description" content="Every interactive page from the oaustegard/experiment27 repository, newest first.">
<meta property="og:type" content="website">
<meta property="og:title" content="Experiments 2027">
<meta property="og:description" content="Every interactive page from the oaustegard/experiment27 repository, newest first.">
<meta property="og:url" content="{SITE}">
<meta property="og:image" content="{SITE}{INDEX_CARD}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Experiments 2027">
<meta name="twitter:card" content="summary_large_image">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#f0f1eb" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#12140f" media="(prefers-color-scheme: dark)">
<link rel="icon" href="{HOME}/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="{HOME}/images/apple-touch-icon.png">
<link rel="preload" href="{HOME}/fonts/fraunces-roman.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{HOME}/fonts/dm-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{HOME}/styles/style.css">
<style>.ext-mark{{color:var(--dim,#6b7069);font-weight:400}}</style>
<script src="{HOME}/scripts/weather.js" defer></script>
</head>
<body data-sheet="band" style="--band-h:200px">
<a class="skip" href="#main">Skip to the content</a>
<header class="sheet-bar">
  <div class="in">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="{HOME}/"><b lang="nb">Kartblad</b> Flat&oslash;y</a><span class="sep" aria-hidden="true">/</span><a href="{EXPERIMENTS}">Experiments</a><span class="sep" aria-hidden="true">/</span><span aria-current="page">2027</span></nav>
    <p class="coords">60.537&deg; N 5.269&deg; E</p>
  </div>
</header>

<main id="main">
  <div class="in sec-end">
    <header class="page-head">
      <p class="kicker"><b lang="nb">Distrikt</b> &middot; District</p>
      <h1>Experiments 2027</h1>
      <p class="lede">Every interactive page from the 2027 experiments repo, newest first: {n} of them</p>
    </header>
    <p class="measure">Pages from the <a class="ext" rel="noopener" href="{REPO}">oaustegard/experiment27</a> repository, generated from it on each push. Each experiment&rsquo;s writeup, code and data are in its directory, listed under Writeups. Pages from 2026, and this list with them, are at <a href="{EXPERIMENTS}">Experiments</a>.</p>
    <div class="sort-ctl" role="group" aria-label="Order of the experiments" hidden><span class="kicker">Order</span><button type="button" data-sort="new" aria-controls="tools-list" aria-pressed="true">Newest</button><button type="button" data-sort="az" aria-controls="tools-list" aria-pressed="false">A&ndash;Z</button></div>
    <ul class="place-list" id="tools-list">
{items}
    </ul>
    <script src="{HOME}/scripts/sort-list.js" defer></script>

    <h2 id="h-readmes">Writeups</h2>
    <p class="measure">Each experiment&rsquo;s directory on GitHub, with its writeup, code and data.</p>
    <ul class="t-list t-cols">
{writeups}
    </ul>
  </div>
</main>
<footer class="site-foot">
  <svg class="oscar" viewBox="0 0 64 40" role="img" aria-label="Scram!"><svg x="0" y="0" width="64" height="64" viewBox="0 0 16 16"><use href="#oscar"/></svg></svg>
  <div class="in">
    <div class="foot-row">
      <p><a href="{HOME}/">austegard.com</a> &middot; <a href="{HOME}/tools.html">Tools</a> &middot; <a href="{HOME}/blog/">Blog</a> &middot; <a href="{HOME}/feed.xml">Feed</a></p>
      <p class="attrib">Kartdata &copy; Kartverket (CC BY 4.0)</p>
    </div>
  </div>
  <svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><symbol id="oscar" viewBox="0 0 16 16" shape-rendering="crispEdges"><path fill="var(--fur)" d="M4 0h8v1H4zM2 1h12v1H2zM1 2h14v1H1zM0 3h16v6H0zM1 9h14v5H1zM2 14h12v1H2zM4 15h8v1H4z"/><path fill="var(--fur-d)" d="M9 2h1v1H9zM0 5h1v1H0zM15 6h1v1h-1zM2 8h1v1H2zM5 8h6v1H5zM13 8h1v1h-1zM5 14h1v1H5zM10 14h1v1h-1zM12 14h1v1h-1z"/><path fill="var(--fur-l)" d="M4 1h1v1H4zM10 1h1v1h-1zM2 2h1v1H2zM12 2h1v1h-1zM14 13h1v1h-1zM3 14h1v1H3z"/><path fill="var(--brow)" d="M3 3h2v1H3zM11 3h2v1h-2zM4 4h3v1H4zM9 4h3v1H9z"/><path fill="var(--eye)" d="M3 5h4v1H3zM9 5h4v1H9zM3 6h1v2H3zM6 6h1v2H6zM9 6h1v2H9zM12 6h1v2h-1z"/><path fill="var(--dark)" d="M4 6h2v2H4zM10 6h2v2h-2zM2 9h12v1H2zM2 10h3v1H2zM11 10h3v1h-3zM2 11h2v2H2zM12 11h2v2h-2zM3 13h2v1H3zM11 13h2v1h-2zM6 14h4v1H6z"/><path fill="var(--o-tongue)" d="M5 10h6v1H5zM4 11h8v2H4zM5 13h6v1H5z"/></symbol></svg>
</footer>
</body>
</html>
"""


NOT_FOUND = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Not found | Experiments 2027</title>
<style>body{font:16px/1.5 system-ui,sans-serif;max-width:36rem;margin:4rem auto;padding:0 1rem}</style>
</head>
<body>
<h1>Not found</h1>
<p>There is no page at this address. The <a href="/">2027 index</a> lists every page.</p>
</body>
</html>
"""


if __name__ == "__main__":
    sys.exit(build(Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "_site"))
