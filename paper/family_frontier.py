"""Which model families hold the edge frontier? (appendix app:x-famfront; existing data only, no new runs)

A "best-fit pick" is the highest-scoring edge model in one cell
    device tier (the 7 edge tiers of decision_gain.TIERS)
  x primary metric of a v1 task (the metric set of decision_gain.load: PUBLISHED or MEASURED, self-reported rows out)
  x license need (any license, or commercially usable = license tier A or B),
among the edge models (pipeline role=edge) with a fitting file of >= 3.5 bits; the same cells as the decision-gain
users, but cells with a single candidate count too (that model is the pick). Exact ties at the top share the cell.
Quality is the per-metric score against the best open model of any size (figures.per_metric_score).

Family = the model's lineage, not who uploaded it: follow Hub base_model links to the root model, then name the
line by the first of LINES that matches the root id (or the model id); otherwise the root's organization. So an
abliterated Gemma or a Qwen-based VLM from a third party counts for Gemma or Qwen. As a check we also report the
"developer" view (the organization that published the winning model, the five named lines matched on that
organization only).

Outputs (keys x.ff.*):
  - share of best-fit picks per family (cells weighted equally), with a cluster bootstrap over metrics;
  - concentration: families with a pick, top-1 / top-3 share, effective number of families (1/HHI);
  - per family: the tasks and metrics it leads on the 16 GB laptop tier (the paper's Table 2 picks, frontier rows
    from figures.FRONTIER_OUT), and the license tier of its best model;
  - share of picks vs share of scored candidates (does a family win more often than it is scored?);
  - how often the leading family changes with the tier, and with the license need.
Figure fig_x_famfront, table tab_x_famfront. Called from figures.py like analyses.run.
"""
from __future__ import annotations

import re
from collections import Counter, defaultdict

import numpy as np

import decision_gain as DG

LINES = [  # (regex on the root model id, then on the model id; family label), checked in order
    (r"qwen|qwq", "Qwen"),
    (r"^meta-llama/|llama-?[234]|codellama", "Llama"),
    (r"gemma", "Gemma"),
    (r"^mistralai/|mistral|ministral|mixtral|codestral|voxtral|pixtral", "Mistral"),
    (r"^microsoft/phi|(^|[/_-])phi-?[1-4]", "Phi"),
]
NAMED = [lab for _, lab in LINES]
ORG_DISPLAY = {"openbmb": "MiniCPM", "facebook": "Meta (other)", "ibm-granite": "Granite", "nvidia": "NVIDIA",
               "microsoft": "Microsoft (other)", "google": "Google (other)", "OpenGVLab": "InternVL",
               "ATH-MaaS": "Ovis", "infly": "OpenCoder", "yl4579": "StyleTTS 2", "KittenML": "KittenTTS",
               "timm": "timm", "01-ai": "Yi", "LGAI-EXAONE": "EXAONE", "segmind": "Segmind", "Wan-AI": "Wan",
               "ali-vilab": "I2VGen", "SG161222": "RealVis", "timbrooks": "InstructPix2Pix",
               "guoyww": "AnimateDiff", "wangfuyun": "AnimateLCM", "IEITYuan": "Yuan", "openmmlab": "OpenMMLab"}
HOST = DG.HOST                      # 16 GB 4-core CPU tier: the paper's host tier (Table 2)
NTOP = 7                            # families with their own colour; the rest are "Other"
BOOT = 2000
FRONTIER_OUT = []                   # set by figures.py: frontier_table rows (figures.FRONTIER_OUT)
EXTRA_SHORT = {"clone_wer": "Clone WER", "speaker_sim": "Speaker sim.", "tts_intel_wer": "Intell. WER",
               "tts_utmos": "UTMOS", "ade20k_miou": "ADE20K", "coco_box_miou": "COCO box", "clap_musiccaps": "CLAP",
               "clipscore_parti": "CLIPScore", "magicbrush_dino": "MagicBrush DINO"}


def sshort(F, sid):
    return "VLM reasoning" if sid == "vision.reasoning" else F.short_sub(sid)


def mshort(F, m):
    return F.SHORT_METRIC.get(m, EXTRA_SHORT.get(m, m))


def esc(s):
    return str(s).replace("_", r"\_").replace("&", r"\&").replace("%", r"\%")


def root(mid, base):
    seen = set()
    while base.get(mid) and base[mid] != mid and mid not in seen:
        seen.add(mid)
        mid = base[mid]
    return mid


def family(mid, base):
    r = root(mid, base)
    for cand in (r, mid):
        for pat, lab in LINES:
            if re.search(pat, cand, re.I):
                return lab
    org = r.split("/")[0]
    return ORG_DISPLAY.get(org, org)


def developer(mid):
    org = mid.split("/")[0]
    for o, lab in (("Qwen", "Qwen"), ("meta-llama", "Llama"), ("google", "Gemma"), ("mistralai", "Mistral"),
                   ("microsoft", "Phi")):
        if org == o and (lab not in ("Gemma", "Phi") or re.search(lab, mid, re.I)):
            return lab
    return ORG_DISPLAY.get(org, org)


# --------------------------------------------------------------------------- cells

def cells(models, metrics):
    """One row per (tier, metric, license need) with >= 1 candidate: winners (ties share) and all candidates."""
    out = []
    for f in metrics:
        scored = [m for m in f["q"] if models[m]["role"] == DG.EDGE_ROLE]
        for t in DG.TIERS:
            for lic, ok in DG.LICENSES.items():
                c = [m for m in scored if t in models[m]["fits"] and (ok is None or models[m]["lic"] in ok)]
                if not c:
                    continue
                best = max(f["q"][m] for m in c)
                win = sorted(m for m in c if f["q"][m] >= best - 1e-9)
                out.append({"tier": t, "sub": f["sub"], "metric": f["metric"], "lic": lic, "win": win, "cands": c,
                            "q": best})
    return out


def shares(rows, fam_of, lic="any"):
    s = Counter()
    rs = [r for r in rows if r["lic"] == lic]
    for r in rs:
        for m in r["win"]:
            s[fam_of(m)] += 1 / len(r["win"])
    n = len(rs) or 1
    return {k: 100 * v / n for k, v in s.items()}, len(rs)


def cand_shares(rows, fam_of, lic="any"):
    s, n = Counter(), 0
    for r in rows:
        if r["lic"] != lic:
            continue
        for m in r["cands"]:
            s[fam_of(m)] += 1
            n += 1
    return {k: 100 * v / max(n, 1) for k, v in s.items()}


def concentration(sh):
    v = sorted(sh.values(), reverse=True)
    hhi = sum((x / 100) ** 2 for x in v)
    return {"n": sum(1 for x in v if x > 0), "top1": v[0] if v else 0, "top3": sum(v[:3]),
            "eff": 1 / hhi if hhi else 0}


def boot_share(rows, fam_of, fams, lic="any", seed=0):
    """Cluster bootstrap over metrics (cells of one metric share scores): 95% interval of each family's share
    and of the top-1 share."""
    rs = [r for r in rows if r["lic"] == lic]
    by = defaultdict(list)
    for r in rs:
        by[r["metric"]].append(r)
    keys = sorted(by)
    rng = np.random.default_rng(seed)
    res = {f: [] for f in fams}
    top1, eff = [], []
    for _ in range(BOOT):
        smp = [x for k in rng.choice(keys, len(keys)) for x in by[k]]
        sh, _ = shares(smp, fam_of, lic)
        for f in fams:
            res[f].append(sh.get(f, 0.0))
        c = concentration(sh)
        top1.append(c["top1"])
        eff.append(c["eff"])
    ci = {f: (float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))) for f, v in res.items()}
    return ci, (float(np.percentile(top1, 2.5)), float(np.percentile(top1, 97.5))), \
        (float(np.percentile(eff, 2.5)), float(np.percentile(eff, 97.5)))


# --------------------------------------------------------------------------- run

def best_model(picks):
    """A family's best model = its most frequent pick (cells it wins); ties go to the higher score."""
    n, q = Counter(m for _, m in picks), defaultdict(float)
    for s, m in picks:
        q[m] = max(q[m], s)
    return max(n, key=lambda m: (n[m], q[m], m))


def run(atlas, subs, nums, out, plt, st, save, root_dir):
    import figures as F
    from analyses import short_id
    models, metrics = DG.load(atlas, subs, root_dir)
    base = {r["model_id"]: r.get("base_model") for r in atlas["records"] if r.get("quant_method") == "none"}
    area_of = {s["id"]: s.get("area") for s in subs}
    fam = {m: family(m, base) for m in models}
    fam_of = fam.__getitem__
    rows = cells(models, metrics)
    if not rows:
        return
    sh, n_any = shares(rows, fam_of, "any")
    shc, n_com = shares(rows, fam_of, "commercial")
    shd, _ = shares(rows, developer, "any")
    cs = cand_shares(rows, fam_of, "any")
    c = concentration(sh)
    cc = concentration(shc)
    cd = concentration(shd)
    order = sorted(sh, key=lambda k: (-sh[k], k))
    top = order[:NTOP]
    ci, top1ci, effci = boot_share(rows, fam_of, sorted(set(sh) | set(NAMED)), "any")

    P = "x.ff."
    nums.set(P + "cells", n_any)
    nums.set(P + "cells.com", n_com)
    nums.set(P + "metrics", len({r["metric"] for r in rows}))
    nums.set(P + "tasks", len({r["sub"] for r in rows}))
    nums.set(P + "tiers", len(DG.TIERS))
    nums.set(P + "models", len({m for r in rows for m in r["win"]}))
    nums.set(P + "fams.scored", len({fam_of(m) for r in rows if r["lic"] == "any" for m in r["cands"]}))
    nums.set(P + "fams", c["n"])
    nums.set(P + "fams.com", cc["n"])
    nums.set(P + "top1.name", order[0])
    nums.set(P + "top1", c["top1"])
    nums.set(P + "top1.lo", top1ci[0])
    nums.set(P + "top1.hi", top1ci[1])
    nums.set(P + "top3", c["top3"])
    nums.set(P + "top3.names", ", ".join(order[:3]))
    nums.set(P + "eff", c["eff"], "{:.1f}")
    nums.set(P + "eff.lo", effci[0], "{:.1f}")
    nums.set(P + "eff.hi", effci[1], "{:.1f}")
    nums.set(P + "com.top1.name", max(shc, key=shc.get))
    nums.set(P + "com.top1", cc["top1"])
    nums.set(P + "com.eff", cc["eff"], "{:.1f}")
    nums.set(P + "dev.top1.name", max(shd, key=shd.get))
    nums.set(P + "dev.top1", cd["top1"])
    nums.set(P + "dev.eff", cd["eff"], "{:.1f}")
    for f in sorted(set(sh) | set(NAMED)):
        k = re.sub(r"[^a-z0-9]", "", f.lower())
        nums.set(P + f"share.{k}", sh.get(f, 0.0))
        nums.set(P + f"share.{k}.lo", ci[f][0])
        nums.set(P + f"share.{k}.hi", ci[f][1])
        nums.set(P + f"share.{k}.com", shc.get(f, 0.0))
        nums.set(P + f"cand.{k}", cs.get(f, 0.0))
    nums.set(P + "named.zero", ", ".join(f for f in NAMED if sh.get(f, 0) == 0 and shc.get(f, 0) == 0) or "none")
    nums.set(P + "named.share", sum(sh.get(f, 0) for f in NAMED))
    # the leading family's picks that third parties published (fine-tunes, VLMs on its backbone)
    lead = order[0]
    lw = [m for r in rows if r["lic"] == "any" for m in r["win"] if fam_of(m) == lead]
    nums.set(P + "top1.third", 100 * sum(1 for m in lw if developer(m) != lead) / max(len(lw), 1))
    nums.set(P + "top1.third.models", len({m for m in lw if developer(m) != lead}))

    # areas: how many areas each family leads at least one cell in
    areas_led = defaultdict(set)
    for r in rows:
        if r["lic"] == "any":
            for m in r["win"]:
                areas_led[fam_of(m)].add(area_of.get(r["sub"]))
    nums.set(P + "top1.areas", len(areas_led[lead]))
    nums.set(P + "areas.total", len({area_of.get(r["sub"]) for r in rows}))
    nums.set(P + "top1.areas.names", ", ".join(st.AREA_LABEL.get(a, a).lower().rstrip(".") for a in st.AREA_ORDER
                                               if a in areas_led[lead]))

    # does the leading family change with the tier (any license), or with the license need (same tier)?
    lead_of = {}
    for r in rows:
        fs = Counter(fam_of(m) for m in r["win"])
        lead_of[(r["metric"], r["tier"], r["lic"])] = fs.most_common(1)[0][0]
    ms = sorted({r["metric"] for r in rows})
    chg_t = [m for m in ms if len({lead_of[(m, t, "any")] for t in DG.TIERS if (m, t, "any") in lead_of}) > 1]
    nums.set(P + "tierchange", len(chg_t))
    pair = [(m, t) for m in ms for t in DG.TIERS if (m, t, "any") in lead_of and (m, t, "commercial") in lead_of]
    chg_l = [p for p in pair if lead_of[(p[0], p[1], "any")] != lead_of[(p[0], p[1], "commercial")]]
    nums.set(P + "licchange", len(chg_l))
    nums.set(P + "licchange.n", len(pair))
    nums.set(P + "licchange.pct", 100 * len(chg_l) / max(len(pair), 1))
    nocom = [(m, t) for m in ms for t in DG.TIERS if (m, t, "any") in lead_of and (m, t, "commercial") not in lead_of]
    nums.set(P + "nocom", len(nocom))

    # the paper's frontier rows (Table 2 and its harness-only appendix rows): best fitting model on the host tier
    fr = [(o[0], o[1], o[5][8], o[8], o[6]) for o in FRONTIER_OUT if o[5]]
    lic_of = {r["model_id"]: r.get("license_tier") for r in atlas["records"] if r.get("quant_method") == "none"}
    nums.set(P + "fr.n", len(fr))
    frf = Counter(family(x[2], base) for x in fr)
    nums.set(P + "fr.top1.name", frf.most_common(1)[0][0] if frf else "--")
    nums.set(P + "fr.top1", frf.most_common(1)[0][1] if frf else 0)
    nums.set(P + "fr.fams", len(frf))
    gap = [x for x in fr if x[3] in ("large", "edge-wins")]
    gapf = Counter(family(x[2], base) for x in gap)
    nums.set(P + "fr.gap.n", len(gap))
    nums.set(P + "fr.gap.fams", len(gapf))
    nums.set(P + "fr.gap.top1.name", gapf.most_common(1)[0][0] if gapf else "--")
    nums.set(P + "fr.gap.top1", gapf.most_common(1)[0][1] if gapf else 0)

    # table: per family with a pick, the metrics it leads on the host tier (any license), its best model + licence
    host_lead = defaultdict(list)
    for r in rows:
        if r["lic"] == "any" and r["tier"] == HOST:
            for m in r["win"]:
                host_lead[fam_of(m)].append((r["sub"], r["metric"], m, r["q"]))
    picks_by_fam = defaultdict(list)
    for r in rows:
        if r["lic"] == "any":
            for m in r["win"]:
                picks_by_fam[fam_of(m)].append((r["q"], m))
    lic_mix = {}
    L = [r"\begin{tabular}{@{}lrrp{0.36\textwidth}lll@{}}", r"\toprule",
         r"Family & Picks (\%) & Scored (\%) & Leads on the 16 GB laptop (task: metric) & Best model & Lic. & Comm. picks (\%) \\",
         r"\midrule"]
    for f in order:
        bm = best_model(picks_by_fam[f])
        tiers_ = Counter(lic_of.get(m) for _, m in picks_by_fam[f])
        lic_mix[f] = tiers_
        led = sorted({(sshort(F, s), mshort(F, mt)) for s, mt, _, _ in host_lead.get(f, [])})
        led_s = "; ".join(f"{a}: {b}" for a, b in led) or "--"
        L.append(f"{esc(f)} & {sh[f]:.1f} & {cs.get(f, 0):.1f} & {esc(led_s)} & {esc(short_id(bm))} & "
                 f"{lic_of.get(bm) or '?'} & {shc.get(f, 0):.1f} \\\\")
    for f in NAMED:
        if f not in sh:
            L.append(f"{esc(f)} & 0.0 & {cs.get(f, 0):.1f} & -- & -- & -- & {shc.get(f, 0):.1f} \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    (out / "tab_x_famfront.tex").write_text("% Generated by paper/family_frontier.py. Do not edit.\n" + "\n".join(L) + "\n")
    lead_best = best_model(picks_by_fam[lead])
    lead_lic = lic_of.get(lead_best)
    nums.set(P + "top1.best", short_id(lead_best))
    nums.set(P + "top1.best.lic", lead_lic or "?")
    nums.set(P + "top1.ab", 100 * sum(v for k, v in lic_mix[lead].items() if k in ("A", "B")) /
             max(sum(lic_mix[lead].values()), 1))
    allp = Counter(lic_of.get(m) for r in rows if r["lic"] == "any" for m in r["win"])
    nums.set(P + "ab", 100 * sum(v for k, v in allp.items() if k in ("A", "B")) / max(sum(allp.values()), 1))
    for f in order[:NTOP]:
        k = re.sub(r"[^a-z0-9]", "", f.lower())
        nums.set(P + f"{k}.host", len({mt for _, mt, _, _ in host_lead.get(f, [])}))
        nums.set(P + f"{k}.lic", "/".join(sorted(t for t in lic_mix[f] if t)))

    draw(rows, sh, shc, cs, ci, order, top, fam_of, lic_mix, metrics, subs, plt, st, save, F)


# --------------------------------------------------------------------------- figure

def draw(rows, sh, shc, cs, ci, order, top, fam_of, lic_mix, metrics, subs, plt, st, save, F):
    import matplotlib.patches as mp
    colors = dict(zip(top, st.CATEGORICAL[:NTOP]))
    code = {f: (f[0] if f not in ("Meta (other)",) else "F") for f in top}
    seen = set()
    for f in top:                       # unique one-letter codes for the grid
        ch = code[f]
        if ch in seen:
            ch = next(x for x in f.upper() + "XYZW" if x.isalpha() and x not in seen)
        code[f] = ch
        seen.add(ch)
    OTHER = st.GRAY_BG

    fig = plt.figure(figsize=(st.FULL, 6.3), layout="constrained")
    left, right = fig.subfigures(1, 2, width_ratios=[1.12, 1.0])
    axB = left.subplots(1, 1)
    axA, axC, axD = right.subplots(3, 1, gridspec_kw={"height_ratios": [1.15, 1.0, 1.0]})

    # A: share of best-fit picks (any license, with metric-bootstrap CI; commercial)
    fams = top + [f for f in NAMED if f not in top]
    y = np.arange(len(fams))
    a = [sh.get(f, 0) for f in fams]
    b = [shc.get(f, 0) for f in fams]
    lo = [a[i] - ci[f][0] for i, f in enumerate(fams)]
    hi = [ci[f][1] - a[i] for i, f in enumerate(fams)]
    axA.barh(y - 0.2, a, height=0.38, color=st.RED, label="Any license", xerr=[lo, hi],
             error_kw={"elinewidth": 0.7, "capsize": 1.5, "ecolor": st.GRAY_DARK})
    axA.barh(y + 0.2, b, height=0.38, color=st.BLUE, hatch="////", edgecolor="white", linewidth=0,
             label="Commercially usable")
    axA.set_yticks(y, fams)
    axA.invert_yaxis()
    axA.set_xlabel("Share of best-fit picks (%)")
    axA.legend(loc="lower right", fontsize=7, handlelength=1.2)
    axA.tick_params(axis="y", labelsize=8)

    # B: which family holds each cell (metric x tier, any license)
    ms = []
    for s in subs:
        for f in metrics:
            if f["sub"] == s["id"] and any(r["metric"] == f["metric"] for r in rows) and (s["id"], f["metric"]) not in ms:
                ms.append((s["id"], f["metric"]))
    tiers = DG.TIERS
    lead = {}
    for r in rows:
        if r["lic"] == "any":
            lead[(r["metric"], r["tier"])] = Counter(fam_of(m) for m in r["win"]).most_common(1)[0][0]
    for i, (sid, m) in enumerate(ms):
        for j, t in enumerate(tiers):
            f = lead.get((m, t))
            if f is None:
                continue
            col = colors.get(f, OTHER)
            axB.add_patch(mp.Rectangle((j, i), 1, 1, facecolor=col, edgecolor="white", linewidth=0.6))
            dark = col in (st.RED, st.BLUE, st.GRAY_DARK, st.RED_DARK, st.GRAY)
            axB.text(j + 0.5, i + 0.52, code.get(f, "·"), ha="center", va="center", fontsize=6,
                     color="white" if dark else st.INK)
    axB.set_xlim(0, len(tiers))
    axB.set_ylim(len(ms), 0)
    axB.set_xticks(np.arange(len(tiers)) + 0.5, [DG.TIER_LABEL[t] for t in tiers], rotation=60, ha="right", fontsize=7)
    axB.set_yticks(np.arange(len(ms)) + 0.5,
                   [f"{sshort(F, s)}: {mshort(F, m)}" for s, m in ms], fontsize=6.5)
    axB.tick_params(length=0)
    for sp in axB.spines.values():
        sp.set_visible(False)
    hs = [mp.Patch(facecolor=colors[f], label=f"{code[f]}  {f}") for f in top] + \
         [mp.Patch(facecolor=OTHER, label="·  Other")]
    left.legend(handles=hs, loc="outside lower center", ncol=3, fontsize=7, handlelength=1.0, columnspacing=0.8)

    # C: share of picks vs share of scored candidates
    allf = sorted(set(sh) | set(cs))
    xs = [cs.get(f, 0) for f in allf]
    ys = [sh.get(f, 0) for f in allf]
    lab = [f for f in allf if sh.get(f, 0) >= 5 or cs.get(f, 0) >= 5]
    for f, x, yv in zip(allf, xs, ys):
        if f in colors:
            axC.scatter(x, yv, s=22, color=colors[f], edgecolors="white", linewidths=0.4, zorder=3)
        else:
            axC.scatter(x, yv, s=9, facecolors="none", edgecolors=st.GRAY, linewidths=0.6, zorder=2)
    xm, ym = max(xs) * 1.3, max(ys) * 1.12
    axC.plot([0, min(xm, ym)], [0, min(xm, ym)], linestyle="--", color=st.GRAY, linewidth=0.8, zorder=1)
    # direct labels to the right of each point, pushed upward where two would overlap
    placed = []
    for f in sorted(lab, key=lambda f: sh.get(f, 0)):
        x, yv = cs.get(f, 0), sh.get(f, 0)
        ty = yv
        for px, py in sorted(placed, key=lambda p: p[1]):
            if abs(px - x) < 0.3 * xm and abs(ty - py) < 0.075 * ym:
                ty = py + 0.075 * ym
        placed.append((x, ty))
        axC.annotate(f, (x, yv), xytext=(x + 0.025 * xm, ty), fontsize=6.5, color=st.INK, va="center",
                     arrowprops={"arrowstyle": "-", "color": st.GRAY, "linewidth": 0.4,
                                 "shrinkA": 0, "shrinkB": 2} if abs(ty - yv) > 0.03 * ym else None)
    axC.set_xlim(0, xm)
    axC.set_ylim(0, ym)
    axC.set_xlabel("Share of scored candidates (%)")
    axC.set_ylabel("Share of picks (%)")

    # D: license tiers of each family's picks
    yy = np.arange(len(top))
    left_ = np.zeros(len(top))
    for t in st.TIER_ORDER:
        v = np.array([100 * lic_mix[f].get(t, 0) / max(sum(lic_mix[f].values()), 1) for f in top])
        axD.barh(yy, v, left=left_, color=st.TIER_COLOR.get(t), hatch=st.TIER_HATCH.get(t, ""),
                 edgecolor="white", linewidth=0.4, label=st.TIER_LABEL[t], height=0.7)
        left_ += v
    axD.set_yticks(yy, top)
    axD.invert_yaxis()
    axD.set_xlim(0, 100)
    axD.set_xlabel("License tier of the family's picks (%)")
    axD.tick_params(axis="y", labelsize=8)
    axD.legend(loc="upper center", bbox_to_anchor=(0.45, -0.42), ncol=3, fontsize=6.5, handlelength=1.0,
               columnspacing=0.7)

    st.panel_labels([axB, axA, axC, axD])   # A = grid (left), B = shares, C = picks vs scored, D = licenses
    save(fig, "fig_x_famfront")
