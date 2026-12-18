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
