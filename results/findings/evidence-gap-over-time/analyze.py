#!/usr/bin/env python3
"""Sections 1 to 3 of PLAN.md. Usage: python3 analyze.py --repo <public repo clone> --atlas <atlas.json> --out results/<label>"""
import argparse, csv, gzip, json
from collections import Counter
from pathlib import Path

import numpy as np

import gap as G

HERE = Path(__file__).resolve().parent
EARLY = ("2024-01-01", "2025-01-01")
LATE0 = "2025-07-01"
RECALL = ("f44ef89", "cd2fa04")       # builds before and after PR 82, which added models because a leaderboard listed them


def window(ms, a, b):
    a, b = G.day(a), G.day(b) if isinstance(b, str) else b
    return [m for m in ms if a <= m["rel"] < b]


def halves(snap):
    y, out = 2022, []
    while True:
        for a, b, lab in ((f"{y}-01-01", f"{y}-07-01", f"{y} H1"), (f"{y}-07-01", f"{y+1}-01-01", f"{y} H2")):
            if G.day(a) >= snap:
                return out
            out.append((lab, a, b))
        y += 1


def wait_curve(ms, snap, months):
    """Share scored within h months of release, for a window whose youngest model is at least `months` old. [h, certain, possible]."""
    return [[h, *(float(100 * x.mean()) for x in G.in_time(ms, h, snap)[1:])] for h in months]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--atlas", required=True)
    ap.add_argument("--out", default="results/latest")
    ap.add_argument("--first-seen", help="results/first_seen.json from ledger.py")
    a = ap.parse_args()
    seen = json.loads(Path(a.first_seen).read_text())["pairs"] if a.first_seen else None
    D = G.read(G.load(a.atlas), seen)
    snap, ms = D["snap"], D["small"]
    H6 = snap - 6 * G.MON
    early, late = window(ms, *EARLY), window(ms, LATE0, H6 + 1e-9)
    norm = lambda s: s["norm"]
    out = dict(atlas=Path(a.atlas).name, snapshot=G.iso(snap), small=len(ms), scored=sum(G.first(m) is not None for m in ms),
               late_end=G.iso(int(H6)), n_early=len(early), n_late=len(late))

    # 1 direction
    out["overall"] = {f"m{k}": dict(early=G.share(early, k, snap), late=G.share(late, k, snap)) for k in (3, 6)}
    lk = window(ms, LATE0, snap - 12 * G.MON)
    out["overall"]["m12"] = dict(early=G.share(early, 12, snap), late=G.share(lk, 12, snap))
    for v in out["overall"].values():
        v["verdict"] = G.verdict(v["early"], v["late"])
    out["half_years"] = {lab: {f"m{k}": G.share(window(ms, x, y), k, snap) for k in (3, 6, 12)} | dict(total=len(window(ms, x, y)), ever=sum(G.first(m) is not None for m in window(ms, x, y)))
                         for lab, x, y in halves(snap)}
    out["areas"] = {}
    for ar in G.AREAS:
        pick = lambda q: [m for m in q if m["area"] == ar]
        e, l = G.share(pick(early), 6, snap), G.share(pick(late), 6, snap)
        e8, l8 = G.share(pick(early), 6, snap, level=99.375, n=20000), G.share(pick(late), 6, snap, level=99.375, n=20000)
        out["areas"][ar] = dict(early=e, late=l, verdict=G.verdict(e, l), survives_eight=G.verdict(e8, l8) == G.verdict(e, l),
                                half_years={lab: G.share([m for m in window(ms, x, y) if m["area"] == ar], 6, snap) for lab, x, y in halves(snap)})
    raw = lambda s: True
    out["any_raw_score"] = dict(early=G.share(early, 6, snap, raw), late=G.share(late, 6, snap, raw))

    # 2 waiting: only waits that every model in the window has completed
    out["wait"] = {}
    for lab, x, y in [("early", *EARLY), ("late", LATE0, H6)]:
        q = window(ms, x, y)
        full = int((snap - max(m["rel"] for m in q)) / G.MON)
        c = wait_curve(q, snap, range(0, full + 1))
        out["wait"][lab] = dict(n=len(q), full_months=full, curve=c, **{f"reach{p}": [next((h for h, *v in c if v[i] >= p), None) for i in (1, 0)] for p in (5, 10, 25, 50)})

    # 3a less time
    ev = lambda q: 100 * np.mean([G.first(m) is not None for m in q])
    out["a_time"] = dict(ever_early=ev(early), ever_late=ev(late), ever_2024=ev(early), ever_2026=ev(window(ms, "2026-01-01", snap + 1)))
    # 3b area mix: late models weighted to the early window's areas
    ce, cl = Counter(m["area"] for m in early), Counter(m["area"] for m in late)
    out["b_mix"] = dict(early=G.share(early, 6, snap), late=G.share(late, 6, snap, weights=lambda m: ce[m["area"]] / len(early) / (cl[m["area"]] / len(late))),
                        areas_early=dict(ce), areas_late=dict(cl))
    # 3c catalog
    dl = {m["model_id"]: float(m.get("hf_downloads") or 0) for m in json.loads((Path(a.repo) / "bench/catalog.json").read_text())["models"]}
    top = [m for lab, x, y in halves(snap) for m in sorted(window(ms, x, y), key=lambda m: (-dl.get(m["id"], 0), m["id"]))[:100]]
    st = {s: set(json.loads(gzip.open(next((HERE / "cache").glob(s + "*.json.gz")), "rt").read())["models"]) for s in RECALL}
    added = st[RECALL[1]] - st[RECALL[0]]
    nr = [m for m in ms if m["id"] not in added]
    out["c_top100"] = dict(early=G.share(window(top, *EARLY), 6, snap), late=G.share(window(top, LATE0, H6), 6, snap))
    out["c_no_recall"] = dict(early=G.share(window(nr, *EARLY), 6, snap), late=G.share(window(nr, LATE0, H6), 6, snap))
    out["c_top100"]["verdict"] = G.verdict(out["c_top100"]["early"], out["c_top100"]["late"])
    out["c_no_recall"]["verdict"] = G.verdict(out["c_no_recall"]["early"], out["c_no_recall"]["late"])
    # 3d sources stopping
    tasks = dict(D["tasks"])
    tasks["text.summarization"] = tasks.get("text.summarization") or tasks["text.chat"]
    pub = {k for _, k in D["sources"]}
    upto = {t: max([D["last"][k] for k in ks if k in pub] or [0]) for t, ks in tasks.items()}
    cov = lambda m: upto.get(m["task"], 0) >= m["rel"] or G.first(m) is not None
    out["d_sources"] = dict(last_release={f"{s} / {k}": G.iso(D["last"][k]) for s, k in sorted(D["sources"])}, task_covered_to={t: G.iso(v) if v else None for t, v in sorted(upto.items())})
    for end, name in ((1, "low"), (2, "high")):
        r = {}
        for lab, q in (("early", early), ("late", late)):
            res = G.in_time(q, 6, snap)
            c = np.array([cov(m) for m in res[0]], float)
            r[lab] = (c.mean(), (res[end] * c).sum() / c.sum(), res[end].mean())
        (E0, C0, S0), (E1, C1, S1) = r["early"], r["late"]
        by_cov, by_rate = (E1 - E0) * (C0 + C1) / 2, (C1 - C0) * (E0 + E1) / 2
        out["d_sources"][name] = dict(covered_early=100 * E0, covered_late=100 * E1, rate_early=100 * C0, rate_late=100 * C1, share_early=100 * S0, share_late=100 * S1,
                                      change=100 * (S1 - S0), from_coverage=100 * by_cov, from_rate=100 * by_rate)
    # 3e atlas reading more: worst case
    pm = list(csv.DictReader(open(HERE.parent / "source-types/per_model_type.csv")))
    allev = {r["model"] for r in pm if r["after_everything"] in ("evaluator", "mixed", "submitted")}
    missed = {r["model"] for r in csv.DictReader(open(HERE.parent / "source-completeness/per_model.csv")) if r["status"] == "missed"}
    q, lo, hi = G.in_time(late, 6, snap)
    out["e_reading"] = {}
    for lab, S in (("missed", missed), ("everything", allev | missed)):
        h = np.array([bool(x) or m["id"] in S for x, m in zip(hi, q)], float)
        b = G.boot(q, [h])
        qe, le, he = G.in_time(early, 6, snap)
        g = np.array([bool(x) or m["id"] in S for x, m in zip(he, qe)], float)
        out["e_reading"][lab] = dict(late_worst=100 * h.mean(), late_worst_ci=float(np.percentile(b[:, 0], 97.5)), late_n=int(h.sum()), early_certain=out["overall"]["m6"]["early"]["low"],
                                     early_certain_ci=out["overall"]["m6"]["early"]["ci_low"], early_same_rule=100 * g.mean(),
                                     by_area={ar: [100 * np.mean([x for x, m in zip(v, w) if m["area"] == ar]) if any(m["area"] == ar for m in w) else None for v, w in ((g, qe), (h, q))] for ar in G.AREAS})
    out["e_reading"]["unnamed_partial_mteb"] = 25
    # 3f leave one source out
    out["f_leave_out"] = {}
    for s in sorted({s for s, _ in D["sources"]}):
        k = lambda x, s=s: x["norm"] and x["source"] != s
        e, l = G.share(early, 6, snap, k), G.share(late, 6, snap, k)
        t = lambda q: [m for m in q if m["area"] == "text"]
        out["f_leave_out"][s] = dict(early=e, late=l, verdict=G.verdict(e, l), text_early=G.share(t(early), 6, snap, k), text_late=G.share(t(late), 6, snap, k),
                                     scored_early=sum(any(x["norm"] and x["source"] == s for x in m["scores"]) for m in early), scored_late=sum(any(x["norm"] and x["source"] == s for x in m["scores"]) for m in late))
    # added after the plan (README): same rule on both sides, one-source dependence, quarters, and the sources' own lists
    def worst(q, S, keep=norm):
        q, lo, hi = G.in_time(q, 6, snap, keep)
        h = np.array([bool(x) or m["id"] in S for x, m in zip(hi, q)], float)
        b = G.boot(q, [h])[:, 0]
        return dict(n=len(q), k=int(h.sum()), pct=100 * h.mean(), lo=float(np.percentile(b, 2.5)), hi=float(np.percentile(b, 97.5)))
    text = lambda q: [m for m in q if m["area"] == "text"]
    S = allev | missed
    out["p_same_rule"] = dict(all=[worst(early, S), worst(late, S)], text=[worst(text(early), S), worst(text(late), S)], other=[worst([m for m in q if m["area"] != "text"], S) for q in (early, late)])
    ttop = [m for lab, x, y in halves(snap) for m in sorted(text(window(ms, x, y)), key=lambda m: (-dl.get(m["id"], 0), m["id"]))[:50]]
    out["p_text_checks"] = {k: dict(early=e, late=l, verdict=G.verdict(e, l)) for k, q in (("top50", ttop), ("no_recall", text(nr)), ("three_months", text(ms)))
                            for e, l in [[G.share(window(q, *w), 3 if k == "three_months" else 6, snap) for w in (EARLY, (LATE0, H6))]]}
    only = lambda q, s: sum({x["source"] for x in m["scores"] if x["norm"]} == {s} for m in q)
    out["p_one_source"] = dict(text_early=len(text(early)), text_scored=sum(G.first(m) is not None for m in text(early)), text_only_ollb=only(text(early), "Open LLM Leaderboard"),
                               scored=sum(G.first(m) is not None for m in early), only_ollb=only(early, "Open LLM Leaderboard"))
    qs = []
    for y in (2024, 2025, 2026):
        for i, (x, z) in enumerate((("01-01", "04-01"), ("04-01", "07-01"), ("07-01", "10-01"), ("10-01", None))):
            w = window(ms, f"{y}-{x}", f"{y}-{z}" if z else f"{y + 1}-01-01")
            if w and snap - max(m["rel"] for m in w) >= 5.5 * G.MON:
                f = lambda q, k=norm: G.share(q, 6, snap, k)
                qs.append(dict(q=f"{y} Q{i + 1}", all=f(w), text=f(text(w)), text_no_ollb=f(text(w), lambda s: s["norm"] and s["source"] != "Open LLM Leaderboard"), other=f([m for m in w if m["area"] != "text"])))
    out["p_quarters"] = qs
    listed = {}
    for r in csv.DictReader(open(HERE.parent / "source-completeness/per_model.csv")):
        if r["released"] and r["params_b"] and float(r["params_b"]) <= 10:
            listed.setdefault(r["source"], {})[r["model"].lower()] = r["released"][:10]
    alls = {}
    for v in listed.values():
        for m, d in v.items():
            alls[m] = min(d, alls.get(m, d))
    per = lambda v: {lab: sum(x <= d < y for d in v.values()) for lab, x, y in halves(snap)}
    grp = {"ollb": set(listed["Open LLM Leaderboard v2 (IFEval)"]), "timm": set(listed["timm ImageNet results"])}
    out["p_listed"] = dict(all=per(alls), other=per({m: d for m, d in alls.items() if m not in grp["ollb"] | grp["timm"]}), ollb=per({m: d for m, d in alls.items() if m in grp["ollb"]}),
                           timm=per({m: d for m, d in alls.items() if m in grp["timm"] - grp["ollb"]}),
                           late=sum(LATE0 <= d <= G.iso(int(H6)) for d in alls.values()), late_other=sum(LATE0 <= d <= G.iso(int(H6)) for m, d in alls.items() if m not in grp["ollb"] | grp["timm"]), by_source={s: per(v) for s, v in listed.items()})
    p = HERE / a.out
    p.mkdir(parents=True, exist_ok=True)
    (p / "gap.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
