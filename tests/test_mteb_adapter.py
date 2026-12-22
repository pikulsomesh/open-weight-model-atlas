"""MTEB adapter: shard files are discovered from the dataset listing, whatever their count."""
import io

import pandas as pd

from pipeline.common import load_config
from pipeline.ingest_benchmarks import adapter_mteb


class FakeHttp:
    def __init__(self, shards: dict[str, bytes]):
        self.shards = shards
        self.fetched: list[str] = []

    def get_json(self, url, **kw):
        assert url.endswith("/api/datasets/mteb/results/tree/main/data")
        return [{"type": "file", "path": p} for p in self.shards] + [{"type": "file", "path": "data/README.md"}]

    def get(self, url, **kw):
        path = url.split("/resolve/main/", 1)[1]
        self.fetched.append(path)
        return self.shards.get(path)


def _shard(src, model, score):
    rows = [{"model_name": model, "model_revision": "r1", "task_name": t, "split": "test",
             "language": ["eng-Latn"], "subset": sub or "default", "score": score,
             "experiments": None, "is_public": True} for t, sub in src["pinned_tasks"]]
    buf = io.BytesIO()
    pd.DataFrame(rows).to_parquet(buf)
    return buf.getvalue()


def test_four_shards_all_read():
    src = next(s for s in load_config("sources.yaml")["sources"] if s["id"] == "mteb_results")
    shards = {f"data/train-0000{i}-of-00004.parquet": _shard(src, f"org/model-{i}", 0.5 + i / 100)
              for i in range(4)}
    http = FakeHttp(shards)
    rows = adapter_mteb(http, src)
    assert sorted(http.fetched) == sorted(shards)
    assert len(rows) == 4
    assert {r["source_model"] for r in rows} == {f"org/model-{i}" for i in range(4)}


def test_results_split_over_revisions_are_joined():
    src = next(s for s in load_config("sources.yaml")["sources"] if s["id"] == "mteb_results")
    df = pd.read_parquet(io.BytesIO(_shard(src, "org/split", 0.5)))
    df.loc[:30, "model_revision"] = "abc"                       # 31 tasks under a named revision
    df.loc[31:, ["model_revision", "score"]] = ["no_revision_available", 0.9]   # the other 10 without one
    extra = df.iloc[:1].assign(model_revision="external", score=0.1)            # a duplicate of a task abc has
    partial = df.iloc[:40].assign(model_name="org/partial")                     # one task missing: still left out
    buf = io.BytesIO()
    pd.concat([df, extra, partial]).to_parquet(buf)
    rows = adapter_mteb(FakeHttp({"data/train-00000-of-00001.parquet": buf.getvalue()}), src)
    assert [r["source_model"] for r in rows] == ["org/split"]
    assert abs(rows[0]["value"] - (31 * 0.5 + 10 * 0.9) / 41) < 1e-9
    assert rows[0]["settings"].endswith("revisions joined per task: abc (31), no_revision_available (10)")
    assert rows[0]["settings"].startswith(src["canonical_settings"]["mteb_mean"] + ";")
