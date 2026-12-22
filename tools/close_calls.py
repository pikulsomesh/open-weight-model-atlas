"""Small models the Atlas's own test could not tell apart from the best one. Used by the note under the top picks.

    python3 tools/close_calls.py site/data/atlas.json _site/data/close_calls.json

For tasks where the quality harness keeps one result per test item (data/measured/quality/items), every full-precision
model is compared with the best-scoring one on the same items. The items are redrawn with replacement 4,000 times; if the
95% interval of the difference includes zero, the test does not separate the two models. That is "too close to call on
this test", not proof that they are equal, so the difference and its interval are written out with each model.
Only models the given atlas file shows with a score on that test are used. All values are MEASURED.
"""
import collections
import glob
import gzip
import json
import sys
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
ITEMS = REPO / "data/measured/quality/items"
FULL = {"original", "f32", "f16", "bf16"}   # unquantized files
MIN_RATIO = 2.5                             # list only models at least this many times smaller than the best
DRAWS = 4000
# task: item file prefix, metric key, item fields (value, weight), direction (+1 higher is better), scale of the difference
TASKS = {
    "speech.asr": ("asr", "librispeech_clean_wer", ("errors", "words"), -1, 100),
    "retrieval.reranking": ("rerank", "rerank_ndcg10", ("ndcg10", None), 1, 1),
    "vision.segmentation": ("seg", "coco_box_miou", ("iou", None), 1, 1),
}


def load(prefix, metric, fields, folder=ITEMS):
    """{record id: {(dataset, item id): (value, weight)}}; later runs re-export earlier rows, so the first one is kept."""
    out = {}
    for f in sorted(glob.glob(str(folder / f"{prefix}_*.jsonl.gz"))):
        with gzip.open(f, "rt") as fh:
            for line in fh:
                r = json.loads(line)
                rid = r["record_id"]
                if rid in out or metric not in r or rid.startswith("_") or rid.split("::")[1] not in FULL:
                    continue
                val, w = fields
                out[rid] = {(i.get("ds", ""), i["id"]): (i[val], i[w] if w else 1) for i in r[metric]}
    return out


def resample(rows, sign, scale, seed=0, draws=DRAWS):
    """Record ids, item count, each record's score, and its score on every redraw of the shared items (records x draws)."""
    ids = sorted(rows)
    # Items every model has; a model that ran on other items cannot be paired.
    size = collections.Counter(len(rows[i]) for i in ids).most_common(1)[0][0]
    ids = [i for i in ids if len(rows[i]) == size]
    items = sorted(set.intersection(*(set(rows[i]) for i in ids)))
    v = np.array([[rows[i][k][0] for k in items] for i in ids], float)
    w = np.array([rows[ids[0]][k][1] for k in items], float)
    ds = np.array([k[0] for k in items])
    groups = [np.where(ds == g)[0] for g in sorted(set(ds))]

    def score(counts):   # counts: draws x items -> records x draws; datasets weigh the same
        return sign * scale * np.mean([(v[:, g] @ counts[:, g].T) / (counts[:, g] @ w[g]) for g in groups], axis=0)

    point = score(np.ones((1, len(items))))[:, 0]
    rng = np.random.default_rng(seed)
    counts = np.zeros((draws, len(items)))
    for g in groups:
        counts[:, g] = rng.multinomial(len(g), np.full(len(g), 1 / len(g)), size=draws)
    return ids, len(items), point, score(counts)


def compare(rows, sign, scale, seed=0, draws=DRAWS):
    """Best record and, per record, the deficit to it with a 95% interval (paired bootstrap over items)."""
    ids, n, point, boot = resample(rows, sign, scale, seed, draws)
    b = int(point.argmax())
    lo, hi = np.percentile(boot[b] - boot, [2.5, 97.5], axis=1)
    return ids[b], n, {i: (point[b] - point[k], lo[k], hi[k]) for k, i in enumerate(ids) if k != b}


def build(atlas, folder=ITEMS):
    params = {(r["sub_area"], r["model_id"]): r.get("params_total") for r in atlas["records"]}
    scored = {(r["sub_area"], m, r["model_id"]) for r in atlas["records"] for m in r.get("raw_scores") or {}}
    out = {}
    for task, (prefix, metric, fields, sign, scale) in TASKS.items():
        rows = {k: v for k, v in load(prefix, metric, fields, folder).items()
                if params.get((task, k.split("::")[0])) and (task, metric, k.split("::")[0]) in scored}
        if len(rows) < 2:
            continue
        best, n, diffs = compare(rows, sign, scale)
        size = lambda rid: params[(task, rid.split("::")[0])]
        close = [{"id": rid.split("::")[0], "times_smaller": round(size(best) / size(rid), 1),
                  "worse_by": round(d, 4), "ci": [round(lo, 4), round(hi, 4)]}
                 for rid, (d, lo, hi) in diffs.items() if lo <= 0 and size(best) / size(rid) >= MIN_RATIO]
        out[task] = {"metric": metric, "items": n, "models": len(rows), "best": best.split("::")[0], "evidence_level": "MEASURED",
                     "close": sorted(close, key=lambda c: -c["times_smaller"])}
    return out


if __name__ == "__main__":
    src, dst = sys.argv[1:3]
    res = build(json.load(open(src)))
    Path(dst).write_text(json.dumps(res, indent=1) + "\n")
    print({k: (v["best"], len(v["close"])) for k, v in res.items()})
