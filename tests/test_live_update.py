"""Unit tests for the daily live update (tools/watch_releases.py, live_ingest.py, live_locality.py)."""
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import live_ingest  # noqa: E402
import live_locality as ll  # noqa: E402
import watch_releases as wr  # noqa: E402

NOW = datetime(2026, 12, 9, tzinfo=timezone.utc)
TC = {"min_downloads": 1000, "min_likes": 10}


def repo(mid, tag="text-generation", days=3, d=0, likes=0, tags=()):
    return {"id": mid, "pipeline_tag": tag, "createdAt": (NOW - timedelta(days=days)).isoformat(),
            "downloads": d, "likes": likes, "tags": list(tags)}


def reason(m, known=()):
    return wr.filter_reason(m, known=set(known), v1_tags={"text-generation"}, excluded=lambda x: "dummy" in x,
                            now=NOW, window_days=45)


def test_filter_reason():
    assert reason(repo("org/new")) is None
    assert reason(repo("org/old"), known={"org/old"}) == "in_atlas"
    assert reason(repo("org/dummy-x")) == "excluded"
    assert reason(repo("org/x", tag="text-to-3d")) == "not_v1_tag"
    assert reason(repo("org/x", days=90)) == "not_new"
    assert reason(repo("bartowski/x-GGUF", tags=["gguf", "base_model:quantized:org/x"])) == "quantized"
    assert reason(repo("me/lora", tags=["base_model:adapter:org/x"])) == "adapter"
    assert reason(repo("unsloth/X", tags=["base_model:finetune:org/X"])) == "reupload"


def test_admit_reason():
    assert wr.admit_reason(repo("a/x", d=5000, likes=12), TC, set(), 5) == "passes_monthly_bar"
    assert wr.admit_reason(repo("a/x", d=5000, likes=2), TC, set(), 5) is None
    assert wr.admit_reason(repo("qwen/x", d=0, likes=6), TC, {"qwen"}, 5) == "known_publisher"
    assert wr.admit_reason(repo("qwen/x", d=0, likes=4), TC, {"qwen"}, 5) is None


def test_listings_and_publishers():
    cfg = {"defaults": {"min_downloads": 1, "min_likes": 1, "max_list": 10, "max_keep": 5},
           "per_tag": {"b": {"skip": True}},
           "extra_listings": [{"name": "s", "pipeline_tag": "a", "params": {"num_parameters": "min:0,max:1B",
                                                                           "sort": "downloads"}, "min_likes": 0}]}
    got = wr.listings(cfg, {"a", "b"})
    assert [g[0] for g in got] == ["a", "s"]
    assert "sort" not in got[1][1] and got[1][1]["num_parameters"] == "min:0,max:1B" and got[1][2]["min_likes"] == 0
    atlas = {"records": [{"model_id": f"Qwen/m{i}"} for i in range(3)] + [{"model_id": "x/y"}, {"model_id": "x/y"}]}
    assert wr.known_publishers(atlas, 3) == {"qwen"}


def test_merge_rows():
    old = pd.DataFrame({"model_id": ["a", "b"], "v": [1, 2]})
    new = pd.DataFrame({"model_id": ["b", "c"], "v": [20, 30]})
    got = live_ingest.merge_rows(old, new).set_index("model_id")["v"].to_dict()
    assert got == {"a": 1, "b": 20, "c": 30}
    assert live_ingest.merge_rows(old, pd.DataFrame()).equals(old)


def atlas(recs, cells=(), refs=()):
    return {"schema_version": "5", "atlas_version": "7", "records": list(recs), "cells": list(cells),
            "references": list(refs)}


def rec(mid, sub, score=1.0, sec=()):
    return {"id": f"{mid}::bf16", "model_id": mid, "sub_area": sub, "secondary_sub_areas": list(sec), "s": score}


def test_locality():
    old = atlas([rec("a", "text.chat"), rec("b", "speech.asr")],
                refs=[{"sub_area": "text.chat", "metric": "m", "reference_scope": "open_sota", "frontier": "overall",
                       "model_id": "a"}])
    # new model in text.chat moves the frontier and renormalizes a: local
    new = atlas([rec("a", "text.chat", 0.9), rec("b", "speech.asr"), rec("n", "text.chat", sec=["text.coding"])],
                refs=[{"sub_area": "text.chat", "metric": "m", "reference_scope": "open_sota",
                       "frontier": "overall", "model_id": "n"}])
    res = ll.check(old, new, {"n"})
    assert res["local"] and res["affected_sub_areas"] == ["text.chat", "text.coding"]
    assert res["changed_inside"] == {"records": 2, "references": 1}
    # a change in speech.asr is outside: not local
    new2 = atlas(new["records"][:1] + [rec("b", "speech.asr", 0.5)] + new["records"][2:], refs=new["references"])
    res2 = ll.check(old, new2, {"n"})
    assert not res2["local"] and res2["changed_outside"] == {"records": 1}
    assert "NOT LOCAL" in ll.render(res2)


def test_locality_ignores_build_stamps():
    old = atlas([{**rec("b", "speech.asr"), "sources": [{"id": "S3", "accessed": "2026-12-08"}]}],
                refs=[{"sub_area": "speech.asr", "metric": "wer", "reference_scope": "open_sota", "frontier": "overall",
                       "model_id": "b", "as_of": "2026-12-08", "previous_model_id": None}])
    new = atlas([{**rec("b", "speech.asr"), "sources": [{"id": "S3", "accessed": "2026-12-09"}]}, rec("n", "text.chat")],
                refs=[{"sub_area": "speech.asr", "metric": "wer", "reference_scope": "open_sota", "frontier": "overall",
                       "model_id": "b", "as_of": "2026-12-09", "previous_model_id": "b"}])
    assert ll.check(old, new, {"n"})["local"]


def test_locality_ignores_retrieved_at():
    rec = {"id": "x::bf16", "model_id": "x", "sub_area": "a",
           "raw_scores": {"m": {"value": 1.0, "as_of": None, "retrieved_at": "2026-12-18"}}}
    new = {**rec, "raw_scores": {"m": {"value": 1.0, "as_of": None, "retrieved_at": "2026-12-20"}}}
    assert ll.check({"records": [rec]}, {"records": [new]}, {"n"})["local"]


def test_carry_ingest_date(tmp_path):
    import json
    raw = tmp_path / "raw"; raw.mkdir()
    src = tmp_path / "raw_source.json"
    src.write_text(json.dumps({"artifact": "raw-1", "run_id": "1", "mode": "live", "date": "2026-12-19"}))
    assert live_ingest.carry_ingest_date(raw, src) is None          # live hop: date unknown
    assert not (raw / "ingest_date.txt").exists()
    src.write_text(json.dumps({"artifact": "raw-1", "run_id": "1", "mode": "data-build", "date": "2026-12-18"}))
    assert live_ingest.carry_ingest_date(raw, src) == "2026-12-18"
    src.write_text(json.dumps({"mode": "full", "date": "2026-12-25"}))
    assert live_ingest.carry_ingest_date(raw, src) == "2026-12-18"  # an existing file wins


def test_raw_ingest_date(tmp_path):
    from pipeline.common import raw_ingest_date
    assert raw_ingest_date(tmp_path) is None
    (tmp_path / "ingest_date.txt").write_text("2026-12-18\n")
    assert raw_ingest_date(tmp_path) == "2026-12-18"


def test_recently_rejected():
    led = {"a": {"last_tried": "2026-12-01"}, "b": {"last_tried": "2026-11-20"}}
    assert wr.recently_rejected(led, NOW, 14) == {"a"}
    assert wr.recently_rejected(led, NOW, 14, {"a"}) == set()     # an override was added since
    led["a"]["had_override"] = True                                # and did not help
    assert wr.recently_rejected(led, NOW, 14, {"a"}) == {"a"}


def test_locality_against_a_baseline(tmp_path, monkeypatch):
    import json

    main = atlas([rec("a", "text.chat"), rec("b", "speech.asr", 1.0)])
    base = atlas([rec("a", "text.chat"), rec("b", "speech.asr", 2.0)])       # code on main changed b
    new = atlas([rec("a", "text.chat"), rec("b", "speech.asr", 2.0), rec("n", "text.chat")])
    monkeypatch.chdir(tmp_path)

    def run(m, b, n):
        for name, x in (("m", m), ("b", b), ("n", n)):
            Path(name).write_text(json.dumps(x))
        Path("ids").write_text("n\n")
        ll.main(["--old", "b", "--new", "n", "--main", "m", "--ids", "ids", "--out", "o", "--md", "md"])
        return json.loads(Path("o").read_text())

    res = run(main, base, new)
    assert res["local"] and res["changed_by_main"] == 1 and res["lost"] == []
    gone = {**main, "records": main["records"] + [rec("c", "speech.asr")]}
    res = run(gone, base, new)
    assert not res["local"] and res["lost"] == ["c"] and "`c`" in Path("md").read_text()
