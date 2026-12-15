"""Decision gain: how much better is the model the atlas recommends than the model a user would pick without it?

Simulated users from the frozen snapshot only (no new runs). A user is one cell of
    device tier (7 edge tiers, 4 GB single-board computer to 16 GB laptop)
  x task (a v1 sub-area, scored on one of its primary metrics)
  x license need (any license, or commercially usable = license tier A or B),
and every cell with at least two candidate models counts as one user type, weighted equally.

Candidates for a user are the edge models (pipeline role=edge, as on the site) that have a published file of
>= 3.5 bits that fits the device tier, a license that meets the need, and a PUBLISHED or MEASURED score on the
metric (self-reported model-card rows excluded, as in analyses.score_rows). Quality = the per-metric score
(figures.per_metric_score) against the best open model on that metric, of any size, so 100 = matches the best
open model. A model is credited with its original's score through its fitting file (upper bound, as in the paper's
Table 3; Sec. 5.3 measures what >= 3.5-bit files keep).

Pickers (none of the naive ones look at a score):
  atlas            highest score among the candidates (what the site's matrix shows for that cell)
  atlas-fast       among candidates within 5 points of the atlas pick, the one with the fastest MEASURED file on
                   the 16 GB x64 host (16 GB CPU tier only; elsewhere it equals atlas)
  most downloaded  most Hugging Face downloads (30 days, bench/catalog.json); candidates without a count skipped
  newest           latest Hugging Face repository creation date
  biggest fits     most parameters
  random           expected value of a uniformly random candidate

Main result: quality gain = atlas - baseline, in points of the best open model, mean over user types, with a
cluster bootstrap over metrics (user types sharing a metric share the same scores, so they are not independent).

Robustness:
  score noise      the atlas ranks by scores carrying Gaussian noise (2 and 5 points) and is judged on the
                   snapshot score (winner's curse); also >= 5 candidates only, and sub-areas weighted equally
  other metric     where a sub-area has two primary metrics, pick by one and score on the other (models with both):
                   shows whether the metrics agree, i.e. whether the user must say which one they care about
  speed            log2(speed of the pick's fitting file / speed of the atlas pick's), MEASURED x64 rows only
  naive pool       the share of naive picks with no score at all when users choose from every fitting model in the
                   sub-area (scored or not), and how often a hardware- or license-unaware pick fails the user

Keys are prefixed "x.dg.". Called like analyses.run: run(atlas, subs, nums, out, plt, st, save, root).
"""
from __future__ import annotations

import json
import math
from collections import defaultdict
from pathlib import Path

import numpy as np

EDGE_ROLE = "edge"
MIN_FIT_BITS = 3.5
HOST = "cpu_4c_16g"
X64 = "gh_ubuntu_x64_4c"
TIERS = ["sbc_4g", "sbc_8g", "phone_8g", "cpu_4c_8g", "apple_8g", "cpu_4c_16g", "apple_16g"]
TIER_LABEL = {"sbc_4g": "Pi 5 4 GB", "sbc_8g": "Pi 5 8 GB", "phone_8g": "Phone 8 GB", "cpu_4c_8g": "Laptop 8 GB",
              "apple_8g": "Mac 8 GB", "cpu_4c_16g": "Laptop 16 GB", "apple_16g": "Mac 16 GB"}
FEASIBLE = {"fits", "tight"}
NEAR = 5.0                    # atlas-fast: points below the atlas pick still counted as "as good"
GOOD_ENOUGH = 5.0             # a baseline pick within this many points of the atlas pick is "as good"
SPEED_DIR = {"gen_tok_s": 1, "images_s": 1, "texts_s": 1, "rtfx": 1, "pairs_s": 1, "s_per_image": -1, "rtf": -1,
             "s_per_video": -1}
PICKERS = ["atlas", "atlas_fast", "downloads", "newest", "biggest", "random"]
BASELINES = ["downloads", "newest", "biggest", "random"]
PICK_LABEL = {"atlas": "Atlas", "atlas_fast": "Atlas, fastest within 5 pts", "downloads": "Most downloaded",
              "newest": "Newest", "biggest": "Biggest that fits", "random": "Random fitting model"}
LICENSES = {"any": None, "commercial": ("A", "B")}
BOOT = 2000
SIGMAS = (2.0, 5.0)           # score noise (points of the best open model) for the winner's-curse check


def esc(s):
    return str(s).replace("_", r"\_").replace("&", r"\&").replace("%", r"\%")


# --------------------------------------------------------------------------- data

def _bits(r):
    return r.get("bits_per_weight") or r.get("quant_bits") or 16


def _params(r):
    """params_total, else the size in the repo name (e.g. '-8B'), else None (same rule as figures.model_params)."""
    import re
    if r.get("params_total"):
        return r["params_total"]
    m = re.search(r"(?<![\d.])(\d+(?:\.\d+)?)[bB](?![a-zA-Z])", r["model_id"].split("/")[-1])
    return float(m.group(1)) * 1e9 if m else None


def load(atlas, subs, root):
    """Per-model facts and per-metric scores the pickers need."""
    from figures import per_metric_score
    by_model = defaultdict(list)
    for r in atlas["records"]:
        by_model[r["model_id"]].append(r)
    cat = Path(root) / "bench" / "catalog.json"
    dl = {}
    if cat.exists():
        dl = {m["model_id"]: m.get("hf_downloads") for m in json.loads(cat.read_text())["models"]}

    models = {}
    for mid, rs in by_model.items():
        o = next((r for r in rs if r.get("quant_method") == "none"), None)
        if not o:
            continue
        # load-time quantized variants (torch dynamic int8) fit only where the original does
        fits = {t for t in TIERS if any(_bits(r) >= MIN_FIT_BITS and (r.get("compute_fit") or {}).get(t) in FEASIBLE
                                        and (r.get("quant_method") != "torch_dynamic"
                                             or (o.get("compute_fit") or {}).get(t) in FEASIBLE)
                                        for r in rs)}
        # the file a user would run on the 16 GB host: measured x64 speed, closest to ~4.85 bits (Q4_K_M)
        sp = []
        for r in rs:
            s = (r.get("speed") or {}).get(HOST) or {}
            if (_bits(r) < MIN_FIT_BITS or s.get("evidence_level") != "MEASURED" or s.get("machine_id") != X64
                    or s.get("metric") not in SPEED_DIR or (r.get("compute_fit") or {}).get(HOST) not in FEASIBLE):
                continue
            sp.append((abs(_bits(r) - 4.85), r.get("disk_gb") or 0, s["metric"], float(s["value"])))
        speed = None
        if sp:
            _, _, unit, v = min(sp)
            if v > 0:
                speed = (unit, v ** SPEED_DIR[unit])       # higher = faster, whatever the unit
        models[mid] = {"model": mid, "role": o.get("role"), "sub": o.get("sub_area"), "lic": o.get("license_tier"),
                           "rel": (o.get("release_date") or "")[:10], "params": _params(o), "dl": dl.get(mid), "fits": fits,
                           "speed": speed, "raw": o.get("raw_scores") or {}}

    metrics = []
    for s in subs:
        if s.get("scope") != "v1" or s.get("proxy_of") or s["id"] == "text.small_edge":
            continue
        for pm in s.get("primary_metrics") or []:
            m, kind, hib = pm["id"], pm.get("kind"), pm.get("higher_is_better", True)
            vals = {}
            for mid, x in models.items():
                v = x["raw"].get(m) or {}
                if v.get("value") is None or v.get("evidence_level") not in ("MEASURED", "PUBLISHED"):
                    continue
                if (v.get("settings") or "").lower().startswith("self-reported"):
                    continue
                vals[mid] = float(v["value"]) * (100 if v.get("unit") == "fraction" else 1)
            if not vals:
                continue
            ref = (max if hib else min)(vals.values())
            q = {mid: per_metric_score(v, ref, kind, hib) for mid, v in vals.items()}
            metrics.append({"sub": s["id"], "metric": m, "q": q})
    return models, metrics


# --------------------------------------------------------------------------- pickers

def _argmax(c, key):
    c = [x for x in c if key(x) is not None]
    return max(c, key=lambda x: (key(x), x["model"])) if c else None


def pick(picker, cands, q):
    """Quality (0-100) of the model a picker chooses from cands (dicts from load()), or None if undefined."""
    if not cands:
        return None
    if picker == "atlas":
        return max(q[x["model"]] for x in cands)
    if picker == "atlas_fast":
        best = max(q[x["model"]] for x in cands)
        near = [x for x in cands if q[x["model"]] >= best - NEAR and x["speed"]]
        if not near:
            return best
        unit = max(near, key=lambda x: q[x["model"]])["speed"][0]
        near = [x for x in near if x["speed"][0] == unit]
        return q[max(near, key=lambda x: (x["speed"][1], q[x["model"]]))["model"]]
    if picker == "random":
        return float(np.mean([q[x["model"]] for x in cands]))
    key = {"downloads": lambda x: x["dl"], "newest": lambda x: x["rel"] or None,
           "biggest": lambda x: x["params"]}[picker]
    p = _argmax(cands, key)
    return None if p is None else q[p["model"]]


def picked(picker, cands, q=None):
    """The model dict a naive picker chooses (no scores used)."""
    key = {"downloads": lambda x: x["dl"], "newest": lambda x: x["rel"] or None,
           "biggest": lambda x: x["params"]}[picker]
    return _argmax(cands, key)


def users(models, metrics):
    """Every (tier, metric, license need) cell with >= 2 candidates. One row per user type."""
    out = []
    for f in metrics:
        scored = [models[m] for m in f["q"] if models[m]["role"] == EDGE_ROLE]
        for t in TIERS:
            for lic, ok in LICENSES.items():
                c = [x for x in scored if t in x["fits"] and (ok is None or x["lic"] in ok)]
                if len(c) < 2:
                    continue
                row = {"tier": t, "sub": f["sub"], "metric": f["metric"], "lic": lic, "n": len(c),
                           "qs": [f["q"][x["model"]] for x in c]}
                for p in PICKERS:
                    if p == "atlas_fast" and t != HOST:
                        row[p] = None
                        continue
                    row[p] = pick(p, c, f["q"])
                if t == HOST:
                    a = max(c, key=lambda x: (f["q"][x["model"]], x["model"]))
                    for p in ("downloads", "newest", "biggest"):
                        b = picked(p, c)
                        row[f"speed_{p}"] = (math.log2(b["speed"][1] / a["speed"][1])
                                             if b and a["speed"] and b["speed"] and b["speed"][0] == a["speed"][0] else None)
                    fa = [x for x in c if f["q"][x["model"]] >= f["q"][a["model"]] - NEAR and x["speed"]
                          and a["speed"] and x["speed"][0] == a["speed"][0]]
                    row["speed_atlas_fast"] = (math.log2(max(x["speed"][1] for x in fa) / a["speed"][1]) if fa else None)
                out.append(row)
    return out


def noisy_atlas(rows, sigma, draws=200, seed=0):
    """Expected quality of the atlas pick when the scores it ranks by carry Gaussian noise of sigma points
    (in % of the best open model) and the pick is judged on the snapshot score: winner's-curse check."""
    rng = np.random.default_rng(seed)
    for r in rows:
        q = np.asarray(r["qs"], float)
        idx = np.argmax(q[None, :] + rng.normal(0, sigma, (draws, len(q))), axis=1)
        r[f"atlas_s{sigma:g}"] = float(q[idx].mean())


def held_out(models, metrics):
    """Pick by one primary metric of a sub-area, score on another; models with both, >= 3 candidates."""
    by_sub = defaultdict(list)
    for f in metrics:
        by_sub[f["sub"]].append(f)
    out = []
    for sub, fs in by_sub.items():
        for a in fs:
            for b in fs:
                if a is b:
                    continue
                both = [m for m in a["q"] if m in b["q"] and models[m]["role"] == EDGE_ROLE]
                for t in TIERS:
                    for lic, ok in LICENSES.items():
                        c = [models[m] for m in both if t in models[m]["fits"] and (ok is None or models[m]["lic"] in ok)]
                        if len(c) < 3:
                            continue
                        sel = max(c, key=lambda x: (a["q"][x["model"]], x["model"]))
                        row = {"tier": t, "sub": sub, "metric": b["metric"], "by": a["metric"], "lic": lic, "n": len(c),
                                   "atlas": b["q"][sel["model"]], "oracle": max(b["q"][x["model"]] for x in c)}
                        for p in BASELINES:
                            row[p] = pick(p, c, b["q"])
                        out.append(row)
    return out


def naive_pool(models, metrics, subs_v1):
    """Users who pick from every fitting edge model in the sub-area (scored or not)."""
    scored_any = defaultdict(set)
    for f in metrics:
        scored_any[f["sub"]] |= set(f["q"])
    in_sub = defaultdict(list)
    for x in models.values():
        if x["role"] == EDGE_ROLE and x["sub"] in subs_v1:
            in_sub[x["sub"]].append(x)
    out = []
    for sub, xs in in_sub.items():
        if not scored_any.get(sub):
            continue
        for t in TIERS:
            for lic, ok in LICENSES.items():
                c = [x for x in xs if t in x["fits"] and (ok is None or x["lic"] in ok)]
                if len(c) < 2:
                    continue
                row = {"tier": t, "sub": sub, "lic": lic, "n": len(c), "nscored": sum(x["model"] in scored_any[sub] for x in c)}
                for p in ("downloads", "newest", "biggest"):
                    b = picked(p, c)
                    row[f"unscored_{p}"] = None if b is None else b["model"] not in scored_any[sub]
                # hardware-unaware: the most downloaded model in the sub-area, whatever its size
                lic_ok = [x for x in xs if ok is None or x["lic"] in ok]
                b = picked("downloads", lic_ok)
                row["nofit_downloads"] = None if b is None else t not in b["fits"]
                # license-unaware (commercial users only): the most downloaded fitting model, whatever its license
                if ok is not None:
                    b = picked("downloads", [x for x in xs if t in x["fits"]])
                    row["badlic_downloads"] = None if b is None else b["lic"] not in ok
                out.append(row)
    return out


# --------------------------------------------------------------------------- statistics

def cluster_boot(rows, val, stat=np.mean, iters=BOOT, seed=0, by="metric"):
    """Point estimate and 95% percentile CI of stat over user types, resampling clusters (metrics)."""
    v = [(r[by], val(r)) for r in rows if val(r) is not None]
    if not v:
        return None, None, None, 0
    groups = defaultdict(list)
    for g, x in v:
        groups[g].append(x)
    keys = sorted(groups)
    arr = [np.asarray(groups[k], float) for k in keys]
    est = float(stat(np.concatenate(arr)))
    if len(keys) < 2:
        return est, None, None, len(v)
    rng = np.random.default_rng(seed)
    bs = []
    for _ in range(iters):
        idx = rng.integers(0, len(keys), len(keys))
        bs.append(stat(np.concatenate([arr[i] for i in idx])))
    return est, float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5)), len(v)


def summarize(U, H, P, nums):
    S = {}
    for p in PICKERS:
        S[p] = cluster_boot(U, lambda r, p=p: r[p])
    G = {}
    for p in BASELINES:
        G[p] = cluster_boot(U, lambda r, p=p: None if r[p] is None else r["atlas"] - r[p])
        G[p + "_good"] = cluster_boot(U, (lambda r: float(np.mean([r["atlas"] - q <= GOOD_ENOUGH for q in r["qs"]])))
                                      if p == "random" else
                                      (lambda r, p=p: None if r[p] is None else float(r["atlas"] - r[p] <= GOOD_ENOUGH)))
        G[p + "_median"] = cluster_boot(U, lambda r, p=p: None if r[p] is None else r["atlas"] - r[p], stat=np.median)
    best_base = lambda r: None if any(r[p] is None for p in ("downloads", "newest", "biggest")) else \
        r["atlas"] - max(r[p] for p in ("downloads", "newest", "biggest"))
    G["bestnaive"] = cluster_boot(U, best_base)
    RB = {}
    for sg in SIGMAS:
        RB[f"s{sg:g}"] = cluster_boot(U, lambda r, sg=sg: None if r["downloads"] is None else r[f"atlas_s{sg:g}"] - r["downloads"])
    RB["min5"] = cluster_boot([r for r in U if r["n"] >= 5], lambda r: None if r["downloads"] is None else r["atlas"] - r["downloads"])
    RB["min5.n"] = sum(1 for r in U if r["n"] >= 5)
    # each sub-area weighted equally (mean of per-sub-area means)
    per_sub = defaultdict(list)
    for r in U:
        if r["downloads"] is not None:
            per_sub[r["sub"]].append(r["atlas"] - r["downloads"])
    RB["subw"] = (float(np.mean([np.mean(v) for v in per_sub.values()])), None, None, len(per_sub))
    HG = {p: cluster_boot(H, lambda r, p=p: None if r[p] is None else r["atlas"] - r[p]) for p in BASELINES}
    HG["oracle"] = cluster_boot(H, lambda r: r["oracle"] - r["atlas"])
    HG["atlas"] = cluster_boot(H, lambda r: r["atlas"])
    host = [r for r in U if r["tier"] == HOST]
    SP = {p: cluster_boot(host, lambda r, p=p: r.get(f"speed_{p}"), stat=np.median)
          for p in ("downloads", "newest", "biggest", "atlas_fast")}
    SP["atlas_fast_q"] = cluster_boot(host, lambda r: None if r["atlas_fast"] is None else r["atlas"] - r["atlas_fast"])
    NP = {}
    for k in ("unscored_downloads", "unscored_newest", "unscored_biggest", "nofit_downloads", "badlic_downloads"):
        NP[k] = cluster_boot(P, lambda r, k=k: None if r.get(k) is None else 100.0 * r[k], by="sub")
    BT = {}
    for t in TIERS:
        sub = [r for r in U if r["tier"] == t]
        BT[t] = {p: cluster_boot(sub, lambda r, p=p: None if r[p] is None else r["atlas"] - r[p]) for p in BASELINES}
    BL = {lic: {p: cluster_boot([r for r in U if r["lic"] == lic], lambda r, p=p: None if r[p] is None else r["atlas"] - r[p])
                for p in BASELINES} for lic in LICENSES}

    f0, f1 = "{:.0f}", "{:.1f}"
    nums.set("x.dg.users", len(U))
    nums.set("x.dg.metrics", len({r["metric"] for r in U}))
    nums.set("x.dg.subs", len({r["sub"] for r in U}))
    nums.set("x.dg.tiers", len({r["tier"] for r in U}))
    nums.set("x.dg.cands.median", float(np.median([r["n"] for r in U])) if U else None, f0)
    for p in PICKERS:
        if S[p][0] is not None:
            nums.set(f"x.dg.q.{p}", S[p][0], f0)
            nums.set(f"x.dg.q.{p}.lo", S[p][1], f0)
            nums.set(f"x.dg.q.{p}.hi", S[p][2], f0)
    for p in BASELINES + ["bestnaive"]:
        e, lo, hi, n = G[p]
        if e is not None:
            nums.set(f"x.dg.gain.{p}", e, f1)
            nums.set(f"x.dg.gain.{p}.lo", lo, f1)
            nums.set(f"x.dg.gain.{p}.hi", hi, f1)
            nums.set(f"x.dg.gain.{p}.n", n)
        if p in BASELINES:
            nums.set(f"x.dg.gain.{p}.median", G[p + "_median"][0], f1)
            nums.set(f"x.dg.good.{p}", 100 * G[p + "_good"][0] if G[p + "_good"][0] is not None else None, f0)
    nums.set("x.dg.ho.users", len(H))
    nums.set("x.dg.ho.pairs", len({(r["by"], r["metric"]) for r in H}))
    for p in BASELINES + ["oracle", "atlas"]:
        e, lo, hi, n = HG[p]
        if e is not None:
            nums.set(f"x.dg.ho.{p}", e, f1)
            nums.set(f"x.dg.ho.{p}.lo", lo, f1)
            nums.set(f"x.dg.ho.{p}.hi", hi, f1)
    for p, (e, lo, hi, n) in SP.items():
        if e is not None:
            k = f"x.dg.speed.{p.replace('_', '')}"
            nums.set(k, 2 ** e if p != "atlas_fast_q" else e, "{:.2f}" if p != "atlas_fast_q" else f1)
            nums.set(k + ".n", n)
    for k, (e, lo, hi, n) in NP.items():
        if e is not None:
            nums.set(f"x.dg.pool.{k.replace('_', '')}", e, f0)
            nums.set(f"x.dg.pool.{k.replace('_', '')}.n", n)
    nums.set("x.dg.pool.users", len(P))
    for t in TIERS:
        e = BT[t]["downloads"][0]
        if e is not None:
            nums.set(f"x.dg.tier.{t.replace('_', '')}.downloads", e, f1)
    for lic in LICENSES:
        for p in BASELINES:
            if BL[lic][p][0] is not None:
                nums.set(f"x.dg.lic.{lic}.{p}", BL[lic][p][0], f1)
    for k, (e, lo, hi, n) in ((k, v) for k, v in RB.items() if isinstance(v, tuple)):
        nums.set(f"x.dg.rob.{k}", e, f1)
        if lo is not None:
            nums.set(f"x.dg.rob.{k}.lo", lo, f1)
            nums.set(f"x.dg.rob.{k}.hi", hi, f1)
    nums.set("x.dg.rob.min5.n", RB["min5.n"])
    return {"S": S, "G": G, "HG": HG, "SP": SP, "NP": NP, "BT": BT, "BL": BL, "RB": RB}


# --------------------------------------------------------------------------- outputs

def table(R, path):
    S, G, RB = R["S"], R["G"], R["RB"]

    def ci(t, fmt="{:.1f}"):
        e, lo, hi, _n = t
        if e is None:
            return "--"
        return (fmt.format(e) + (f" [{fmt.format(lo)}, {fmt.format(hi)}]" if lo is not None else "")).replace("-", "$-$")
    L = [r"\begin{tabular}{@{}lrrr@{}}", r"\toprule",
         r"Picker & Quality (\% of best) & Atlas gain (pts) & Within 5 pts of atlas \\", r"\midrule"]
    for p in ["atlas", "downloads", "newest", "biggest", "random"]:
        if p in BASELINES:
            good = G[p + "_good"][0]
            L.append(f"{PICK_LABEL[p]} & {ci(S[p], '{:.0f}')} & {ci(G[p])} & "
                     f"{'--' if good is None else f'{100 * good:.0f}' + chr(92) + '%'} \\\\")
        else:
            L.append(f"{PICK_LABEL[p]} & {ci(S[p], '{:.0f}')} & -- & -- \\\\")
    L += [r"\midrule", r"\multicolumn{4}{@{}l}{\emph{Atlas gain over the most-downloaded pick, robustness}} \\"]
    for k, lab in (("s2", "scores ranked with noise, $\\sigma=2$ pts"), ("s5", "scores ranked with noise, $\\sigma=5$ pts"),
                   ("min5", "users with $\\geq5$ candidates"), ("subw", "tasks weighted equally")):
        L.append(f"\\quad {lab} & & {ci(RB[k])} & \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    path.write_text("\n".join(L) + "\n")


def draw(fig, st, U, R):
    """A: quality of each picker's choice; B: atlas gain over the most-downloaded pick per device tier;
    C: speed of naive picks relative to the atlas pick on the 16 GB CPU host (MEASURED files)."""
    ax = fig.subplots(1, 3, gridspec_kw={"width_ratios": [1.15, 1.0, 0.95]})
    order = ["atlas", "downloads", "newest", "biggest", "random"]
    col = {"atlas": st.RED, "downloads": st.BLUE, "newest": st.GRAY_DARK, "biggest": st.BLUE_LIGHT, "random": st.GRAY}
    mk = {"atlas": "o", "downloads": "s", "newest": "^", "biggest": "D", "random": "v"}
    # A: mean quality per picker, CI; light strip of user types behind
    rng = np.random.default_rng(1)
    for i, p in enumerate(order):
        v = np.array([r[p] for r in U if r[p] is not None])
        ax[0].scatter(i + rng.uniform(-0.22, 0.22, len(v)), v, s=3, color=st.GRAY_LIGHT, alpha=0.5, lw=0, zorder=1,
                      rasterized=True)
        e, lo, hi, _ = R["S"][p]
        ax[0].errorbar(i, e, yerr=[[e - lo], [hi - e]], fmt=mk[p], color=col[p], ms=6, capsize=3, lw=1.2, zorder=3,
                       mfc=col[p], mec="white" if p == "atlas" else col[p])
        ax[0].text(i + 0.3, e, f"{e:.0f}", ha="left", va="center", fontsize=8, color=st.INK, zorder=4,
                   bbox={"boxstyle": "square,pad=0.1", "fc": "white", "ec": "none", "alpha": 0.8})
    ax[0].set_xticks(range(len(order)), ["Atlas", "Most downl.", "Newest", "Biggest fits", "Random"], fontsize=8,
                     rotation=40, ha="right", rotation_mode="anchor")
    ax[0].set_ylabel("Quality (% of best)")
    ax[0].set_ylim(0, 105)
    ax[0].set_xlim(-0.5, len(order) - 0.2)
    ax[0].set_title("Atlas pick scores highest", fontsize=9)
    # B: gain per tier (mean, CI) for downloads and newest
    ts = [t for t in TIERS if R["BT"][t]["downloads"][0] is not None]
    for j, p in enumerate(("downloads", "newest", "biggest")):
        for i, t in enumerate(ts):
            e, lo, hi, _ = R["BT"][t][p]
            if e is None:
                continue
            y = i + (j - 1) * 0.24
            ax[1].errorbar(e, y, xerr=None if lo is None else [[e - lo], [hi - e]], fmt=mk[p], color=col[p], ms=4.5,
                           capsize=2, lw=1, label=PICK_LABEL[p] if i == 0 else None)
    ax[1].axvline(0, color=st.GREY, lw=0.8, ls=(0, (4, 2)))
    ax[1].set_yticks(range(len(ts)), [TIER_LABEL[t] for t in ts], fontsize=8)
    ax[1].invert_yaxis()
    ax[1].set_xlabel("Atlas gain (pts)")
    ax[1].set_title("Gain on every device", fontsize=9)
    # C: speed ratio (naive pick / atlas pick) on the 16 GB host, per user type
    host = [r for r in U if r["tier"] == HOST]
    labs = []
    for i, p in enumerate(("downloads", "newest", "biggest", "atlas_fast")):
        v = np.array([r[f"speed_{p}"] for r in host if r.get(f"speed_{p}") is not None])
        if not len(v):
            continue
        c = st.RED_LIGHT if p == "atlas_fast" else col[p]
        ax[2].scatter(v, i + rng.uniform(-0.18, 0.18, len(v)), s=8, color=c, alpha=0.6, lw=0,
                      marker="o" if p == "atlas_fast" else mk[p])
        ax[2].plot([np.median(v)] * 2, [i - 0.32, i + 0.32], color=st.INK, lw=1.6)
        labs.append((i, {"downloads": "Most downl.", "newest": "Newest", "biggest": "Biggest fits",
                         "atlas_fast": "Atlas, fastest\nwithin 5 pts"}[p]))
    ax[2].axvline(0, color=st.GREY, lw=0.8, ls=(0, (4, 2)))
    ax[2].set_yticks([i for i, _ in labs], [l for _, l in labs], fontsize=8)
    ax[2].invert_yaxis()
    ax[2].set_xticks([-4, 0, 4], ["1/16", "1", "16"])
    ax[2].set_xticks([-2, 2], minor=True)
    ax[2].set_xlabel("Speed / atlas pick (x)")
    ax[2].set_title("Near-best pick is faster", fontsize=9)
    return list(ax)


def independent_judge(models, root, iters=BOOT, seed=0):
    """Pick by the published leaderboard IFEval score, judge on our own IFEval re-run of the same models
    (docs/reports/ifeval_recheck_run*.csv, leaderboard rows only). The judge never saw the scores the pick
    was made on, so this is an out-of-sample check that the atlas pick beats the naive picks."""
    import csv
    # Pinned to the file this judge has always read (the last report before the same-build re-runs were added),
    # so new IFEval reports cannot change the judge silently.
    f = [Path(root) / "docs" / "reports" / "ifeval_recheck_run48226983155.csv"]
    if not f[0].exists():
        return None
    rows = [r for r in csv.DictReader(open(f[-1])) if r["source"] == "leaderboard" and r["model_id"] in models
            and r.get("measured")]
    pub = {r["model_id"]: float(r["published"]) for r in rows}
    mea = {r["model_id"]: float(r["measured"]) for r in rows}

    def cells(ids):
        best = max(mea[m] for m in ids)
        q = {m: 100 * mea[m] / best for m in ids}
        out = []
        for t in TIERS:
            for lic, ok in LICENSES.items():
                c = [models[m] for m in ids if t in models[m]["fits"] and (ok is None or models[m]["lic"] in ok)]
                if len(c) < 3:
                    continue
                sel = max(c, key=lambda x: (pub[x["model"]], x["model"]))
                row = {"tier": t, "lic": lic, "n": len(c), "atlas": q[sel["model"]],
                           "oracle": max(q[x["model"]] for x in c)}
                for p in BASELINES:
                    row[p] = pick(p, c, q)
                out.append(row)
        return out

    ids = sorted(pub)
    U = cells(ids)
    if not U:
        return None
    gain = lambda R, p: float(np.mean([r["atlas"] - r[p] for r in R if r[p] is not None]))
    res = {"models": len(ids), "users": len(U), "atlas": float(np.mean([r["atlas"] for r in U])),
           "oracle_gap": float(np.mean([r["oracle"] - r["atlas"] for r in U])),
           "agree": 100 * float(np.mean([abs(r["oracle"] - r["atlas"]) < 1e-9 for r in U]))}
    rng = np.random.default_rng(seed)
    for p in BASELINES:
        res[p] = gain(U, p)
        bs = []
        for _ in range(iters):           # resample models: the unit that carries the noise
            s = sorted(set(rng.choice(ids, len(ids), replace=True)))
            R = cells(s) if len(s) >= 3 else []
            if R:
                bs.append(gain(R, p))
        res[p + ".lo"], res[p + ".hi"] = (float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))) if bs else (None, None)
    return res


def run(atlas, subs, nums, out, plt, st, save, root):
    models, metrics = load(atlas, subs, root)
    U = users(models, metrics)
    for sg in SIGMAS:
        noisy_atlas(U, sg)
    H = held_out(models, metrics)
    v1 = {s["id"] for s in subs if s.get("scope") == "v1"}
    P = naive_pool(models, metrics, v1)
    R = summarize(U, H, P, nums)
    J = independent_judge(models, root)
    if J:
        nums.set("x.dg.ij.models", J["models"]); nums.set("x.dg.ij.users", J["users"])
        nums.set("x.dg.ij.atlas", f"{J['atlas']:.1f}"); nums.set("x.dg.ij.oracle", f"{J['oracle_gap']:.1f}")
        nums.set("x.dg.ij.agree", f"{J['agree']:.0f}")
        for p in BASELINES:
            for k in ("", ".lo", ".hi"):
                if J.get(p + k) is not None:
                    nums.set(f"x.dg.ij.{p}{k}", f"{J[p + k]:.1f}")
    out = Path(out)
    table(R, out / "tab_x_decision.tex")
    (out / "decision_gain_users.json").write_text(json.dumps({"users": U, "held_out": H, "pool": P}, indent=1, default=str) + "\n")
    if U:
        fig = plt.figure(figsize=(st.FULL, 3.0), layout="constrained")
        axes = draw(fig, st, U, R)
        h, l = axes[1].get_legend_handles_labels()
        fig.legend(h, l, loc="outside lower center", ncol=3, fontsize=8, frameon=False, title="Naive pick (B, C):",
                   title_fontsize=8, alignment="left")
        st.panel_labels(axes)
        save(fig, "fig_x_decision")
    return R


def main(argv=None):
    """Standalone: python paper/decision_gain.py [--atlas PATH] [--out DIR]. Prints the keys it sets."""
    import argparse
    import sys
    here = Path(__file__).resolve().parent
    sys.path.insert(0, str(here))
    import figures
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import style as st
    ap = argparse.ArgumentParser()
    ap.add_argument("--atlas")
    ap.add_argument("--out", default=str(here / "generated"))
    a = ap.parse_args(argv)
    atlas = json.loads(Path(figures.find_atlas(a.atlas, False)).read_text())
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    nums = figures.Numbers(False)
    st.apply()

    def save(fig, name):
        fig.savefig(out / f"{name}.pdf")
        fig.savefig(out / f"{name}.png", dpi=200)
        plt.close(fig)
    run(atlas, figures.taxonomy(), nums, out, plt, st, save, figures.ROOT)
    for k, v in sorted(nums.vals.items()):
        print(f"{k} = {v}")


if __name__ == "__main__":
    main()
