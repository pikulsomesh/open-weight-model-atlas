"""Per-model shards written by tools/split_atlas.py and read by site/modeldata.js."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import split_atlas  # noqa: E402


def test_shard_of_is_fnv1a():
    # Published FNV-1a 32-bit vectors: "" -> 811c9dc5, "a" -> e40c292c, "foobar" -> bf9cf968.
    assert [split_atlas.shard_of(s) for s in ("", "a", "foobar")] == ["c5", "2c", "68"]


def test_shard_count_matches_the_site():
    js = (ROOT / "site/modeldata.js").read_text()
    assert int(re.search(r"N_SHARDS = (\d+)", js).group(1)) == split_atlas.N_MODEL_SHARDS


def test_every_model_lands_whole_in_its_shard(tmp_path):
    src = ROOT / "site/data/sample_atlas.json"
    split_atlas.main(str(src), str(tmp_path / "atlas"))
    atlas = json.loads(split_atlas.REPO_URL.sub("repo:", src.read_text()))
    assert len(list((tmp_path / "models").glob("*.json"))) == split_atlas.N_MODEL_SHARDS
    index = json.loads((tmp_path / "atlas/index.json").read_text())
    ids = {r["model_id"] for r in atlas["records"]}
    assert {m[0] for m in index["models"]} == ids and len(index["models"]) == len(ids)
    for mid in ids:
        got = json.loads((tmp_path / f"models/{split_atlas.shard_of(mid)}.json").read_text())[mid]
        assert got["records"] == [r for r in atlas["records"] if r["model_id"] == mid]
        assert got["cells"] == [c for c in atlas["cells"] if c["model_id"] == mid]
