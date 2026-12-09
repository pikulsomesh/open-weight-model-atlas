"""Unit checks for paper/decision_gain.py on hand-made candidates (no snapshot needed)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "paper"))
import decision_gain as dg


def cand(m, dl=None, rel="", params=None, speed=None):
    return {"model": m, "dl": dl, "rel": rel, "params": params, "speed": speed}


C = [cand("a", dl=10, rel="2025-01-01", params=1e9, speed=("gen_tok_s", 40.0)),
     cand("b", dl=500, rel="2024-01-01", params=3e9, speed=("gen_tok_s", 10.0)),
     cand("c", dl=None, rel="2026-01-01", params=0.5e9, speed=("gen_tok_s", 80.0))]
Q = {"a": 97.0, "b": 70.0, "c": 50.0}


def test_pickers():
    assert dg.pick("atlas", C, Q) == 97.0
    assert dg.pick("downloads", C, Q) == 70.0          # c has no download count: skipped
    assert dg.pick("newest", C, Q) == 50.0
    assert dg.pick("biggest", C, Q) == 70.0
    assert abs(dg.pick("random", C, Q) - 72.333) < 1e-2
    assert dg.pick("atlas_fast", C, Q) == 97.0         # only a is within 5 pts of the best


def test_atlas_fast_prefers_faster_near_best():
    q = dict(Q, c=95.0)
    assert dg.pick("atlas_fast", C, q) == 95.0


def test_cluster_boot_ci_brackets_mean():
    rows = [{"metric": f"m{i % 4}", "v": float(i)} for i in range(40)]
    e, lo, hi, n = dg.cluster_boot(rows, lambda r: r["v"], iters=300)
    assert n == 40 and lo <= e <= hi


def test_noise_lowers_or_keeps_atlas():
    rows = [{"qs": [100.0, 99.0, 40.0]}]
    dg.noisy_atlas(rows, 5.0, draws=500)
    assert 98.5 <= rows[0]["atlas_s5"] <= 100.0
