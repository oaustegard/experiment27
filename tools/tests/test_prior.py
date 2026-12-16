#!/usr/bin/env python3
"""prior.py on the 2026 repo's five documented rediscovery cases (hybrid-code-index/bench.py), against the
real corpus in lessons/. Gold is judged strictly: the lesson or experiment that answers the question, not
any file that names the experiment.

Measured 2026-12-16 with BM25 alone: 4/5 at rank 5, 5/5 at rank 10. The miss is the ITQ case
(recall-per-byte at rank 7): the query says "learn a rotation", the lesson says "fit and evaluate on the
same corpus". That vocabulary gap is what a dense arm closes; the 2026 rrf(dense, bm25) index scored 5/5.
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import prior  # noqa: E402

CASES = [
    ("About to fan out many concurrent LLM calls through a gateway for an extraction pipeline — any "
     "throughput limits I should know about?", ("te-bridges--", "phase-a-bridges--")),
    ("Planning to learn a rotation matrix on the training vectors to improve binary quantization recall.",
     ("2026:recall-per-byte", "fit-evaluate-same-corpus")),
    ("I want to compare a quantizer's bytes per vector against an uncompressed baseline — what should I count?",
     ("bekko-embedding-bench--before-charging-codec", "score-against-your-own-uncompressed")),
    ("Does truncating embedding dimensions beat quantizing them at a fixed storage budget?",
     ("bekko-embedding-bench--at-fixed-byte-budget",)),
    ("How should I pick a sample size before spending compute on a benchmark?",
     ("bekko-embedding-bench--run-power-analysis",)),
]


def rank(idx, query, gold, n=10):
    for i, (_, d) in enumerate(idx.search(query, n), 1):
        if any(g in d["id"] for g in gold):
            return i
    return None


@unittest.skipUnless((prior.ROOT / "lessons" / "2026").is_dir(), "needs the imported 2026 lessons")
class PriorRecall(unittest.TestCase):
    def test_rediscovery_recall(self):
        idx = prior.BM25(prior.corpus())
        ranks = [rank(idx, q, g) for q, g in CASES]
        self.assertGreaterEqual(sum(r is not None and r <= 5 for r in ranks), 4, ranks)
        self.assertTrue(all(r is not None for r in ranks), ranks)


if __name__ == "__main__":
    unittest.main()
