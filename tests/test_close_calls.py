"""Unit tests for tools/close_calls.py: which small models a test cannot separate from the best one."""
import gzip
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import close_calls as cc  # noqa: E402


def write(folder, errors):
    """One speech result file; errors = {model id: wrong words per clip}, every clip has 10 words."""
    with gzip.open(folder / "asr_test.jsonl.gz", "wt") as f:
        for mid, errs in errors.items():
            items = [{"id": str(k), "errors": e, "words": 10} for k, e in enumerate(errs)]
            f.write(json.dumps({"record_id": f"{mid}::f32", "librispeech_clean_wer": items}) + "\n")


def atlas(params, scored=None):
    return {"records": [{"model_id": m, "sub_area": "speech.asr", "params_total": p,
                         "raw_scores": {"librispeech_clean_wer": {}} if scored is None or m in scored else {}} for m, p in params.items()]}


ERR = {"o/best": [0, 1] * 100, "o/near": [1, 0] * 99 + [1, 1], "o/bad": [5, 6] * 100, "o/half": [1, 0] * 99 + [1, 1]}
PARAMS = {"o/best": 4e9, "o/near": 1e9, "o/bad": 1e8, "o/half": 2e9}


def test_only_small_models_that_cannot_be_separated(tmp_path):
    write(tmp_path, ERR)
    r = cc.build(atlas(PARAMS), tmp_path)["speech.asr"]
    assert r["best"] == "o/best" and r["items"] == 200
    assert [c["id"] for c in r["close"]] == ["o/near"]     # o/bad is clearly worse, o/half is not small enough
    c = r["close"][0]
    assert c["times_smaller"] == 4 and c["ci"][0] <= 0 < c["worse_by"] < c["ci"][1]


def test_models_without_a_published_score_are_ignored(tmp_path):
    write(tmp_path, ERR)
    r = cc.build(atlas(PARAMS, scored={"o/near", "o/bad"}), tmp_path)["speech.asr"]
    assert r["best"] == "o/near" and r["close"] == []
