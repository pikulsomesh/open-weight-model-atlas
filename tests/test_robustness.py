"""Unit checks for the rank statistics in paper/robustness.py (no data files needed)."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "paper"))
import robustness as rb  # noqa: E402


def test_tau_identity_and_reversal():
    x = [1, 2, 3, 4, 5]
    assert rb.kendall_tau_b(x, x) == 1.0
    assert rb.kendall_tau_b(x, x[::-1]) == -1.0


def test_tau_b_with_ties_matches_textbook():
    # x has one tie; tau-b = (C - D) / sqrt((n0 - n1)(n0 - n2)) = (5 - 0) / sqrt(5 * 6)
    x, y = [1, 1, 2, 3], [1, 2, 3, 4]
    assert abs(rb.kendall_tau_b(x, y) - 5 / np.sqrt(30)) < 1e-12


def test_compare_top_sets():
    base = np.array([5.0, 4, 3, 2, 1])
    tau, top1, top3 = rb.compare(base, np.array([4.0, 5, 3, 2, 1]))
    assert top1 == 0.0 and top3 == 1.0 and 0 < tau < 1


def test_reference_does_not_reorder_within_metric():
    ys = [10.0, 30, 20, 50, 40]
    for kind, hib in (("accuracy", True), ("error_rate", False), ("arena_elo", True)):
        base = [rb.per_metric_score(y, 60, kind, hib) for y in ys]
        alt = [rb.per_metric_score(y, 45, kind, hib) for y in ys]
        b, a = np.array(base), np.array(alt)
        i, j = np.triu_indices(len(ys), 1)
        assert ((np.sign(b[i] - b[j]) * np.sign(a[i] - a[j])) < 0).sum() == 0
