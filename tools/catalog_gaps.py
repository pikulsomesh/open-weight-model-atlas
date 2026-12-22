"""Popular open-weight originals on the Hugging Face Hub that the atlas does not list, and why.

    python tools/catalog_gaps.py [--ids-file tools/catalog_gap_candidates.txt]

tools/recall_sweep.py starts from leaderboard rows; this starts from the Hub, so it also finds
models no leaderboard has scored. It lists (about 600 calls, run on a GitHub runner):
  * the most liked and most downloaded repos of every v1 pipeline tag;
  * the most liked repos of every publisher with >= 3 atlas models, whatever their tag;
  * the most liked repos Hub-wide, whatever their tag (untagged releases never reach a listing);
  * hand-collected ids in --ids-file.
Repackages, adapters, re-uploads and speculative-decoding drafters are left out with the ingest's
own filters. Output: docs/reports/catalog_gaps.tsv (one row per missing repo, with Hub facts for
the most liked ones) and catalog_gaps.md (counts). Nothing is added to the catalog here.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

API = "https://huggingface.co/api/models"
DRAFTER = re.compile(r"dflash|dspark|eagle-?3|speculator|medusa|-draft\b|-assistant$", re.I)
COLS = ["model_id", "status", "pipeline_tag", "likes", "downloads", "created", "seen_in", "license",
        "params_b", "weights_gb", "architecture", "library", "task_tags"]


def status_of(m: dict, *, known: set[str], v1_tags: set[str], bars: dict[str, dict], excluded) -> str:
    """in_atlas, a filter name (not a gap), or the reason an original is missing."""
    from pipeline.ingest_hf import is_adapter, is_quantized_repo, is_reupload

    mid = m["id"]
    if mid.lower() in known:
        return "in_atlas"
    if m.get("private") or m.get("disabled") or excluded(mid):
        return "excluded"
    if DRAFTER.search(mid.split("/")[-1]):
        return "drafter"
    for name, f in (("quantized", is_quantized_repo), ("adapter", is_adapter), ("reupload", is_reupload)):
        if f(m):
            return name
    tag = m.get("pipeline_tag")
    if not tag:
        return "gap:no_task_tag"
    if tag not in v1_tags:
        return "other_task"
    tc = bars[tag]
    if (m.get("downloads") or 0) < tc["min_downloads"] or (m.get("likes") or 0) < tc["min_likes"]:
        return "gap:below_bar"
    return "gap:passes_bar"


def main(argv: list[str] | None = None) -> int:
    from pipeline._env import get_key
    from pipeline.common import Http, load_config, sub_areas
    from tools.watch_releases import known_publishers

    ap = argparse.ArgumentParser()
    ap.add_argument("--atlas", default=str(ROOT / "site/data/atlas.json"))
    ap.add_argument("--ids-file", default=str(ROOT / "tools/catalog_gap_candidates.txt"))
    ap.add_argument("--out", default=str(ROOT / "docs/reports"))
    ap.add_argument("--details", type=int, default=1500, help="most liked gaps to fetch size and config for")
    a = ap.parse_args(argv)

    cfg = load_config("sources.yaml")["hf_inventory"]
    atlas = json.loads(Path(a.atlas).read_text())
    known = {r["model_id"].lower() for r in atlas["records"]}
    v1_tags = {t for sa in sub_areas(scope={"v1"}).values() for t in sa.get("hf_pipeline_tags", [])}
    bars = {t: {**cfg["defaults"], **cfg.get("per_tag", {}).get(t, {})} for t in v1_tags}
    deny = set(cfg.get("denylist", []))
    ex_authors = {x.lower() for x in cfg.get("exclude_authors", [])}
    ex_pats = [re.compile(p, re.I) for p in cfg.get("exclude_name_patterns", [])]

    def excluded(mid: str) -> bool:
        return (mid in deny or mid.split("/")[0].lower() in ex_authors
                or any(p.search(mid.split("/")[-1]) for p in ex_pats))

    http = Http(token=get_key("HF_TOKEN"), min_interval_s=cfg.get("min_interval_s", 0.35), max_age_s=0)
    seen: dict[str, dict] = {}
    where: dict[str, set[str]] = {}

    def take(label: str, params: dict) -> None:
        rows = http.get_json(API, params={"full": "true", "config": "false", "direction": "-1", **params}) or []
        for m in rows:
            seen.setdefault(m["id"], m)
            where.setdefault(m["id"], set()).add(label)

    for tag in sorted(v1_tags):
        for sort in ("likes", "downloads"):
            take(f"tag_{sort}", {"pipeline_tag": tag, "sort": sort, "limit": 1000})
    for author in sorted(known_publishers(atlas, 3)):
        take("publisher", {"author": author, "sort": "likes", "limit": 200})
    for sort in ("likes", "trendingScore", "downloads"):
        take("hub_wide", {"sort": sort, "limit": 1000})
    missing_ids = []
    ids_file = Path(a.ids_file)
    ids = [x.split("#")[0].strip() for x in ids_file.read_text().splitlines()] if ids_file.exists() else []
    for mid in filter(None, ids):
        if mid.lower() in known:
            continue
        d = seen.get(mid) or http.get_json(f"{API}/{mid}")
        if not d:
            missing_ids.append(mid)
            continue
        seen.setdefault(d["id"], d)
        where.setdefault(d["id"], set()).add("candidate")

    status = {mid: status_of(m, known=known, v1_tags=v1_tags, bars=bars, excluded=excluded) for mid, m in seen.items()}
    keep = [mid for mid, s in status.items()
            if s.startswith("gap:") or "candidate" in where[mid] or (s == "other_task" and (seen[mid].get("likes") or 0) >= 50)]
    keep.sort(key=lambda i: ("candidate" not in where[i], -(seen[i].get("likes") or 0)))
    rows = []
    for n, mid in enumerate(keep):
        m = seen[mid]
        tags = m.get("tags") or []
        row = {"model_id": mid, "status": status[mid], "pipeline_tag": m.get("pipeline_tag"), "likes": m.get("likes"),
               "downloads": m.get("downloads"), "created": (m.get("createdAt") or "")[:10],
               "seen_in": "+".join(sorted(where[mid])), "library": m.get("library_name"),
               "license": next((t[8:] for t in tags if t.startswith("license:")), None),
               "task_tags": " ".join(t for t in tags if t in v1_tags)}
        if n < a.details:
            d = http.get_json(f"{API}/{mid}", params={"blobs": "true"}) or {}
            total = (d.get("safetensors") or {}).get("total")
            size = sum(s.get("size") or 0 for s in d.get("siblings") or []
                       if s["rfilename"].endswith((".safetensors", ".bin", ".pt", ".pth", ".ckpt", ".nemo", ".onnx", ".gguf")))
            row.update(params_b=round(total / 1e9, 3) if total else None, weights_gb=round(size / 1e9, 2) if size else None,
                       architecture=",".join((d.get("config") or {}).get("architectures") or []) or None)
        rows.append(row)

    out = Path(a.out)
    with open(out / "catalog_gaps.tsv", "w", newline="") as fh:
        w = csv.DictWriter(fh, COLS, delimiter="\t", lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    lines = ["# Popular Hub models the atlas does not list", "",
             f"Repos listed: {len(seen)}. Evidence: Hub metadata only.", "", "| Status | Repos |", "|---|---|"]
    lines += [f"| {s} | {n} |" for s, n in Counter(status.values()).most_common()]
    lines += ["", "Gaps by Hub task tag:", "", "| Tag | Passes the bar | Below the bar |", "|---|---|---|"]
    by = Counter((seen[i].get("pipeline_tag"), s) for i, s in status.items())
    lines += [f"| {t} | {by[(t, 'gap:passes_bar')]} | {by[(t, 'gap:below_bar')]} |" for t in sorted(v1_tags)]
    lines += ["", "Candidate ids that do not resolve on the Hub: " + (", ".join(missing_ids) or "none"), ""]
    (out / "catalog_gaps.md").write_text("\n".join(lines))
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
