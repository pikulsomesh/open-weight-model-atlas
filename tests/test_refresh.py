"""Unit tests for the monthly-refresh helpers (tools/refresh_new_models.py, refresh_changelog.py)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import refresh_changelog  # noqa: E402
import refresh_new_models as rn  # noqa: E402


def cat(*ms):
    return {"generated_at": "x", "models": [{"model_id": m, "sub_area": s, "hf_downloads": d} for m, s, d in ms]}


def test_pick_new_only_and_backfill():
    old = cat(("a", "text.chat", 5), ("b", "speech.asr", 9))
    new = cat(("a", "text.chat", 5), ("b", "speech.asr", 9), ("c", "text.chat", 1), ("d", "speech.asr", 7))
    got, left = rn.pick(new, old, measured={"c"}, backfill=False, cap=10)
    assert [m["model_id"] for m in got] == ["d"] and left == 0
    got, left = rn.pick(new, old, measured=set(), backfill=True, cap=2)
    assert [m["model_id"] for m in got] == ["b", "d"] and left == 2  # by downloads, capped
    got, _ = rn.pick(new, old, measured=set(), backfill=True, cap=9, subs=rn.QUALITY_SUBS)
    assert {m["model_id"] for m in got} == {"b", "d"}


def test_speed_runnable():
    assert rn.speed_runnable({"sub_area": "speech.asr"})
    assert not rn.speed_runnable({"sub_area": "audio.understanding"})
    assert not rn.speed_runnable({"sub_area": "text.chat", "variants": []})
    assert rn.speed_runnable({"sub_area": "text.chat", "variants": [{"format": "gguf", "repo": "bartowski/x"}]})


def test_main_writes_catalogs(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "old.json").write_text(json.dumps(cat(("a", "text.chat", 5))))
    (tmp_path / "new.json").write_text(json.dumps(cat(("a", "text.chat", 5), ("z", "speech.tts", 3))))
    assert rn.main(["--old", "old.json", "--new", "new.json", "--out", "o"]) == 0
    s = json.loads((tmp_path / "o/new_models.json").read_text())
    assert s["added"] == ["z"] and s["speed"] == ["z"] and s["quality"] == ["z"]
    assert json.loads((tmp_path / "o/catalog_speed.json").read_text())["generated_at"] == "x"


def test_changelog(tmp_path):
    def atlas(ts, recs):
        return {"generated_at": ts, "records": [
            {"model_id": m, "role": "edge", "sub_area": "text.chat", "norm_score": {"text.chat": {"value": v}}}
            for m, v in recs]}
    (tmp_path / "o.json").write_text(json.dumps(atlas("t0", [("a", 0.5)])))
    (tmp_path / "n.json").write_text(json.dumps(atlas("t1", [("a", 0.5), ("b", 0.9)])))
    out = tmp_path / "cl.md"
    refresh_changelog.main(["--old-atlas", str(tmp_path / "o.json"), "--new-atlas", str(tmp_path / "n.json"),
                            "--date", "2027-01-02", "--out", str(out)])
    text = out.read_text()
    assert "| edge models | 1 | 2 | +1 |" in text
    assert "`b` (text.chat)" in text and "| text.chat | `a` (0.5) | `b` (0.9) |" in text


def test_only_ids(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "old.json").write_text(json.dumps(cat(("a", "text.chat", 5))))
    (tmp_path / "new.json").write_text(json.dumps(cat(("a", "text.chat", 5), ("y", "speech.tts", 3),
                                                      ("z", "speech.tts", 3))))
    (tmp_path / "ids.txt").write_text("z\n")
    assert rn.main(["--old", "old.json", "--new", "new.json", "--out", "o", "--only-ids", "ids.txt"]) == 0
    s = json.loads((tmp_path / "o/new_models.json").read_text())
    assert s["speed"] == ["z"] and s["quality"] == ["z"]
    assert s["added"] == ["y", "z"] and s["removed"] == [] and s["catalog_new"] == 3
