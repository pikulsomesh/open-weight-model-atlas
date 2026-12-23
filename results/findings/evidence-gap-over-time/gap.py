#!/usr/bin/env python3
"""Shared rules: which small models have an outside score, when it can first have existed, and the equal-wait share.

Reads an atlas file (site/data/atlas.json or a frozen snapshot, .json or .json.gz). Needs numpy only.
The definitions are those of PLAN.md. A date is a day number (date.toordinal)."""
import gzip, json
from datetime import date
from pathlib import Path

import numpy as np

MON = 30.4375
EXACT = {"ifeval", "vbench_total", "vbench_i2v"}         # as_of is the day the source took or ran the model
CLOSED = {"bigcodebench_complete": "2025-04-30"}         # as_of is the model's own date; the board was last refreshed then
AREAS = ["text", "vision", "retrieval", "speech", "audio", "image_generation", "video", "multimodal"]
AREA_NAME = dict(text="Language", vision="Vision", retrieval="Retrieval", speech="Speech", audio="Audio and music",
                 image_generation="Image generation", video="Video", multimodal="Any-to-any")
SOURCE_KEYS = [("Open LLM", "Open LLM Leaderboard"), ("timm", "timm ImageNet"), ("MTEB", "MTEB"), ("OpenCompass", "OpenVLM"), ("OpenVLM", "OpenVLM"),
               ("LMArena", "LMArena"), ("BigCodeBench", "BigCodeBench"), ("Epoch", "Epoch AI"), ("VBench", "VBench"), ("Video-MME", "Video-MME"),
               ("VoiceBench", "VoiceBench"), ("MMAU", "MMAU"), ("RULER", "RULER"), ("LongBench", "LongBench v2"), ("OmniBench", "OmniBench"),
               ("LiveCode", "LiveCodeBench")]


def day(s):
    return date.fromisoformat(s[:10]).toordinal()


def iso(n):
    return date.fromordinal(int(n)).isoformat()


def source_name(title):
    return next((n for k, n in SOURCE_KEYS if title.startswith(k)), title or "unknown")


def interval(metric, as_of, rel, snap):
    """Earliest and latest day the score can first have existed."""
    if metric in EXACT and as_of:
        t = min(max(day(as_of), rel), snap)
        return t, t
    hi = day(CLOSED[metric]) if metric in CLOSED else day(as_of) if as_of and metric not in EXACT else snap
    return rel, min(max(hi, rel), snap)


def load(path):
    raw = Path(path).read_bytes()
    return json.loads(gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw)


def read(atlas, first_seen=None):
    """-> dict(snap, small=[model], last={metric: latest release scored, any size}, sources={(source, metric)}).
    model: id, org, area, task, rel, scores=[dict(metric, source, lo, hi, as_of, norm)]; norm marks the main rule.
    first_seen: {model: {source: [last build without the pair, first build with it]}} from ledger.py. It narrows undated
    scores: the score is no older than the last build that read the source without finding it."""
    snap = day(atlas["generated_at"])
    small, last, sources, tasks = [], {}, set(), {}
    for r in atlas["records"]:
        if r.get("quant_method") != "none" or not r.get("release_date"):
            continue
        rel = day(r["release_date"])
        title = {s["id"]: s.get("title") or "" for s in r.get("sources") or []}
        used = set()
        for t, n in (r.get("norm_score") or {}).items():
            if n and n.get("value") is not None:
                used |= set(n.get("components") or {})
                for c in n.get("components") or {}:
                    tasks.setdefault(t, set()).add(c)
        sc = []
        for k, v in (r.get("raw_scores") or {}).items():
            s = str(v.get("settings") or "")
            if v.get("value") is None or v.get("evidence_level") != "PUBLISHED" or s.startswith("self-reported"):
                continue
            src = source_name(title.get(v.get("source"), ""))
            lo, hi = interval(k, v.get("as_of"), rel, snap)
            seen = (first_seen or {}).get(r["model_id"], {}).get(src)
            if seen:
                if seen[0] and lo < hi:
                    lo = min(max(lo, day(seen[0])), hi)
                hi = max(lo, min(hi, day(seen[1])))
            sc.append(dict(metric=k, source=src, lo=lo, hi=hi, as_of=v.get("as_of"), norm=k in used))
            last[k] = max(last.get(k, 0), rel)
            sources.add((src, k))
        if r.get("role") == "edge":
            small.append(dict(id=r["model_id"], org=r["model_id"].split("/")[0], area=r["area"], task=r.get("sub_area"), rel=rel, scores=sc))
    return dict(snap=snap, small=small, last=last, sources=sources, tasks=tasks)


def first(m, keep=lambda s: s["norm"]):
    """(earliest, latest) possible day of the model's first outside score, or None."""
    q = [s for s in m["scores"] if keep(s)]
    return (min(s["lo"] for s in q), min(s["hi"] for s in q)) if q else None


def in_time(ms, months, snap, keep=lambda s: s["norm"]):
    """Models old enough for the wait, and 0/1 arrays: certainly scored in time, possibly scored in time."""
    q = [m for m in ms if snap - m["rel"] >= months * MON]
    f = [first(m, keep) for m in q]
    lo = np.array([x is not None and x[1] - m["rel"] <= months * MON for m, x in zip(q, f)], float)
    hi = np.array([x is not None and x[0] - m["rel"] <= months * MON for m, x in zip(q, f)], float)
    return q, lo, hi


def boot(q, arrs, weights=None, n=2000, seed=20261222):
    """Resample publishers. arrs: list of arrays over q. -> array (n, len(arrs)) of weighted means, percent."""
    orgs = {o: i for i, o in enumerate(dict.fromkeys(m["org"] for m in q))}
    ix = np.array([orgs[m["org"]] for m in q])
    w = np.ones(len(q)) if weights is None else np.asarray(weights, float)
    den = np.bincount(ix, w, len(orgs))
    num = np.array([np.bincount(ix, w * a, len(orgs)) for a in arrs])
    draw = np.random.default_rng(seed).multinomial(len(orgs), np.full(len(orgs), 1 / len(orgs)), size=n)
    return 100 * (draw @ num.T) / np.maximum(draw @ den, 1e-9)[:, None]


def share(ms, months, snap, keep=lambda s: s["norm"], weights=None, level=95, n=2000):
    """Equal-wait share in percent: certain (low), possible (high) and the outer confidence limits of both."""
    q, lo, hi = in_time(ms, months, snap, keep)
    if not q:
        return None
    w = np.ones(len(q)) if weights is None else np.array([weights(m) for m in q], float)
    b = boot(q, [lo, hi], w, n)
    a = (100 - level) / 2
    return dict(n=len(q), low_n=int(lo.sum()), high_n=int(hi.sum()), low=float(100 * (w * lo).sum() / w.sum()), high=float(100 * (w * hi).sum() / w.sum()),
                ci_low=float(np.percentile(b[:, 0], a)), ci_high=float(np.percentile(b[:, 1], 100 - a)))


def verdict(early, late, min_n=30, min_scored=5):
    if not early or not late or min(early["n"], late["n"]) < min_n or early["high_n"] + late["high_n"] < min_scored:
        return "too few"
    if late["ci_high"] < early["ci_low"]:
        return "falling"
    if late["ci_low"] > early["ci_high"]:
        return "rising"
    return "not resolved"
