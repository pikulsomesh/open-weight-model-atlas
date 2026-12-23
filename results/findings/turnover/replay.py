#!/usr/bin/env python3
"""Replay by release date, at day resolution: time on top, records against chance, and catch-up of models that fit.

Input: <out>/points.json (points.py). Output: <out>/replay.json.

Time on top. On one metric and tier the leader is the best scored model that fits, among models released so far. A
spell starts when a model takes the lead and ends when a strictly better one is released. Models released on one day
enter together. Spells count from the day MIN_FIELD fitting models are out (before that a leader has no field).
A spell still running is censored at the metric's LAST SCORED RELEASE, not at the snapshot: after that day no
challenger was looked at. The earlier rule (censor at the snapshot) is reported beside it.

Records against chance. If scores had no trend, the n-th scored model would still set a record with probability 1/n.
The number of changes of leader is therefore compared with its distribution when the scores are shuffled over the
release order (metrics from one source are shuffled together). Excess over chance is progress; the rest is what
scoring more models gives by itself.

Clear changes. For metrics with a known number of test items or a published interval, a change is clear if the gain
exceeds 1.96 standard errors of the difference (independent errors, so conservative for paired tests).

Catch-up. Each new best open model that does not fit the tier is a step; it is matched when a model that fits reaches
its score. Unmatched steps are censored at the last scored release. "Months behind" is the time between the first
open model that beat today's best fitting model and the last scored release.

Intervals: 2,000 bootstrap resamples of whole sources (metrics scored by one source move together)."""
import argparse, json, math, re
from collections import defaultdict
from datetime import date
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
TIERS = ["sbc_4g", "sbc_8g", "phone_8g", "jetson_8g", "cpu_4c_8g", "apple_8g", "cpu_4c_16g", "apple_16g", "gpu_8g", "gpu_16g"]
MAIN = "cpu_4c_16g"
SAME = ("sbc_4g", "sbc_8g", "cpu_4c_8g", "cpu_4c_16g")
MIN_FIELD, MIN_FIT, B, MON = 3, 5, 2000, 30.4375
# Hub dates of these are upload dates of much older models, so their release order means little
UNDATED = {"imagenet_top1": "timm re-uploads of 2022-2023", "ade20k_miou": "half the models carry the Hub's 2022-03-02 floor date"}
SOURCE = {"lmarena_text": "LMArena", "ifeval": "Open LLM Leaderboard", "gpqa_diamond": "Epoch AI", "swebench_verified": "Epoch AI",
          "bigcodebench_complete": "BigCodeBench", "ruler_128k": "RULER", "longbench_v2": "LongBench v2", "mmmu_val": "OpenVLM",
          "mathvista": "OpenVLM", "ocrbench": "OpenVLM", "imagenet_top1": "timm", "mteb_mean": "MTEB", "vbench_total": "VBench",
          "vbench_i2v": "VBench", "voicebench": "VoiceBench", "videomme": "Video-MME", "omnibench": "OmniBench", "mmau": "MMAU",
          "t2i_arena": "LMArena", "edit_arena": "LMArena"}
HARNESS = {"librispeech_clean_wer": "ASR runs", "tts_intel_wer": "TTS runs", "tts_utmos": "TTS runs", "speaker_sim": "Cloning runs",
           "clone_wer": "Cloning runs", "ade20k_miou": "Segmentation runs", "coco_box_miou": "Segmentation runs",
           "clipscore_parti": "Image runs", "magicbrush_dino": "Image runs", "rerank_ndcg10": "Reranking runs", "clap_musiccaps": "Music runs"}
ITEMS = {"ifeval": 541, "gpqa_diamond": 198, "bigcodebench_complete": 1140, "mmmu_val": 900, "mathvista": 1000, "ocrbench": 1000,
         "longbench_v2": 503, "videomme": 2700, "mmau": 1000, "imagenet_top1": 50000}


def d(s):
    return date.fromisoformat(s).toordinal()


def source(m):
    return SOURCE.get(m) or HARNESS.get(m) or m


def prep(m):
    s = 1 if m["hib"] else -1
    pts = [dict(p, y=s * p["v"], t=d(p["rel"])) for p in m["pts"] if p["rel"] and not p["flagged"]]
    return sorted(pts, key=lambda p: (p["t"], -p["y"]))


def se(metric, p):
    if metric in ITEMS:
        q = min(max(p["v"] / 100, 0.0), 1.0)
        return 100 * math.sqrt(q * (1 - q) / ITEMS[metric])
    m = re.search(r"95% CI \[([\d.]+), ([\d.]+)\]", p["settings"])
    return (float(m.group(2)) - float(m.group(1))) / 3.92 if m else None


def spells(pts, end, start=None, snap=None, clear=None, stop_at=None):
    """Leader spells over dated points. clear = metric id: only gains beyond noise end a spell."""
    out, lead, n, field0 = [], None, 0, None
    i = 0
    while i < len(pts):
        j = i
        while j < len(pts) and pts[j]["t"] == pts[i]["t"]:
            j += 1
        day, t = pts[i:j], pts[i]["t"]
        n += len(day)
        best = max(day, key=lambda p: p["y"])
        beat = lead is None or best["y"] > lead["p"]["y"]
        if beat and lead is not None and clear:
            a, b = se(clear, best), se(clear, lead["p"])
            if a is not None and b is not None:
                beat = best["y"] - lead["p"]["y"] > 1.96 * math.hypot(a, b)
        if beat:
            if lead is not None and lead["on"]:
                out.append(dict(model=lead["p"]["id"], start=lead["t0"], stop=t, ended=1, rivals=n - lead["n0"], gain=best["y"] - lead["p"]["y"],
                                left=lead["left"], next=best["id"]))
            lead = dict(p=best, t0=t, n0=n, on=False, left=False)
        if n >= MIN_FIELD and field0 is None:
            field0 = t
        if lead and not lead["on"] and field0 is not None:
            lead["on"] = True
            if lead["t0"] < t:
                lead["t0"], lead["n0"] = t, n
        i = j
    if lead and lead["on"]:
        stop = snap if snap else end
        out.append(dict(model=lead["p"]["id"], start=lead["t0"], stop=max(stop, lead["t0"]), ended=0, rivals=n - lead["n0"], gain=None, left=False, next=None))
    if start:                                              # fixed window: spells already running enter late, at their true age
        out = [dict(s, entry=max(0, start - s["start"]) or -1, left=s["start"] < start) for s in out if s["stop"] > start]
    if stop_at:                                            # end the window early: running spells are censored there
        out = [dict(s, stop=min(s["stop"], stop_at), ended=int(s["ended"] and s["stop"] <= stop_at)) for s in out if s["start"] < stop_at]
    return out


def km(times, events, entry=None):
    """Product-limit estimate; entry = age at which each spell came under observation (left truncation)."""
    t, e = np.asarray(times, float), np.asarray(events)
    a = np.full(len(t), -1.0) if entry is None else np.asarray(entry, float)
    S, out = 1.0, []
    for x in np.unique(t[e == 1]):
        S *= 1 - ((t == x) & (e == 1)).sum() / ((t >= x) & (a < x)).sum()
        out.append((float(x), float(S)))
    return out


def med(c):
    return next((t for t, s in c if s <= 0.5), None)


def at(c, x):
    s = 1.0
    for t, v in c:
        if t <= x:
            s = v
    return s


def curve(groups, x=12, rng=None):
    """groups: {source: [(time, event[, entry age])]}. KM median and survival at x with source-cluster bootstrap intervals."""
    allp = [p for g in groups.values() for p in g]
    if not allp:
        return None
    c = km(*zip(*allp))
    out = dict(n=len(allp), events=sum(p[1] for p in allp), sources=len(groups), median=med(c), surv=at(c, x), curve=c)
    if rng is not None and len(groups) > 2:
        ks, ms, ss = list(groups), [], []
        for _ in range(B):
            s = [p for k in rng.choice(len(ks), len(ks)) for p in groups[ks[k]]]
            q = km(*zip(*s))
            ms.append(med(q) if med(q) is not None else math.inf)
            ss.append(at(q, x))
        lo, hi = np.percentile(ms, [2.5, 97.5], method="nearest")
        out.update(median_ci=[None if math.isinf(v) else float(v) for v in (lo, hi)], surv_ci=[float(v) for v in np.percentile(ss, [2.5, 97.5])])
    return out


def n_records(y, days, first):
    """Changes of leader in scores y (last axis in release order; models of one day enter together), counted once the
    first `first` models are out: the same count as the ended spells of spells()."""
    days = np.asarray(days)
    ends = np.flatnonzero(np.append(days[1:] != days[:-1], True))
    run = np.maximum.accumulate(y, axis=-1)[..., ends]
    b0 = int(np.argmax(ends + 1 >= first))
    return (np.diff(run, axis=-1) > 0)[..., b0:].sum(-1)


def chance(series, rng, draws=4000):
    """series: {source: [(metric, ids in release order, days, y)]}: observed changes against shuffled release order."""
    obs, null, per = 0, np.zeros(draws), {}
    for src, ms in series.items():
        ids = sorted({i for _, x, _, _ in ms for i in x})
        rank = rng.random((draws, len(ids))).argsort(1).argsort(1)         # one random release order for the source
        pos = {i: k for k, i in enumerate(ids)}
        for metric, x, t, y in ms:
            sub = rank[:, [pos[i] for i in x]].argsort(1)
            nl = n_records(np.asarray(y)[sub], t, MIN_FIELD)
            ob = int(n_records(np.asarray(y), t, MIN_FIELD))
            per[metric] = dict(n=len(x), observed=ob, expected=float(nl.mean()), p=float((1 + (nl >= ob).sum()) / (draws + 1)))
            obs, null = obs + ob, null + nl
    return dict(observed=obs, expected=float(null.mean()), lo=float(np.percentile(null, 2.5)), hi=float(np.percentile(null, 97.5)),
                p=float((1 + (null >= obs).sum()) / (draws + 1)), metrics=per)


def ratio(kind, hib, v, ref):
    if kind == "arena_elo":
        return 100 / (1 + 10 ** ((ref - v) / 400))
    return 100 * v / ref if hib else (100 * ref / v if v else 100.0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="results/latest")
    a = ap.parse_args()
    P = json.loads((HERE / a.out / "points.json").read_text())
    rng = np.random.default_rng(0)
    snap = d(P["generated"][:10])
    out = dict(atlas=P["atlas"], generated=P["generated"], min_field=MIN_FIELD, min_fit=MIN_FIT, tenure={}, per_metric=[], catchup={}, behind=[])
    T = defaultdict(lambda: defaultdict(list))
    series = {k: defaultdict(list) for k in ("fit", "open", "fit_all")}
    for m in P["metrics"]:
        pts = prep(m)
        if not pts:
            continue
        end, k, src = pts[-1]["t"], m["metric"], source(m["metric"])
        fits = {t: [p for p in pts if t in p["fits"]] for t in TIERS}
        row = dict(sub=m["sub"], area=m["area"], metric=k, source=src, harness=k in HARNESS, undated=UNDATED.get(k), n=len(pts),
                   n_fit=len(fits[MAIN]), last_scored_release=pts[-1]["rel"], idle_months=(snap - end) / MON,
                   large=sum((p["p"] or 0) > 1e10 for p in pts))
        if len(fits[MAIN]) >= MIN_FIT:
            for who, q in (("fit", fits[MAIN]), ("open", pts)):
                s = spells(q, end)
                row[who] = [dict(model=x["model"], start=date.fromordinal(x["start"]).isoformat(), months=(x["stop"] - x["start"]) / MON,
                                 ended=x["ended"], rivals=x["rivals"], gain=x["gain"]) for x in s]
                naive = [((x["stop"] - max(x["start"], d("2024-12-31"))) / MON, x["ended"]) for x in spells(q, end, snap=snap) if x["stop"] > d("2024-12-31")]
                T[f"{who}_draftrule"][src].extend(naive)
                if k in UNDATED:
                    for x in s:
                        T[f"{who}_all"][src].append(((x["stop"] - x["start"]) / MON, x["ended"]))
                    continue
                add = lambda name, z, f=lambda x: (x["stop"] - x["start"]) / MON: T[name][src].extend((f(x), x["ended"]) for x in z)
                add(who, s)
                add(f"{who}_all", s)
                add(f"{who}_rivals", s, lambda x: x["rivals"])
                add(f"{who}_snapcensor", spells(q, end, snap=snap))
                win = lambda **kw: [((x["stop"] - x["start"]) / MON, x["ended"], max(x.get("entry", -1), -1) / MON if x.get("entry", -1) > 0 else -1.0) for x in spells(q, end, **kw)]
                T[f"{who}_from2025"][src].extend(win(start=d("2024-12-31")))
                T[f"{who}_from2025_idle"][src].extend(win(start=d("2024-12-31"), snap=snap))
                T[f"{who}_to2024"][src].extend(win(stop_at=d("2024-12-31")))
                add(f"{who}_{'harness' if k in HARNESS else 'external'}", s)
                if all(se(k, p) is not None for p in q):
                    add(f"{who}_noise_base", s)
                    add(f"{who}_noise_clear", spells(q, end, clear=k))
            for who, q in (("fit", fits[MAIN]), ("open", pts)):
                if k not in UNDATED:
                    series[who][src].append((k, [p["id"] for p in q], [p["t"] for p in q], [p["y"] for p in q]))
            for t in TIERS:
                if len(fits[t]) >= MIN_FIT and k not in UNDATED:
                    T[f"tier_{t}"][src].extend(((x["stop"] - x["start"]) / MON, x["ended"]) for x in spells(fits[t], end))
        # catch-up, every tier
        if k not in UNDATED:
            for t in TIERS:
                if len(fits[t]) < MIN_FIT:            # with fewer scored small models an unmatched step says nothing about them
                    continue
                best, steps = -math.inf, []
                for i, p in enumerate(pts):
                    if p["y"] <= best:
                        continue
                    best = p["y"]
                    if t in p["fits"] or i + 1 < MIN_FIELD:
                        continue
                    hit = next((q for q in fits[t] if q["y"] >= p["y"]), None)
                    steps.append(dict(model=p["id"], rel=p["rel"], t=((hit["t"] if hit else end) - p["t"]) / MON, e=int(bool(hit)), by=hit and hit["id"]))
                bf = max(fits[t], key=lambda p: p["y"])
                sp = spells(fits[t], end)
                over = next((p for p in pts if p["y"] > bf["y"]), None)
                top = max(pts, key=lambda p: p["y"])
                out["behind"].append(dict(sub=m["sub"], area=m["area"], metric=k, tier=t, best=bf["id"], months=(end - over["t"]) / MON if over else 0.0,
                                          passed_by=over and over["id"], pct=ratio(m["kind"], m["hib"], bf["v"], top["v"]), top=top["id"],
                                          n_fit=len(fits[t]), end=pts[-1]["rel"], large=row["large"], steps=steps,
                                          since=date.fromordinal(sp[-1]["start"]).isoformat() if sp else None, led=(sp[-1]["stop"] - sp[-1]["start"]) / MON if sp else None,
                                          rivals=sp[-1]["rivals"] if sp else None, leaders=len(sp)))
                T[f"catch_{t}"][src].extend((s["t"], s["e"]) for s in steps)
                if t == MAIN:
                    T[f"catch_area_{'text' if m['area'] == 'text' else 'other'}"][src].extend((s["t"], s["e"]) for s in steps)
        if k not in UNDATED and all(len(fits[t]) >= MIN_FIT for t in SAME):      # the same steps, matched on each device
            best = -math.inf
            for i, p in enumerate(pts):
                if p["y"] > best:
                    best = p["y"]
                    if MAIN not in p["fits"] and i + 1 >= MIN_FIELD:
                        for t in SAME:
                            hit = next((q for q in fits[t] if q["y"] >= p["y"]), None)
                            T[f"catchsame_{t}"][src].append((((hit["t"] if hit else end) - p["t"]) / MON, int(bool(hit))))
        out["per_metric"].append(row)
    for name, g in T.items():
        g = {k: v for k, v in g.items() if v}
        if g:
            (out["catchup"] if name.startswith("catch") else out["tenure"])[name] = curve(g, rng=rng, x=10 if name.endswith("rivals") else 12)
    yr = defaultdict(lambda: [0, 0])
    for r in out["per_metric"]:
        if "fit" not in r or r["undated"]:
            continue
        q = [p for p in prep(next(m for m in P["metrics"] if m["metric"] == r["metric"])) if MAIN in p["fits"]]
        f0 = r["fit"][0]["start"] if r["fit"] else "9999"
        for p in q:
            yr[p["rel"][:4]][0] += p["rel"] > f0
        for x in r["fit"][1:]:
            yr[x["start"][:4]][1] += 1
    out["records"] = {k: chance(series[k], rng) for k in ("fit", "open")}
    for w, r in out["records"].items():                                   # two independent counts of the same thing must agree
        for m in out["per_metric"]:
            if w in m and m["metric"] in r["metrics"]:
                assert r["metrics"][m["metric"]]["observed"] == sum(x["ended"] for x in m[w]), m["metric"]
    out["by_year"] = {y: dict(scored=n, changes=c, per10=10 * c / n if n else None) for y, (n, c) in sorted(yr.items())}
    for r in out["per_metric"]:                          # models of the task that fit, came out after the leader and have no score on this metric
        if "fit" not in r:
            continue
        lead = r["fit"][-1]["model"]
        rel = next(p["rel"] for m in P["metrics"] if m["metric"] == r["metric"] for p in m["pts"] if p["id"] == lead)
        c = [e for e in P["edge"] if e["sub"] == r["sub"] and e["fit"] and e["rel"] > rel and not e["flagged"] and not e["base"]]
        r["leader"], r["leader_rel"] = lead, rel
        if not any(e["sub"] == r["sub"] for e in P["edge"]):      # tasks without a catalog list of their own (reasoning, coding, voice cloning)
            continue
        r["later"], r["untested"] = len(c), sum(r["metric"] not in e["scores"] for e in c)
    lo_t, hi_t = T["catchsame_sbc_4g"], T["catchsame_cpu_4c_16g"]        # paired over sources: share still unmatched after 12 months
    ks, df = list(hi_t), []
    for _ in range(B):
        pick = rng.choice(len(ks), len(ks))
        df.append(at(km(*zip(*[p for k in pick for p in lo_t[ks[k]]])), 12) - at(km(*zip(*[p for k in pick for p in hi_t[ks[k]]])), 12))
    out["same_diff_4gb_16gb"] = dict(diff=out["catchup"]["catchsame_sbc_4g"]["surv"] - out["catchup"]["catchsame_cpu_4c_16g"]["surv"], ci=[float(v) for v in np.percentile(df, [2.5, 97.5])])
    (HERE / a.out / "replay.json").write_text(json.dumps(out, indent=1))
    f = lambda c: f"n={c['n']} ev={c['events']} src={c['sources']} med={c['median'] and round(c['median'], 1)} {[x and round(x,1) for x in c.get('median_ci', [])]} S={c['surv']:.2f} {[round(x,2) for x in c.get('surv_ci', [])]}"
    for grp in ("tenure", "catchup"):
        for k, c in out[grp].items():
            print(f"{k:22s} {f(c)}")
    for k, r in out["records"].items():
        print(k, {x: r[x] for x in ("observed", "expected", "lo", "hi", "p")}, {m: (v["n"], v["observed"], round(v["expected"], 1), round(v["p"], 3)) for m, v in r["metrics"].items()})


if __name__ == "__main__":
    main()
