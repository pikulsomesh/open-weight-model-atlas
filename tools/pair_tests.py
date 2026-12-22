"""Which of two models did better on the Atlas's own tests, item by item. Used by the compare page (site/compare.js).

    python3 tools/pair_tests.py site/data/atlas.json _site/data/pair_tests.json

Both models ran on the same items, so their difference is tested on those items (paired bootstrap, tools/close_calls.py).
That is sharper than looking at whether two separate margins of error overlap.
Output per metric: `models`, and `lead`, a lower triangle where lead[i][j] (j < i) is the 95% interval of how much
better model i is than model j. Better is always positive, also for error rates. An interval that includes zero means
the test does not separate the two. Full-precision models only; all values are MEASURED.
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import close_calls as cc  # noqa: E402


def build(atlas, folder=cc.ITEMS):
    scored = {(m, r["model_id"]) for r in atlas["records"] for m in r.get("raw_scores") or {}}
    out = {}
    for prefix, metric, fields, sign, scale in cc.TASKS.values():
        rows = {k: v for k, v in cc.load(prefix, metric, fields, folder).items() if (metric, k.split("::")[0]) in scored}
        if len(rows) < 2:
            continue
        ids, n, _, boot = cc.resample(rows, sign, scale)
        lead = [[]]
        for i in range(1, len(ids)):
            lo, hi = np.percentile(boot[i] - boot[:i], [2.5, 97.5], axis=1)
            lead.append([[round(float(a), 4), round(float(b), 4)] for a, b in zip(lo, hi)])
        out[metric] = {"items": n, "models": [i.split("::")[0] for i in ids], "lead": lead}
    return out


if __name__ == "__main__":
    src, dst = sys.argv[1:3]
    res = build(json.load(open(src)))
    Path(dst).write_text(json.dumps(res, separators=(",", ":")) + "\n")
    print("pair tests:", {m: len(v["models"]) for m, v in res.items()}, f"{Path(dst).stat().st_size / 1e3:.0f} kB")
