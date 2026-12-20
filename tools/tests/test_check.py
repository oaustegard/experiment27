#!/usr/bin/env python3
"""Tests for tools/check.py and tools/new.py: one passing experiment, and at least one
failing fixture per check, each in a throwaway git repo with a copy of tools/.

    python3 -m unittest discover -s tools/tests -v
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1]

GOOD_TOML = """\
id = "{id}"
title = "Does X beat Y"
question = "Does X beat Y on Z?"
kind = "study"
status = "done"
started = {started}
origin = "Oskar, {started}: 'try X'"
tags = ["retrieval"]
prior = ["2026:phase-a-bridges"]
answer = "Yes, by 0.05 nDCG@10."
no_lessons = "nothing portable"
"""

GOOD_README = """\
# Does X beat Y

X is a thing; the question is whether it beats Y on Z.

## Answer

Yes: X scores 0.778 against Y's 0.7. <!-- @evidence[[results/m.json#x]] -->

## Findings

1. X beats Y by 0.078 (`results/m.json`).

## Method

One fixture, two arms.

## Log

### Round 1

Ran it.
"""


def sh(cwd, *args, check=True, env=None):
    return subprocess.run(list(args), cwd=cwd, capture_output=True, text=True, check=check, env=env)


class Repo:
    def __init__(self):
        self.root = Path(tempfile.mkdtemp())
        shutil.copytree(TOOLS, self.root / "tools", ignore=shutil.ignore_patterns("__pycache__", "tests"))
        sh(self.root, "git", "init", "-q", "-b", "main")
        sh(self.root, "git", "config", "user.email", "t@example.com")
        sh(self.root, "git", "config", "user.name", "t")
        self.write("README.md", "# test\n")
        self.commit("infra")

    def write(self, rel, text):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(text, bytes):
            p.write_bytes(text)
        else:
            p.write_text(text)
        return p

    def commit(self, msg="c"):
        sh(self.root, "git", "add", "-A")
        sh(self.root, "git", "commit", "-q", "--no-verify", "-m", msg)
        return sh(self.root, "git", "rev-parse", "HEAD").stdout.strip()

    def experiment(self, eid="x-vs-y", bucket="2027-01", toml=None, readme=GOOD_README, results=None):
        d = f"{bucket}/{eid}"
        self.write(f"{d}/exp.toml", toml if toml is not None else GOOD_TOML.format(id=eid, started=f"{bucket}-14"))
        self.write(f"{d}/README.md", readme)
        self.write(f"{d}/results/m.json", json.dumps(results if results is not None else {"x": 0.778}))
        return d

    def check(self, *args):
        r = sh(self.root, sys.executable, "tools/check.py", *args, check=False)
        return r.returncode, r.stdout + r.stderr


class CheckTests(unittest.TestCase):
    def assertFails(self, repo, check, needle, *args):
        code, out = repo.check(*args)
        self.assertEqual(code, 1, out)
        self.assertIn(f"FAIL {check}", out)
        self.assertIn(needle, out)

    def test_good_experiment_passes(self):
        r = Repo()
        r.experiment()
        code, out = r.check()
        self.assertEqual(code, 0, out)

    # layout
    def test_layout_stray_root_file(self):
        r = Repo(); r.experiment(); r.write("notes.txt", "x")
        self.assertFails(r, "layout", "notes.txt")

    def test_layout_duplicate_id(self):
        r = Repo(); r.experiment(); r.experiment(bucket="2027-02")
        self.assertFails(r, "layout", "used more than once")

    # meta
    def test_meta_requires_prior(self):
        r = Repo(); r.experiment(toml=GOOD_TOML.format(id="x-vs-y", started="2027-01-14").replace(
            'prior = ["2026:phase-a-bridges"]\n', ""))
        self.assertFails(r, "meta", "prior")

    def test_meta_bucket_matches_started(self):
        r = Repo(); r.experiment(toml=GOOD_TOML.format(id="x-vs-y", started="2027-03-02"))
        self.assertFails(r, "meta", "belongs in bucket 2027-03/")

    def test_meta_done_needs_answer(self):
        r = Repo(); r.experiment(toml=GOOD_TOML.format(id="x-vs-y", started="2027-01-14").replace(
            'answer = "Yes, by 0.05 nDCG@10."\n', ""))
        self.assertFails(r, "meta", "`answer` is required")

    # writeup
    def test_writeup_section_order(self):
        r = Repo(); r.experiment(readme=GOOD_README.replace("## Findings", "## Results"))
        self.assertFails(r, "writeup", "must be 'Findings'")

    def test_writeup_no_results_md(self):
        r = Repo(); d = r.experiment(); r.write(f"{d}/RESULTS.md", "# Results\n")
        self.assertFails(r, "writeup", "not in a RESULTS.md")

    def test_writeup_running_is_lenient(self):
        r = Repo()
        r.experiment(toml=GOOD_TOML.format(id="x-vs-y", started="2027-01-14").replace('"done"', '"running"'),
                     readme="# Draft\n\nnothing yet\n")
        code, out = r.check()
        self.assertEqual(code, 0, out)

    # evidence
    def test_evidence_mismatch(self):
        r = Repo(); r.experiment(results={"x": 0.5})
        self.assertFails(r, "evidence", "mismatch")

    def test_evidence_required_for_done_study(self):
        r = Repo(); r.experiment(readme=GOOD_README.replace(" <!-- @evidence[[results/m.json#x]] -->", ""))
        self.assertFails(r, "evidence", "at least one number")

    # size
    def test_size_large_file(self):
        r = Repo(); d = r.experiment(); r.write(f"{d}/results/big.json", b"0" * (1024 * 1024 + 1))
        self.assertFails(r, "size", "limit 1 MiB")

    def test_size_banned_extension(self):
        r = Repo(); d = r.experiment(); r.write(f"{d}/results/emb.npy", b"\x93NUMPY")
        self.assertFails(r, "size", ".npy files are never committed")

    def test_size_absolute_path(self):
        r = Repo(); d = r.experiment(); r.write(f"{d}/run.py", "DATA = '/home/user/claude-workspace/x'\n")
        self.assertFails(r, "size", "absolute path")

    def test_size_ignored_files_do_not_count(self):
        r = Repo(); d = r.experiment()
        r.write(".gitignore", ".work/\n")
        r.write(f"{d}/.work/big.bin", b"0" * (2 * 1024 * 1024))
        code, out = r.check()
        self.assertEqual(code, 0, out)

    # pages
    def test_pages_unlisted_html(self):
        r = Repo(); d = r.experiment(); r.write(f"{d}/web/index.html", "<html></html>")
        self.assertFails(r, "pages", "no [[pages]] entry")

    def test_pages_listed_needs_og_image(self):
        r = Repo()
        toml = GOOD_TOML.format(id="x-vs-y", started="2027-01-14") + textwrap.dedent("""
            [[pages]]
            path = "web/"
            title = "X vs Y"
            blurb = "Compare them"
            added = 2027-01-20
            """)
        d = r.experiment(toml=toml, readme=GOOD_README)
        r.write(f"{d}/web/index.html", "<html></html>")
        self.assertFails(r, "pages", "no link-preview image")
        r.write(f"{d}/web/og.jpg", b"\xff\xd8")
        code, out = r.check()
        self.assertEqual(code, 0, out)

    def test_pages_unlisted_entry_passes(self):
        r = Repo()
        d = r.experiment(toml=GOOD_TOML.format(id="x-vs-y", started="2027-01-14")
                         + '\n[[pages]]\npath = "web/bench.html"\nunlisted = "bench harness"\n')
        r.write(f"{d}/web/bench.html", "<html></html>")
        code, out = r.check()
        self.assertEqual(code, 0, out)

    def test_pages_url_names_web(self):
        r = Repo()
        d = r.experiment(readme=GOOD_README.replace(
            "Ran it.", "Ran it at https://experiment27.austegard.com/x-vs-y/web/demo.html."))
        self.assertFails(r, "pages", "drop the web/ segment")
        r.write(f"{d}/README.md", GOOD_README.replace(
            "Ran it.", "Ran it at https://experiment27.austegard.com/x-vs-y/demo.html, source in "
                       "https://github.com/oaustegard/experiment27/tree/main/2027-01/x-vs-y/web/."))
        code, out = r.check()
        self.assertEqual(code, 0, out)

    def test_pages_root_relative_link_names_web(self):
        r = Repo()
        d = r.experiment(toml=GOOD_TOML.format(id="x-vs-y", started="2027-01-14")
                         + '\n[[pages]]\npath = "web/bench.html"\nunlisted = "bench harness"\n')
        r.write(f"{d}/web/bench.html", '<html><a href="/x-vs-y/web/other.html">o</a></html>')
        self.assertFails(r, "pages", "bench.html:1")
        r.write(f"{d}/web/bench.html", '<html><a href="/x-vs-y/other.html">o</a></html>')
        code, out = r.check()
        self.assertEqual(code, 0, out)

    # vendor
    def _vendored(self, r, d, version="v0.1.0"):
        import hashlib
        files = {"runtime.js": "export const A = 1;\n", "kernels.js": 'import { A } from "./runtime.js";\n'}
        lock = {"source": "https://github.com/oaustegard/webgpu-kit", "version": version,
                "commit": "f3383c1893d76ef24f922bf52f3b7beed3fc36a7", "files": {}}
        for f, t in files.items():
            r.write(f"{d}/web/webgpu-kit/{f}", t)
            lock["files"][f] = "sha256:" + hashlib.sha256(t.encode()).hexdigest()
        r.write(f"{d}/web/webgpu-kit/webgpu-kit.lock.json", json.dumps(lock))
        r.write(f"{d}/web/engine.js", 'import { SeqEngine } from "./webgpu-kit/runtime.js";\n')

    def test_vendor_pinned_copy_passes(self):
        r = Repo(); d = r.experiment(); self._vendored(r, d)
        code, out = r.check()
        self.assertEqual(code, 0, out)

    def test_vendor_edited_copy(self):
        r = Repo(); d = r.experiment(); self._vendored(r, d)
        r.write(f"{d}/web/webgpu-kit/kernels.js", "// patched in place\n")
        self.assertFails(r, "vendor", "differs from webgpu-kit v0.1.0")

    def test_vendor_extra_file_and_branch_version(self):
        r = Repo(); d = r.experiment(); self._vendored(r, d, version="main")
        r.write(f"{d}/web/webgpu-kit/mine.js", "")
        self.assertFails(r, "vendor", "not a release tag")
        self.assertFails(r, "vendor", "mine.js")

    def test_vendor_cdn_import_must_pin_a_release(self):
        r = Repo(); d = r.experiment()
        r.write(f"{d}/web/a.js", 'import { SeqEngine } from "https://cdn.jsdelivr.net/gh/oaustegard/webgpu-kit@main/runtime.js";\n')
        self.assertFails(r, "vendor", "pin a release tag")
        r.write(f"{d}/web/a.js", 'import { SeqEngine } from "https://cdn.jsdelivr.net/gh/oaustegard/webgpu-kit@v0.1.0/runtime.js";\n')
        code, out = r.check()
        self.assertEqual(code, 0, out)

    # lessons
    def lesson(self, r, name, fm, body="Claim, number, what to do instead."):
        r.write(f"lessons/{name}.md", f"+++\n{fm}\n+++\n{body}\n")

    def test_lesson_good_and_linked(self):
        r = Repo()
        r.experiment(toml=GOOD_TOML.format(id="x-vs-y", started="2027-01-14").replace(
            'no_lessons = "nothing portable"', 'lessons = ["x-vs-y--fold-leak"]'))
        self.lesson(r, "x-vs-y--fold-leak", 'id = "x-vs-y--fold-leak"\nkind = "gotcha"\n'
                    'applies_when = "splitting a dataset into folds"\ntags = ["eval"]\nsource = "2027-01/x-vs-y"')
        code, out = r.check()
        self.assertEqual(code, 0, out)

    def test_lesson_too_long(self):
        r = Repo(); r.experiment()
        self.lesson(r, "x-vs-y--long", 'id = "x-vs-y--long"\nkind = "method"\napplies_when = "a"\ntags = []\n'
                    'source = "2027-01/x-vs-y"', body="word " * 151)
        self.assertFails(r, "lessons", "limit 150")

    def test_lesson_anchor_needs_gap(self):
        r = Repo(); r.experiment()
        self.lesson(r, "x-vs-y--max", 'id = "x-vs-y--max"\nkind = "anchor"\napplies_when = "a"\ntags = []\n'
                    'source = "2027-01/x-vs-y"\nvalue = "0.36"\ncitation = "Max 1960"\ncovered_range = "b=1..5"')
        self.assertFails(r, "lessons", "an anchor needs `gap`")

    def test_lesson_named_for_unknown_experiment(self):
        r = Repo(); r.experiment()
        self.lesson(r, "nope--x", 'id = "nope--x"\nkind = "method"\napplies_when = "a"\ntags = []\nsource = "x"')
        self.assertFails(r, "lessons", "is not an experiment here")

    # scope
    def test_scope_two_experiments_in_one_commit(self):
        r = Repo(); base = sh(r.root, "git", "rev-parse", "HEAD").stdout.strip()
        r.experiment("a-one"); r.experiment("b-two"); r.commit()
        self.assertFails(r, "scope", "one commit, one experiment", "--range", f"{base}..HEAD")

    def test_scope_generated_file(self):
        r = Repo(); base = sh(r.root, "git", "rev-parse", "HEAD").stdout.strip()
        r.write("INDEX.md", "x"); r.commit()
        self.assertFails(r, "scope", "only publish.yml writes those", "--range", f"{base}..HEAD")

    def test_scope_infra_with_experiment(self):
        r = Repo(); base = sh(r.root, "git", "rev-parse", "HEAD").stdout.strip()
        r.experiment(); r.write("tools/extra.py", "x = 1\n"); r.commit()
        self.assertFails(r, "scope", "infra goes in its own commit", "--range", f"{base}..HEAD")

    def test_scope_staged(self):
        r = Repo(); r.experiment("a-one"); r.experiment("b-two")
        sh(r.root, "git", "add", "-A")
        self.assertFails(r, "scope", "one commit, one experiment", "--staged")

    def test_scope_one_experiment_with_its_lesson_passes(self):
        r = Repo(); base = sh(r.root, "git", "rev-parse", "HEAD").stdout.strip()
        r.experiment(toml=GOOD_TOML.format(id="x-vs-y", started="2027-01-14").replace(
            'no_lessons = "nothing portable"', 'lessons = ["x-vs-y--fold-leak"]'))
        self.lesson(r, "x-vs-y--fold-leak", 'id = "x-vs-y--fold-leak"\nkind = "gotcha"\n'
                    'applies_when = "splitting a dataset into folds"\ntags = []\nsource = "2027-01/x-vs-y"')
        r.commit()
        code, out = r.check("--range", f"{base}..HEAD")
        self.assertEqual(code, 0, out)

    # new.py
    def test_new_scaffold_passes_check(self):
        r = Repo()
        out = sh(r.root, sys.executable, "tools/new.py", "fresh-one", "--kind", "study", "--title", "Fresh",
                 "--question", "Is it fresh?", "--origin", "Oskar, 2027-02-01: 'go'",
                 "--prior-none", "3 searches, nothing", "--date", "2027-02-01", check=False)
        self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
        self.assertTrue((r.root / "2027-02/fresh-one/exp.toml").is_file())
        code, txt = r.check("--staged")
        self.assertEqual(code, 0, txt)

    def test_new_rejects_taken_id(self):
        r = Repo(); r.experiment(); r.commit()
        out = sh(r.root, sys.executable, "tools/new.py", "x-vs-y", "--kind", "build", "--title", "t",
                 "--question", "q", "--origin", "o", "--prior", "a", check=False)
        self.assertNotEqual(out.returncode, 0)
        self.assertIn("taken", out.stdout + out.stderr)


if __name__ == "__main__":
    unittest.main()
