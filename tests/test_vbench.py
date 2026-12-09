"""VBench adapter: the leaderboard's Total Score formula and cell parsing."""
from pipeline.common import load_config
from pipeline.ingest_benchmarks import _vb_num, vbench_total


def _cfg(metric):
    src = next(s for s in load_config("sources.yaml")["sources"] if s["id"] == "vbench")
    return src["formula"][metric]


def test_cells_percent_and_fraction():
    assert _vb_num("96.45%") == 0.9645
    assert _vb_num(0.9645) == 0.9645
    assert _vb_num("96.45") == 0.9645
    assert _vb_num("") is None and _vb_num(float("nan")) is None


def test_total_bounds_and_weights():
    for metric in ("vbench_total", "vbench_i2v"):
        cfg = _cfg(metric)
        names = cfg["group_a"] + cfg["group_b"]
        top = {n: cfg["normalize"][n][1] for n in names}
        low = {n: cfg["normalize"][n][0] for n in names}
        assert abs(vbench_total(top, cfg)[0] - 1.0) < 1e-9
        assert abs(vbench_total(low, cfg)[0]) < 1e-9
        assert vbench_total({**top, names[0]: None}, cfg) is None


def test_t2v_quality_semantic_blend():
    cfg = _cfg("vbench_total")
    dims = {n: cfg["normalize"][n][1] for n in cfg["group_a"]} | {n: cfg["normalize"][n][0] for n in cfg["group_b"]}
    total, q, s = vbench_total(dims, cfg)
    assert (q, s) == (1.0, 0.0) and abs(total - 0.8) < 1e-9   # quality:semantic = 4:1
