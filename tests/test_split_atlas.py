"""Search rows written by tools/split_atlas.py."""
from tools.split_atlas import search_extract


def rec(mid, sub, role="edge", value=None, base=None):
    return {"model_id": mid, "sub_area": sub, "role": role, "params_total": 1e9, "license_tier": "A", "release_date": "2026-01-01",
            "family": "f", "base_model": base, "norm_score": {sub: {"value": value}}}


def cell(mid, sub, tier, feas):
    return {"model_id": mid, "sub_area": sub, "compute_tier": tier, "feasibility": feas, "best_variant_id": None if feas == "no" else mid + "::x"}


def test_search_extract():
    atlas = {
        "records": [rec("a/one", "text.chat"), rec("a/one", "text.chat", value=50.0), rec("b/big", "speech.asr", role="reference")],
        "cells": [cell("a/one", "retrieval.embeddings", "t4", "no"), cell("a/one", "text.chat", "t4", "no"), cell("a/one", "text.chat", "t8", "fits")],
    }
    out = search_extract(atlas)
    rows = {r[0]: dict(zip(out["columns"], r)) for r in out["rows"]}
    assert len(rows) == len(out["rows"]) == 2
    one, big = rows["a/one"], rows["b/big"]
    assert [out["tasks"][i] for i in one["tasks"]] == ["text.chat", "retrieval.embeddings"]  # own task first
    assert [out["tiers"][i] for i in one["fits"]] == ["t8"]
    assert one["scored"] == 1 and big["scored"] == 0
    assert [out["tasks"][i] for i in big["tasks"]] == ["speech.asr"] and big["fits"] == []
