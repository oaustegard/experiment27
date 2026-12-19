#!/usr/bin/env python3
"""Tests for tools/build_index.py and tools/site.py on a fixture repo with a page, a lesson and a series."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_check import GOOD_README, GOOD_TOML, Repo  # noqa: E402

PAGE = '\n[[pages]]\npath = "web/"\ntitle = "X vs Y | live"\nblurb = "Compare them"\nadded = 2027-01-20\n'


def fixture() -> Repo:
    r = Repo()
    toml = GOOD_TOML.format(id="x-vs-y", started="2027-01-14").replace(
        'no_lessons = "nothing portable"', 'lessons = ["x-vs-y--fold-leak"]\nseries = "xy"') + PAGE
    d = r.experiment(toml=toml, readme=GOOD_README)
    r.write(f"{d}/web/index.html", "<!doctype html><html><head><title>t</title></head><body>hi</body></html>")
    r.write(f"{d}/web/app.js", "console.log(1)")
    r.write(f"{d}/web/og.jpg", b"\xff\xd8")
    r.write("lessons/x-vs-y--fold-leak.md", '+++\nid = "x-vs-y--fold-leak"\nkind = "gotcha"\n'
            'applies_when = "splitting a dataset into folds"\ntags = []\nsource = "2027-01/x-vs-y"\n+++\nLeak.\n')
    r.write("lessons/2026/old--thing.md", '+++\nid = "old--thing"\nkind = "method"\n+++\nOld.\n')
    running = GOOD_TOML.format(id="y-again", started="2027-02-01").replace('"done"', '"running"') + 'series = "xy"\n'
    r.experiment("y-again", "2027-02", toml=running, readme="# Y again\n")
    r.commit()
    return r


class BuildTests(unittest.TestCase):
    def test_fixture_passes_check(self):
        r = fixture()
        code, out = r.check()
        self.assertEqual(code, 0, out)

    def test_build_index(self):
        r = fixture()
        res = subprocess.run([sys.executable, "tools/build_index.py", "--today", "2027-03-01"], cwd=r.root,
                             capture_output=True, text=True)
        self.assertEqual(res.returncode, 0, res.stderr)
        index = (r.root / "INDEX.md").read_text()
        self.assertLess(index.index("y-again"), index.index("x-vs-y"))  # newest first
        self.assertIn("Yes, by 0.05 nDCG@10.", index)
        self.assertIn("https://experiment27.austegard.com/x-vs-y/", index)
        self.assertIn("x-vs-y--fold-leak", (r.root / "LESSONS.md").read_text())
        self.assertIn("1 imported lessons", (r.root / "LESSONS.md").read_text())
        series = (r.root / "series/xy.md").read_text()
        self.assertLess(series.index("x-vs-y"), series.index("y-again"))  # oldest first
        stale = (r.root / "STALE.md").read_text()
        self.assertIn("y-again", stale)  # committed today, but --today is 2027-03-01
        pages = json.loads((r.root / "pages.json").read_text())["pages"]
        self.assertEqual(pages[0]["url"], "https://experiment27.austegard.com/x-vs-y/")
        self.assertEqual(pages[0]["image"], "https://experiment27.austegard.com/x-vs-y/og.jpg")
        # the generated files are allowed at the root, and an agent commit touching them is not
        code, out = r.check()
        self.assertEqual(code, 0, out)

    def test_site(self):
        r = fixture()
        out = Path(tempfile.mkdtemp()) / "_site"
        res = subprocess.run([sys.executable, "tools/site.py", str(out)], cwd=r.root, capture_output=True, text=True)
        self.assertEqual(res.returncode, 0, res.stderr)
        page = (out / "x-vs-y/index.html").read_text()
        self.assertIn('og:image" content="https://experiment27.austegard.com/x-vs-y/og.jpg"', page)
        self.assertTrue((out / "x-vs-y/app.js").is_file())
        self.assertTrue((out / "x-vs-y/og.jpg").is_file())
        self.assertIn('href="x-vs-y/"', (out / "index.html").read_text())
        self.assertIn("X vs Y | live", json.loads((out / "pages.json").read_text())["pages"][0]["title"])
        self.assertIn("https://experiment27.austegard.com/x-vs-y/", (out / "sitemap.xml").read_text())

    def test_site_fails_on_missing_image(self):
        r = fixture()
        (r.root / "2027-01/x-vs-y/web/og.jpg").unlink()
        res = subprocess.run([sys.executable, "tools/site.py", str(Path(tempfile.mkdtemp()) / "s")], cwd=r.root,
                             capture_output=True, text=True)
        self.assertEqual(res.returncode, 1)
        self.assertIn("link-preview image", res.stderr)


if __name__ == "__main__":
    unittest.main()
