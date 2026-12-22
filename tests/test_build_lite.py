"""Small home-page files written by tools/build_lite.py and read by site/lite.js."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import build_lite  # noqa: E402
import split_atlas  # noqa: E402


def js_list(name: str) -> list[str]:
    js = (ROOT / "site/lite.js").read_text()
    return re.findall(r'"([^"]+)"', re.search(rf"const {name} = \[(.*?)\];", js, re.S).group(1))


def test_columns_match_the_site():
    assert js_list("MODEL") == build_lite.MODEL_COLS
    assert js_list("FILE") == build_lite.FILE_COLS
    assert js_list("FEAS") == [*build_lite.FEAS, "unknown"]


def test_score_from_another_file_is_kept():
    def rec(v, bits, score):
        return {"id": f"org/m::{v}", "model_id": "org/m", "quant_method": "gguf" if bits < 16 else "none", "bits_per_weight": bits,
                "norm_score": {"text.chat": {"value": score, "evidence_level": "PUBLISHED" if score else "PREDICTED"}}}
    cell = {"sub_area": "text.chat", "model_id": "org/m", "compute_tier": "t1", "feasibility": "fits", "best_variant_id": "org/m::q8", "norm_score": 70.0}
    recs = [rec("original", 16, None), rec("q8", 8, None), rec("q4", 4, 70.0)]
    task = lambda *cells: {"sub_area": "text.chat", "records": recs, "cells": list(cells)}
    d, _ = build_lite.lite(task({**cell, "score_variant_id": "org/m::q4"}))
    _, _, _, files, (row,) = d["models"][0]
    assert files[row[2]][0] == "q8" and files[row[7]][0] == "q4"
    d, _ = build_lite.lite(task(cell))
    _, _, _, files, (row,) = d["models"][0]
    assert len(row) < 8 and [f[0] for f in files] == ["original", "q8"]


def test_context_tasks_match_the_site():
    js = (ROOT / "site/app.js").read_text()
    assert re.search(r"CTX_TASKS = /(.*)/;", js).group(1) == build_lite.CTX_TASKS.pattern


def test_rows_keep_every_model_and_cell(tmp_path):
    split_atlas.main(str(ROOT / "site/data/sample_atlas.json"), str(tmp_path / "atlas"))
    build_lite.main(str(tmp_path / "atlas"))
    head = json.loads((tmp_path / "atlas/head.json").read_text())
    assert "models" not in head and head["references"] and head["sub_areas"]
    for sub in head["sub_areas"].values():
        full = json.loads((tmp_path / "atlas" / sub["file"]).read_text())
        d = json.loads((tmp_path / "atlas/lite" / sub["file"]).read_text())
        assert {m[0][0] for m in d["models"]} == {r["model_id"] for r in full["records"]}
        got = {}
        for head_row, _best, _flags, files, cells in d["models"]:
            for c in cells:
                if isinstance(c, int):
                    got[head_row[0], d["tiers"][-1 - c if c < 0 else c]] = None
                else:
                    got[head_row[0], d["tiers"][c[0]]] = (f"{head_row[0]}::{files[c[2]][0]}", c[4] if len(c) > 4 else None)
        want = {(c["model_id"], c["compute_tier"]): (c["best_variant_id"], c["norm_score"])
                if c["best_variant_id"] and c["feasibility"] in ("fits", "tight") else None for c in full["cells"]}
        assert got == want
