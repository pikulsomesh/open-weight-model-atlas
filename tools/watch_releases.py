"""Daily check of the Hugging Face Hub for new model releases the atlas should add now.

    python tools/watch_releases.py --atlas site/data/atlas.json --out refresh/watch [--force-ids a/b,c/d]

Why polling and not webhooks: Hub webhooks watch named repos, users or organizations only
(a Hub-wide "every new model" feed is not self-serve), each webhook is capped at 1,000
triggers a day, and a webhook needs a public HTTPS endpoint, which GitHub Actions does not
have (repository_dispatch needs an Authorization header that Hub webhooks cannot send).
So the live update is a daily scheduled poll on Actions; see docs/live_updates.md.

What it lists (Hub list API, about 400 calls a day):
  * every listing of a full (weekly) ingest (one per v1 pipeline tag, plus the parameter-range
    slices in config/sources.yaml extra_listings), twice: the newest repos (sort=createdAt)
    and the trending ones (sort=trendingScore);
  * the newest repos of every author that already has >= watch.fast_lane_min_models models
    in the atlas (known publishers).

A listed repo is ADMITTED when all of these hold:
  * it is not already in the atlas and was created within watch.window_days;
  * its pipeline tag belongs to a v1 sub-area; it is not private, disabled, excluded,
    a quantized repackage, an adapter or a same-name re-upload (the ingest's own filters);
  * its weight files are not, byte for byte, those of a cataloged model (SHA-256 from the Hub against
    data/lineage/hub.jsonl), unless it is older than that model or on the allowlist;
  * it passes the same download and like bars the full ingest applies to that listing,
    or it comes from a known publisher and has >= watch.fast_lane_min_likes likes.
So a release enters on the day it crosses the bar the full refresh would apply to it
(known publishers: within hours). Ids on hf_inventory.allowlist that are not in the atlas
are admitted whatever their age or popularity (watch.max_allowlist a day), and --force-ids
admits ids as given (manual runs). Admitted models are capped (watch.max_admit; forced, then
allowlist, then by likes). A model that qualified but that the build left out (no size, no usable
task) is skipped for watch.retry_days, so it does not keep a place from a new release.

Outputs: <out>/watch.json (admitted, near-misses, listing counts) and <out>/admitted.txt.
Evidence: Hub metadata only (PUBLISHED); nothing is scored here. Tests: tests/test_live_update.py.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pipeline.atlas_file import present  # noqa: E402

WATCH_DEFAULTS = {"window_days": 45, "newest_limit": 1000, "trending_limit": 1000,
                  "author_limit": 100, "fast_lane_min_models": 3, "fast_lane_min_likes": 5,
                  "max_admit": 150, "max_allowlist": 100, "retry_days": 14}


def parse_time(s: str | None) -> datetime | None:
    if not s:
        return None
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        return None


def pd_ids(path: Path) -> list[str]:
    import csv

    with open(path, newline="") as fh:
        return [r["model_id"] for r in csv.DictReader(fh) if r.get("model_id")]


def listings(cfg: dict, tags: set[str]) -> list[tuple[str, dict, dict]]:
    """(label, base params, thresholds) for every listing of the full ingest, without its sort."""
    out = []
    for tag in sorted(tags):
        tc = {**cfg["defaults"], **cfg.get("per_tag", {}).get(tag, {})}
        if not tc.get("skip"):
            out.append((tag, {"pipeline_tag": tag}, tc))
    for ex in cfg.get("extra_listings", []):
        tc = {**cfg["defaults"], **{k: v for k, v in ex.items() if k not in ("name", "params")}}
        params = {k: v for k, v in ex.get("params", {}).items() if k != "sort"}
        out.append((ex["name"], {"pipeline_tag": ex["pipeline_tag"], **params}, tc))
    return out


def known_publishers(atlas: dict, min_models: int) -> set[str]:
    n = Counter()
    for mid in {r["model_id"] for r in atlas.get("records", [])}:
        n[mid.split("/")[0].lower()] += 1
    return {a for a, c in n.items() if c >= min_models}


def filter_reason(m: dict, *, known: set[str], v1_tags: set[str], excluded, now: datetime,
                  window_days: int) -> str | None:
    """Why a listed repo can not be admitted (None = eligible, thresholds not checked yet)."""
    from pipeline.helper_repos import helper_kind
    from pipeline.ingest_hf import is_adapter, is_quantized_repo, is_reupload

    mid = m["id"]
    if mid in known:
        return "in_atlas"
    if m.get("private") or m.get("disabled") or excluded(mid):
        return "excluded"
    if m.get("pipeline_tag") not in v1_tags:
        return "not_v1_tag"
    created = parse_time(m.get("createdAt"))
    if created and created < now - timedelta(days=window_days):
        return "not_new"
    if is_quantized_repo(m):
        return "quantized"
    if is_adapter(m):
        return "adapter"
    if helper_kind(mid):
        return "helper"
    if is_reupload(m):
        return "reupload"
    return None


def recently_rejected(ledger: dict, now: datetime, retry_days: int, overrides: set[str] = frozenset()) -> set[str]:
    """Ids the build left out less than retry_days ago (data/live/not_added.json), except those that
    got an entry in curated/model_overrides.yaml since."""
    cut = (now - timedelta(days=retry_days)).date().isoformat()
    return {m for m, e in ledger.items()
            if e.get("last_tried", "") > cut and not (m in overrides and not e.get("had_override"))}


def admit_reason(m: dict, tc: dict, fast: set[str], fast_min_likes: int) -> str | None:
    d, lk = m.get("downloads") or 0, m.get("likes") or 0
    if d >= tc["min_downloads"] and lk >= tc["min_likes"]:
        return "passes_monthly_bar"
    if m["id"].split("/")[0].lower() in fast and lk >= fast_min_likes:
        return "known_publisher"
    return None


def main(argv: list[str] | None = None) -> int:
    from pipeline._env import get_key
    from pipeline.common import CURATED, Http, load_config, load_yaml, sub_areas
    from pipeline.duplicates import KnownWeights, weight_files

    ap = argparse.ArgumentParser()
    ap.add_argument("--atlas", default="site/data/atlas.json")
    ap.add_argument("--out", required=True)
    ap.add_argument("--inventory", default="docs/project-knowledge/20_model_inventory.csv",
                    help="ids the last ingest fetched (allowlist ids found here are not re-added)")
    ap.add_argument("--lineage", default="data/lineage/hub.jsonl", help="weight-file hashes of the cataloged models")
    ap.add_argument("--ledger", default="data/live/not_added.json",
                    help="models the build left out before (tools/live_not_added.py), skipped for watch.retry_days")
    ap.add_argument("--force-ids", default="", help="comma-separated model ids to admit as is")
    ap.add_argument("--max-admit", type=int, default=None)
    a = ap.parse_args(argv)

    src = load_config("sources.yaml")
    cfg = src["hf_inventory"]
    w = {**WATCH_DEFAULTS, **(src.get("watch") or {})}
    if a.max_admit is not None:
        w["max_admit"] = a.max_admit
    atlas = json.loads(Path(a.atlas).read_text()) if present(Path(a.atlas)) else {"records": []}
    known = {r["model_id"] for r in atlas.get("records", [])}
    fast = known_publishers(atlas, w["fast_lane_min_models"])
    v1_tags = {t for sa in sub_areas(scope={"v1"}).values() for t in sa.get("hf_pipeline_tags", [])}
    deny = set(cfg.get("denylist", []))
    ex_authors = {x.lower() for x in cfg.get("exclude_authors", [])}
    ex_pats = [re.compile(p, re.I) for p in cfg.get("exclude_name_patterns", [])]

    def excluded(mid: str) -> bool:
        return (mid in deny or mid.split("/")[0].lower() in ex_authors
                or any(p.search(mid.split("/")[-1]) for p in ex_pats))

    now = datetime.now(timezone.utc)
    led = Path(a.ledger)
    overrides = {o["model_id"] for o in (load_yaml(CURATED / "model_overrides.yaml") or {}).get("overrides") or []}
    rejected = recently_rejected(json.loads(led.read_text()) if led.exists() else {}, now,
                                 w["retry_days"], overrides)
    http = Http(token=get_key("HF_TOKEN"), min_interval_s=cfg.get("min_interval_s", 0.35), max_age_s=0)
    seen: dict[str, dict] = {}       # id -> listing row
    thresholds: dict[str, dict] = {}  # id -> most lenient thresholds of the listings it appeared in
    counts: dict[str, int] = {}

    def take(label: str, rows: list[dict], tc: dict) -> None:
        counts[label] = len(rows)
        for m in rows:
            seen.setdefault(m["id"], m)
            old = thresholds.get(m["id"])
            if not old or (tc["min_downloads"], tc["min_likes"]) < (old["min_downloads"], old["min_likes"]):
                thresholds[m["id"]] = tc

    base = {"full": "true", "config": "false", "direction": "-1"}
    for label, params, tc in listings(cfg, v1_tags):
        for sort, lim in (("createdAt", w["newest_limit"]), ("trendingScore", w["trending_limit"])):
            rows = http.get_json("https://huggingface.co/api/models",
                                 params={**base, **params, "sort": sort, "limit": min(1000, lim)}) or []
            take(f"{label}:{sort}", rows, tc)
    default_tc = cfg["defaults"]
    for author in sorted(fast):
        rows = http.get_json("https://huggingface.co/api/models",
                             params={**base, "author": author, "sort": "createdAt",
                                     "limit": w["author_limit"]}) or []
        rows = [m for m in rows if m.get("pipeline_tag") in v1_tags]
        for m in rows:
            seen.setdefault(m["id"], m)
            thresholds.setdefault(m["id"], {**default_tc, **cfg.get("per_tag", {}).get(m["pipeline_tag"], {})})
        counts["known_publishers"] = counts.get("known_publishers", 0) + len(rows)

    admitted, near, reasons = [], [], Counter()
    for mid, m in seen.items():
        why_not = filter_reason(m, known=known, v1_tags=v1_tags, excluded=excluded, now=now,
                                window_days=w["window_days"])
        if why_not:
            reasons[why_not] += 1
            continue
        tc = thresholds[mid]
        why = admit_reason(m, tc, fast, w["fast_lane_min_likes"])
        row = {"model_id": mid, "pipeline_tag": m.get("pipeline_tag"), "created_at": (m.get("createdAt") or "")[:10],
               "downloads": m.get("downloads"), "likes": m.get("likes"),
               "bar": [tc["min_downloads"], tc["min_likes"]]}
        if why and mid in rejected:
            reasons["left_out_by_build"] += 1
        elif why:
            admitted.append({**row, "reason": why})
        else:
            reasons["below_bar"] += 1
            near.append(row)
    have = {r["model_id"] for r in admitted}
    for mid in [x.strip() for x in a.force_ids.split(",") if x.strip()]:
        if mid not in have:
            admitted.append({"model_id": mid, "reason": "forced"})
            have.add(mid)
    # hf_inventory.allowlist ids (e.g. models a leaderboard scored) enter whatever their age,
    # likes or downloads; at most watch.max_allowlist a day so a failing id can not starve the rest
    # (ids the inventory already holds were ingested and left out by the build, e.g. renamed repos:
    # re-adding them every day would only repeat that, unless an override fixed the reason)
    inv = Path(a.inventory)
    ingested = set(pd_ids(inv)) if inv.exists() else set()
    allow_new = [m for m in sorted(set(cfg.get("allowlist", [])))
                 if m not in known and m not in have and m not in rejected
                 and (m not in ingested or m in overrides)]
    n_allow = 0
    for mid in allow_new:
        if n_allow >= w["max_allowlist"]:
            break
        d = http.get_json(f"https://huggingface.co/api/models/{mid}")
        # gone, gated away or renamed (the Hub answers with the new id, which the atlas may hold)
        if not d or d.get("id") != mid:
            reasons["allowlist_unresolved"] += 1
            continue
        admitted.append({"model_id": mid, "reason": "allowlist", "pipeline_tag": d.get("pipeline_tag"),
                         "likes": d.get("likes"), "downloads": d.get("downloads")})
        n_allow += 1
    order = {"forced": 0, "allowlist": 1}
    admitted.sort(key=lambda r: (order.get(r["reason"], 2), -(r.get("likes") or 0)))
    # exact copies of a cataloged model, whatever their name or card says (listings carry no hashes,
    # so only repos about to be admitted are looked up)
    weights = KnownWeights(Path(a.lineage), known)
    unique, copies = [], []
    for i, r in enumerate(admitted):
        if len(unique) >= w["max_admit"]:
            unique += admitted[i:]
            break
        if r["reason"] not in order and weights.rows:
            d = http.get_json(f"https://huggingface.co/api/models/{r['model_id']}", params={"blobs": "true"})
            twin = weights.twin(r["model_id"], d.get("createdAt"), weight_files(d)) if d else None
            if twin:
                reasons["same_weights"] += 1
                copies.append({**r, "same_as": twin})
                continue
        unique.append(r)
    deferred = unique[w["max_admit"]:]
    admitted = unique[: w["max_admit"]]
    near.sort(key=lambda r: -(r.get("likes") or 0))

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    report = {"checked_at": now.strftime("%Y-%m-%dT%H:%M:%SZ"), "settings": w,
              "listed": len(seen), "listing_counts": counts, "known_publishers": len(fast),
              "skipped": dict(reasons), "admitted": admitted,
              "deferred": [r["model_id"] for r in deferred], "near_misses": near[:50],
              "same_weights": copies}
    (out / "watch.json").write_text(json.dumps(report, indent=1))
    (out / "admitted.txt").write_text("".join(r["model_id"] + "\n" for r in admitted))
    by_tag = defaultdict(list)
    for r in admitted:
        by_tag[r.get("pipeline_tag") or "?"].append(r["model_id"])
    print(f"watch: listed {len(seen)} repos; admitted {len(admitted)} (+{len(deferred)} deferred); "
          f"skipped {dict(reasons)}")
    for t, ids in sorted(by_tag.items()):
        print(f"  {t}: {', '.join(ids)}")
    if deferred:
        print(f"::warning::{len(deferred)} qualifying models did not fit this run's cap of {w['max_admit']} and wait for the next one")
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as fh:
            fh.write(f"has_new={'true' if admitted else 'false'}\nn_new={len(admitted)}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
