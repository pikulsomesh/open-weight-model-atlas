"""Pick which recall-sweep finds join the catalog (reads raw/recall_sweep.tsv from the same run + site/data/atlas.json).

The sweep finds thousands of open repos that some leaderboard scored but the catalog lacks, mostly
Open LLM Leaderboard fine-tunes and timm ImageNet checkpoints. Adding all of them would bury the
atlas in near-duplicates, so a find is proposed only when it matters to a reader:

  edge (fits 16 GB):  on IFEval and ImageNet top-1 (thousands of community merges and checkpoints)
                      it needs a top-TOP_EDGE rank and >= POP_LIKES likes, or >= CROWDED_LIKES likes;
                      elsewhere it would rank in the top TOP_EDGE edge models on one of its metrics, or score
                      within NEAR of the best edge model; popular repos (likes >= POP_LIKES or
                      downloads >= POP_DL) also qualify on metrics with few scored models
                      (everything except IFEval and ImageNet top-1, where thousands exist)
  reference (> edge): it scores at or above the current best open model on a metric (it would move
                      the frontier the edge is compared against), or within NEAR of it
Identity: id-keyed sources (the leaderboard names the repo) are trusted; display-name finds are
kept only on an exact name match from a repo with real use, never a fuzzy match, and never test
fixtures (tiny-random/...). Gated repos are skipped. Fuzzy and dropped finds stay in the sweep TSV.

    python tools/recall_select.py   -> docs/reports/recall_selected.tsv, prints a YAML allowlist block
"""
from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
TOP_EDGE, NEAR, POP_LIKES, POP_DL = 15, 0.05, 10, 1000
CROWDED = {"ifeval", "imagenet_top1"}
CROWDED_LIKES = 100
# Hand-checked wrong identities among exact display-name finds (2026-12-09)
REJECT = {
    "Yntec/Luma": "VBench 'Luma' is Luma AI's closed video model; this repo is a Stable Diffusion checkpoint",
    "vinguyen0891/Vivy-R-Vision-3B-GGUF": "GGUF repackage with no parameter count; not a video generator",
    "glenn2/LFG-3": "VoiceBench 'LFG-3' row; this repo's card does not identify it as that system",
}
JUNK_AUTHORS = {"tiny-random", "hf-internal-testing", "trl-internal-testing", "optimum-internal-testing"}


def scale(metric_unit: str, v: float) -> float:
    if metric_unit == "fraction" and v > 1.5:
        return v / 100
    if metric_unit == "percent" and v <= 1.0:
        return v * 100
    return v


def main() -> int:
    full = ROOT / "raw/recall_sweep.tsv"      # the committed report has no scores for some sources
    if not full.exists():
        print("raw/recall_sweep.tsv is missing (no sweep in this run); recall_selected.tsv stays as it is", file=sys.stderr)
        return 0
    d = pd.read_csv(full, sep="\t")
    atlas = json.load(open(ROOT / "site/data/atlas.json"))
    pool: dict[str, dict[str, tuple[float, str]]] = collections.defaultdict(dict)
    units: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for r in atlas["records"]:
        for m, s in (r.get("raw_scores") or {}).items():
            if s.get("evidence_level") == "PUBLISHED" and s.get("value") is not None:
                units[m][s.get("unit")] += 1
                pool[m].setdefault(r["model_id"], (s["value"], s.get("unit"), r["role"]))
    major = {m: c.most_common(1)[0][0] for m, c in units.items()}
    edge_vals = {m: sorted((scale(major[m], v) for v, _u, role in xs.values() if role == "edge"), reverse=True)
                 for m, xs in pool.items()}
    all_best = {m: max(scale(major[m], v) for v, _u, _r in xs.values()) for m, xs in pool.items()}

    f = d[(d.status == "found") & ~d.in_catalog.astype(bool)].copy()
    out = []
    for r in f.itertuples():
        author = str(r.hf_id).split("/")[0].lower()
        if author in JUNK_AUTHORS or r.hf_id in REJECT or any(
                t in str(r.hf_id).lower() for t in ("-gguf", "-awq", "-gptq", "-mlx", "-fp8")):
            continue
        named = r.how != "hf_id"
        if named and (str(r.how).startswith("fuzzy") or ((r.likes or 0) < 5 and (r.downloads or 0) < 1000)):
            continue
        why = []
        for kv in str(r.scores).split("; "):
            if "=" not in kv:
                continue
            m, v = kv.split("=")
            if m not in major:
                continue
            v = scale(major[m], float(v))
            ev = edge_vals.get(m, [])
            likes = r.likes if r.likes == r.likes else 0
            if r.role == "edge" and m in CROWDED:
                # thousands of community merges top IFEval / ImageNet: only repos people use
                rank = 1 + sum(x > v for x in ev)
                if (rank <= TOP_EDGE and likes >= POP_LIKES) or likes >= CROWDED_LIKES:
                    why.append(f"{m}: edge rank {rank}/{len(ev) + 1}, {int(likes)} likes")
            elif r.role == "edge":
                rank = 1 + sum(x > v for x in ev)
                if rank <= TOP_EDGE:
                    why.append(f"{m}: edge rank {rank}/{len(ev) + 1}")
                elif ev and v >= ev[0] * (1 - NEAR):
                    why.append(f"{m}: within {NEAR:.0%} of best edge")
                elif m not in CROWDED and ((r.likes or 0) >= POP_LIKES or (r.downloads or 0) >= POP_DL):
                    why.append(f"{m}: popular ({int(r.likes or 0)} likes)")
            elif r.role == "reference" and v >= all_best[m] * (1 - NEAR):
                why.append(f"{m}: {'above' if v > all_best[m] else 'near'} current best open model")
        if why:
            out.append({"hf_id": r.hf_id, "role": r.role, "source": r.source, "source_model": r.source_model,
                        "how": r.how, "params_b": r.params_b, "pipeline_tag": r.pipeline_tag,
                        "license": r.license, "created": r.created, "likes": r.likes,
                        "downloads": r.downloads, "why": "; ".join(why)})
    sel = pd.DataFrame(out).drop_duplicates("hf_id")
    sel = sel.sort_values(["role", "source", "hf_id"])
    sel.to_csv(ROOT / "docs/reports/recall_selected.tsv", sep="\t", index=False)
    print(sel.groupby(["role", "source"]).size().to_string(), file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
