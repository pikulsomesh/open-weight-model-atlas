"""Analyse the Claude pairwise judgments of Q4_K_M vs Q8_0 (inputs from build_pairs.py and judge.py).

  python analyze.py --dir paper-acl/generated/qjudge --tex paper-acl/generated/acl_qj_numbers.tex

Q4-frame score per game: +2 (Q4 much better) ... -2 (Q8 much better). A "game" is one judgment in one order.
Reported (all with 95% bootstrap CIs over pairs, 2,000 resamples, fixed seed):
  win rate of Q4 vs Q8 on differing pairs (tie = 0.5, Arena-Hard convention), and over ALL prompts
  (byte-identical outputs counted as ties), per model and pooled with every model weighted equally;
  position bias (share of non-tie games won by the response shown first) and swap consistency;
  self-consistency on repeated judgments (exact agreement, sign agreement, linear-weighted kappa);
  placebo accuracy (identical pairs judged a tie);
  length-controlled win rate: logistic model of P(Q4 wins | non-tie) on standardized log length ratio and
  a position term, evaluated at equal length and balanced position (AlpacaEval-LC style);
  validity: agreement with the IFEval checker on pairs where exactly one response passes strict.
"""
from __future__ import annotations

import argparse
import gzip
import json
import math
from collections import defaultdict
from pathlib import Path

import numpy as np

BOOT, SEED = 2000, 20261214
VAL = {"A>>B": 2, "A>B": 1, "A=B": 0, "B>A": -1, "B>>A": -2}


def q4_score(order: str, verdict: str) -> int:
    v = VAL[verdict]  # positive = A better
    return -v if order == "ab" else v  # ab: A = Q8


def logit_fit(X: np.ndarray, y: np.ndarray, iters: int = 50) -> np.ndarray:
    b = np.zeros(X.shape[1])
    for _ in range(iters):
        p = 1 / (1 + np.exp(-X @ b))
        W = p * (1 - p) + 1e-9
        H = X.T @ (X * W[:, None]) + 1e-6 * np.eye(X.shape[1])
        step = np.linalg.solve(H, X.T @ (y - p))
        b += step
        if np.abs(step).max() < 1e-8:
            break
    return b


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    ap.add_argument("--tex", required=True)
    a = ap.parse_args(argv)
    d = Path(a.dir)
    with gzip.open(d / "pairs.jsonl.gz", "rt") as f:
        pairs = [json.loads(l) for l in f]
    with gzip.open(d / "judgments.jsonl.gz", "rt") as f:
        J = [json.loads(l) for l in f]
    stats = json.loads((d / "pairs_stats.json").read_text())
    state = json.loads((d / "batch_state.json").read_text())

    ok = [j for j in J if j.get("verdict") in VAL]
    games = defaultdict(list)  # pair index -> [(order, rep, q4score)]
    for j in ok:
        games[j["i"]].append((j["order"], j["rep"], q4_score(j["order"], j["verdict"]), j["verdict"]))
    diff_idx = [i for i, p in enumerate(pairs) if p["kind"] == "differ" and any(g[1] == 0 for g in games.get(i, []))]
    ctrl_idx = [i for i, p in enumerate(pairs) if p["kind"] == "identical_control" and games.get(i)]
    rng = np.random.default_rng(SEED)
    K: dict[str, str] = {}

    def put(k, v, fmt="{:.1f}"):
        if isinstance(v, (float, np.floating)) or (isinstance(v, (int, np.integer)) and not isinstance(v, bool) and fmt != "{:.1f}"):
            K[k] = fmt.format(v)
        else:
            K[k] = str(v)

    def wr_of(idx):  # Arena-Hard win rate over primary games (rep 0, both orders)
        s = [0.5 + 0.5 * np.sign(g[2]) for i in idx for g in games[i] if g[1] == 0]
        return float(np.mean(s)) if s else float("nan")

    crng = np.random.default_rng(SEED + 1)   # own stream, so the other bootstraps below keep their draws

    def ci(fn, idx):
        """Two-stage cluster bootstrap: resample models (a model drawn twice counts twice), then pairs within each
        drawn model; the pooled statistic weights every drawn model equally, as fn does."""
        per = defaultdict(list)
        for i in idx:
            per[pairs[i]["model_id"]].append(i)
        ms = sorted(per)
        one = {"differ": lambda m, v: wr_of(v),
               "all": lambda m, v: stats["models"][m]["share_identical"] * 0.5
               + (1 - stats["models"][m]["share_identical"]) * wr_of(v)}[fn]
        bs = []
        for _ in range(BOOT):
            vals = []
            for k in crng.choice(len(ms), len(ms)):
                v = per[ms[k]]
                vals.append(one(ms[k], list(crng.choice(v, len(v)))))
            bs.append(float(np.nanmean(vals)))
        return np.nanpercentile(bs, 2.5), np.nanpercentile(bs, 97.5)

    # --- per-model and pooled win rates
    by_model = defaultdict(list)
    for i in diff_idx:
        by_model[pairs[i]["model_id"]].append(i)
    rows = []
    for mid, idx in sorted(by_model.items()):
        s = stats["models"][mid]
        w = wr_of(idx)
        share_id = s["share_identical"]
        rows.append({"model_id": mid, "n": len(idx), "wr_differ": w, "share_identical": share_id,
                     "wr_all": share_id * 0.5 + (1 - share_id) * w,
                     "ifeval_delta_pts": 100 * (s["ifeval_strict_q4"] - s["ifeval_strict_q8"]) / max(1, s["n_matched"])})

    def pooled(idx):  # every model weighted equally
        per = defaultdict(list)
        for i in idx:
            per[pairs[i]["model_id"]].append(i)
        return float(np.nanmean([wr_of(v) for v in per.values()]))

    def pooled_all(idx):
        per = defaultdict(list)
        for i in idx:
            per[pairs[i]["model_id"]].append(i)
        return float(np.nanmean([stats["models"][m]["share_identical"] * 0.5 + (1 - stats["models"][m]["share_identical"]) * wr_of(v)
                                 for m, v in per.items()]))

    put("acl.qj.n.models", len(by_model), "{}")
    put("acl.qj.n.pairs", len(diff_idx), "{:,}")
    put("acl.qj.n.judgments", len(ok), "{:,}")
    put("acl.qj.n.failed", len(J) - len(ok), "{}")
    put("acl.qj.share.identical", 100 * stats["share_identical_pooled"])
    put("acl.qj.n.prompts.matched", stats["totals"]["n_matched"], "{:,}")
    for name, fn in (("differ", pooled), ("all", pooled_all)):
        v = fn(diff_idx)
        lo, hi = ci(name, diff_idx)
        put(f"acl.qj.wr.{name}", 100 * v)
        put(f"acl.qj.wr.{name}.lo", 100 * lo)
        put(f"acl.qj.wr.{name}.hi", 100 * hi)
    wrs = [r["wr_differ"] for r in rows]
    put("acl.qj.wr.model.min", 100 * min(wrs))
    put("acl.qj.wr.model.max", 100 * max(wrs))
    put("acl.qj.wr.model.below45", sum(w < 0.45 for w in wrs), "{}")
    # share of games by strength
    prim = [g for i in diff_idx for g in games[i] if g[1] == 0]
    sc = np.array([g[2] for g in prim])
    put("acl.qj.share.tie", 100 * np.mean(sc == 0))
    put("acl.qj.share.q8.much", 100 * np.mean(sc == -2))
    put("acl.qj.share.q4.much", 100 * np.mean(sc == 2))

    # --- position bias and swap consistency
    first_won = [((g[0] == "ab") == (g[2] < 0)) for g in prim if g[2] != 0]  # A = Q8 in ab; Q8 wins => score<0
    put("acl.qj.pos.first.win", 100 * np.mean(first_won))
    cons, flips = [], []
    for i in diff_idx:
        s = {g[0]: g[2] for g in games[i] if g[1] == 0}
        if len(s) == 2:
            cons.append(np.sign(s["ab"]) == np.sign(s["ba"]))
            flips.append(np.sign(s["ab"]) * np.sign(s["ba"]) < 0)
    put("acl.qj.swap.consistent", 100 * np.mean(cons))
    put("acl.qj.swap.flip", 100 * np.mean(flips))

    # --- self-consistency (repeated identical request)
    a_, b_ = [], []
    for i in diff_idx:
        r0 = [g[2] for g in games[i] if g[0] == "ab" and g[1] == 0]
        r1 = [g[2] for g in games[i] if g[0] == "ab" and g[1] == 1]
        if r0 and r1:
            a_.append(r0[0]); b_.append(r1[0])
    if a_:
        a_, b_ = np.array(a_), np.array(b_)
        put("acl.qj.self.n", len(a_), "{}")
        put("acl.qj.self.exact", 100 * np.mean(a_ == b_))
        put("acl.qj.self.sign", 100 * np.mean(np.sign(a_) == np.sign(b_)))
        cats = np.arange(-2, 3)
        O = np.array([[np.sum((a_ == x) & (b_ == y)) for y in cats] for x in cats], float)
        Wt = 1 - np.abs(cats[:, None] - cats[None, :]) / 4
        E = np.outer(O.sum(1), O.sum(0)) / O.sum()
        po, pe = (Wt * O).sum() / O.sum(), (Wt * E).sum() / O.sum()
        put("acl.qj.self.kappa", (po - pe) / (1 - pe) if pe < 1 else float("nan"), "{:.2f}")

    # --- placebo
    ctrl = [g[2] for i in ctrl_idx for g in games[i]]
    if ctrl:
        put("acl.qj.placebo.n", len(ctrl), "{}")
        put("acl.qj.placebo.tie", 100 * np.mean(np.array(ctrl) == 0))

    # --- length control
    X, y, grp = [], [], []
    for i in diff_idx:
        p = pairs[i]
        lr = math.log((len(p["q4"]) + 1) / (len(p["q8"]) + 1))
        for g in games[i]:
            if g[1] == 0 and g[2] != 0:
                X.append([lr, 1.0 if g[0] == "ba" else -1.0])  # +1 when Q4 is shown first
                y.append(1.0 if g[2] > 0 else 0.0)
                grp.append(i)
    X, y, grp = np.array(X), np.array(y), np.array(grp)
    sd = X[:, 0].std() or 1.0
    Xd = np.column_stack([np.ones(len(X)), X[:, 0] / sd, X[:, 1]])

    def lc_fit(sel):
        b = logit_fit(Xd[sel], y[sel])
        return b

    b = lc_fit(np.arange(len(y)))
    uniq = np.unique(grp)
    pos = {g: np.where(grp == g)[0] for g in uniq}
    bs = []
    for _ in range(BOOT // 4):
        sel = np.concatenate([pos[g] for g in rng.choice(uniq, len(uniq))])
        bs.append(lc_fit(sel))
    bs = np.array(bs)
    sig = lambda z: 1 / (1 + np.exp(-z))  # noqa: E731
    put("acl.qj.lc.wr", 100 * sig(b[0]))
    put("acl.qj.lc.wr.lo", 100 * np.percentile(sig(bs[:, 0]), 2.5))
    put("acl.qj.lc.wr.hi", 100 * np.percentile(sig(bs[:, 0]), 97.5))
    put("acl.qj.lc.beta.len", b[1], "{:+.2f}")
    put("acl.qj.lc.beta.len.lo", np.percentile(bs[:, 1], 2.5), "{:+.2f}")
    put("acl.qj.lc.beta.len.hi", np.percentile(bs[:, 1], 97.5), "{:+.2f}")
    put("acl.qj.lc.beta.pos", b[2], "{:+.2f}")
    put("acl.qj.len.q4.shorter", 100 * np.mean([len(pairs[i]["q4"]) < len(pairs[i]["q8"]) for i in diff_idx]))
    put("acl.qj.len.ratio.median", float(np.median([(len(pairs[i]["q4"]) + 1) / (len(pairs[i]["q8"]) + 1) for i in diff_idx])), "{:.2f}")

    # --- validity vs IFEval checker
    agree = []
    for i in diff_idx:
        p = pairs[i]
        if p["q4_strict"] != p["q8_strict"]:
            for g in games[i]:
                if g[1] == 0 and g[2] != 0:
                    agree.append((g[2] > 0) == p["q4_strict"])
    if agree:
        put("acl.qj.valid.n", len(agree), "{}")
        put("acl.qj.valid.agree", 100 * np.mean(agree))
    xs = np.array([r["ifeval_delta_pts"] for r in rows]); ys = np.array([r["wr_differ"] for r in rows])
    if len(rows) > 3:
        rk = lambda v: np.argsort(np.argsort(v))  # noqa: E731
        put("acl.qj.rho.ifeval", float(np.corrcoef(rk(xs), rk(ys))[0, 1]), "{:+.2f}")

    put("acl.qj.judge.model", {"claude-opus-5-5": "Claude Opus 5.5"}.get(state.get("model", ""), state.get("model", "")), "{}")
    put("acl.qj.judge.effort", state.get("effort", ""), "{}")
    if "cost_usd" in state:
        put("acl.qj.cost.usd", state["cost_usd"], "{:.0f}")

    lines = ["% Generated by paper-acl/analyses/qjudge/analyze.py. Do not edit."]
    lines += [f"\\AtlasSet{{{k}}}{{{v}}}" for k, v in sorted(K.items())]
    Path(a.tex).write_text("\n".join(lines) + "\n")
    (d / "per_model.json").write_text(json.dumps(rows, indent=1))
    (d / "summary.json").write_text(json.dumps(K, indent=1))
    print(json.dumps(K, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
