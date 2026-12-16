"""Tests for lib/: no deps, no network, no credentials.   python3 -m unittest discover -s lib/tests"""
from __future__ import annotations

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from lib import paths  # noqa: E402
from lib.pipeline import chunked, load_json, retry, save_json  # noqa: E402
from lib.textnorm import ascii_fold  # noqa: E402


class PipelineTests(unittest.TestCase):
    def test_retry_succeeds_after_transient_failures(self):
        state = {"n": 0}
        def flaky():
            state["n"] += 1
            if state["n"] < 3:
                raise ValueError("transient")
            return "ok"
        self.assertEqual(retry(flaky, sleep=lambda _: None, log=lambda _: None), "ok")
        self.assertEqual(state["n"], 3)

    def test_retry_reraises_last_error_without_final_sleep(self):
        waits = []
        def always():
            raise ValueError("boom")
        with self.assertRaisesRegex(ValueError, "boom"):
            retry(always, attempts=3, sleep=waits.append, log=lambda _: None)
        self.assertEqual(len(waits), 2)

    def test_chunked(self):
        self.assertEqual(list(chunked(range(5), 2)), [[0, 1], [2, 3], [4]])
        with self.assertRaises(ValueError):
            list(chunked([1], 0))

    def test_save_load_json_atomic(self):
        p = Path(tempfile.mkdtemp()) / "a" / "b.json"
        save_json(p, {"x": 1})
        self.assertEqual(load_json(p), {"x": 1})
        self.assertFalse(p.with_suffix(".json.tmp").exists())
        self.assertEqual(load_json(p.parent / "missing.json", default=[]), [])


class TextnormTests(unittest.TestCase):
    def test_stroked_letters_fold(self):
        self.assertEqual(ascii_fold("Odrzywołek"), "odrzywolek")
        self.assertEqual(ascii_fold("Ærøskøbing straße"), "aeroskobing strasse")


class PathsTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        (self.root / "2027-01" / "alpha").mkdir(parents=True)
        (self.root / "2027-01" / "alpha" / "exp.toml").write_text('id = "alpha"\n')
        (self.root / "2027-02" / "beta" / "sub").mkdir(parents=True)
        (self.root / "2027-02" / "beta" / "exp.toml").write_text('id = "beta"\n')
        self.patch = mock.patch.object(paths, "ROOT", self.root)
        self.patch.start()

    def tearDown(self):
        self.patch.stop()

    def test_experiment_any_bucket(self):
        self.assertEqual(paths.experiment("beta"), self.root / "2027-02" / "beta")
        with self.assertRaises(FileNotFoundError):
            paths.experiment("gamma")

    def test_work_dir_from_nested_script(self):
        w = paths.work(str(self.root / "2027-02" / "beta" / "sub" / "run.py"))
        self.assertEqual(w, self.root / "2027-02" / "beta" / ".work")
        self.assertTrue(w.is_dir())

    def test_spoke_env(self):
        with mock.patch.dict(os.environ, {"EXPERIMENTS_SPOKES_ROOT": str(self.root)}):
            self.assertEqual(paths.spoke("remex"), self.root.resolve() / "remex")


if __name__ == "__main__":
    unittest.main()
