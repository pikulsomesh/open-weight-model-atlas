"""Item shards for tasks whose value is one statistic over a fixed item list (asr, rerank, t2i, edit).

A model too slow for one 6 h job runs as n jobs (models.yaml item_shards), each scoring every n-th
item. The jobs save per-item scores only; quality/merge.py joins a complete set with join() and gets
the value and 95% CI one job would have given. (TTS and cloning have their own join in run_tts.py.)
"""
from __future__ import annotations

from quality.common import bootstrap_ci, mean_ci
from quality.run_tts import item_shard  # noqa: F401 - "k/n" parser shared by all sharded tasks
from quality.textnorm import corpus_wer


def aggregate(agg: str, per_item: list[dict]) -> tuple[float, list[float]]:
    """(value, 95% CI). Items must be in list order, because the bootstrap resamples positions."""
    if agg == "corpus_wer":
        pairs = [(x["errors"], x["words"]) for x in per_item]
        return corpus_wer(pairs), bootstrap_ci(len(pairs), lambda idx: corpus_wer(pairs, idx))
    if agg == "suite_ndcg":
        from quality.run_rerank import suite_ci, suite_value

        per_ds: dict[str, list[float]] = {}
        for x in per_item:
            per_ds.setdefault(x["ds"], []).append(x["ndcg10"])
        return suite_value(per_ds), suite_ci(per_ds)
    if agg.startswith("mean:"):
        return mean_ci([x[agg[5:]] for x in per_item])
    raise ValueError(f"unknown aggregate {agg}")


def finish(res, *, agg: str, per_item: list[dict], n_total: int, shard: tuple[int, int], row: dict) -> None:
    """Write the row of a whole job, or the partial of one shard. `row` = Result.add arguments
    without value, ci95, n and items; each item carries its list position in `idx`."""
    k, n = shard
    if n > 1:
        res.partial(kind="stat", agg=agg, record_id=row["record_id"], model_id=row["model_id"], shard=k, n_shards=n,
                    n_total=n_total, settings=row["settings"], row=row, per_item=per_item,
                    machine_id=res.data["machine_id"], run_url=res.data["run_url"], measured_by=measured_by())
        return
    value, ci = aggregate(agg, per_item)
    res.add(value=value, ci95=ci, n=len(per_item), items=per_item, **row)


def measured_by() -> str:
    import os

    return "project" if os.environ.get("GITHUB_ACTIONS") == "true" else "community"


def join(parts: list[dict]) -> tuple[dict | None, list[dict], str]:
    """Partials of one model, ordered by shard -> (make_row arguments, items, error)."""
    p0 = parts[0]
    per_item = sorted((x for p in parts for x in p["per_item"]), key=lambda x: x["idx"])
    if len(per_item) != p0["n_total"] or len({x["idx"] for x in per_item}) != len(per_item):
        return None, [], f"shards cover {len(per_item)} items, expected {p0['n_total']}"
    value, ci = aggregate(p0["agg"], per_item)
    extra = dict(p0["row"].get("extra") or {})
    for key in ("eval_wall_s", "gen_wall_s", "missing", "truncated_docs"):  # job totals add up over shards
        if key in extra:
            extra[key] = round(sum((p["row"].get("extra") or {}).get(key, 0) for p in parts), 1)
    if p0["agg"] == "suite_ndcg":
        ds = {x["ds"] for x in per_item}
        extra["per_dataset"] = {d: round(mean_ci([x["ndcg10"] for x in per_item if x["ds"] == d])[0], 5) for d in sorted(ds)}
    extra |= {"item_shards": len(parts), "shard_runs": sorted({p["run_url"] for p in parts})}
    return p0["row"] | {"value": value, "ci95": ci, "n": len(per_item), "extra": extra}, per_item, ""
