"""Unit tests for tools/pair_tests.py: item-by-item comparison of every pair of models."""
import gzip
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import pair_tests  # noqa: E402


def test_direction_and_ties(tmp_path):
    errs = {"o/bad": [5, 6] * 100, "o/good": [0, 1] * 100, "o/same": [1, 0] * 100, "o/unscored": [0, 0] * 100}
    with gzip.open(tmp_path / "asr_t.jsonl.gz", "wt") as f:
        for mid, e in errs.items():
            items = [{"id": str(k), "errors": x, "words": 10} for k, x in enumerate(e)]
            f.write(json.dumps({"record_id": f"{mid}::f32", "librispeech_clean_wer": items}) + "\n")
    atlas = {"records": [{"model_id": m, "raw_scores": {"librispeech_clean_wer": {}}} for m in errs if m != "o/unscored"]}
    t = pair_tests.build(atlas, tmp_path)["librispeech_clean_wer"]
    assert t["models"] == ["o/bad", "o/good", "o/same"] and t["items"] == 200
    lead = t["lead"]
    assert [len(r) for r in lead] == [0, 1, 2]
    assert lead[1][0][0] > 0          # fewer errors = better = positive
    assert lead[2][1][0] <= 0 <= lead[2][1][1]  # same error rate: not separated
