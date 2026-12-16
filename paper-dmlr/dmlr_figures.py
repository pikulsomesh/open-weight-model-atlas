#!/usr/bin/env python3
"""Generated figures, tables and numbers for the DMLR data paper (paper-dmlr/).

Runs paper/figures.py unchanged (same snapshot, same numbers as the arXiv r38 build), at the DMLR text width,
with these changes that keep language-model selection results out of this paper:
  * Figure 1E draws no measured GPQA run (that result belongs to the companion study);
  * a new Figure (fig_dmlr_fields) shows the measurement fields: non-text int8 retention by size band,
    the speed model against measurement, and the share of non-text models meeting a speed bar;
  * extra keys (dmlr.*) for non-text retention, written to generated/numbers_dmlr.tex.

With --nmi-rules SNAPSHOT (a second run, into its own --out; paper-nmi/build_all.sh through build_generated.sh's
NMI_RULES_OUT), the frontier table, Figure 1E, the replay figures, the measured compute-tier matrix and the local
toolkit are drawn under the NMI paper's fit and credit rules (paper-nmi/rules_nmi.py, from paper-nmi/reach_bounds.py)
instead of the catalog's default rule. The default run, and so the DMLR paper, is unchanged.

Run through paper-dmlr/build_generated.sh, which pins every input (see README.md)."""
import argparse
import json
import re
import statistics
import sys
import subprocess
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
METRIC_NAME = {"librispeech_clean_wer": "word accuracy (LibriSpeech)", "ade20k_miou": "mIoU (ADE20K)",
               "coco_box_miou": "mIoU (COCO, box prompt)"}


NON_ENGLISH = re.compile(r"kotoba|hindi|hinglish|pathumma|-th-|zulu|arabic|quran|japanese|thai", re.I)


def load_items(root):
    """Per-item harness results: {(model, metric, precision): {item_id: item}} (later runs override)."""
    import gzip
    out = {}
    for f in sorted((root / "data/measured/quality/items").glob("*.jsonl.gz")):
        for line in gzip.open(f, "rt"):
            rec = json.loads(line)
            rid = rec.get("record_id", "")
            suffix = rid.rsplit("::", 1)[-1]
            prec = "int8" if "int8" in suffix else ("fp32" if suffix in ("original", "f32", "fp32") else None)
            if prec is None:
                continue
            for k, v in rec.items():
                if isinstance(v, list) and v and isinstance(v[0], dict) and "id" in v[0]:
                    out.setdefault((rec["model_id"], k, prec), {}).update({x["id"]: x for x in v})
    return out


def paired_ci(items, model, metric, B=2000):
    """Absolute FP32 and int8 values on the shared items and a paired bootstrap 95% CI of retention.
    ASR: word accuracy 1 - WER (word-weighted); segmentation: mean per-image IoU."""
    import numpy as np
    a, b = items.get((model, metric, "fp32")), items.get((model, metric, "int8"))
    if not a or not b:
        return None
    ids = sorted(set(a) & set(b))
    if len(ids) < 10:
        return None
    rng = np.random.default_rng(0)
    idx = rng.integers(0, len(ids), (B, len(ids)))
    if "wer" in metric:
        w = np.array([a[i]["words"] for i in ids], float)
        er = np.array([a[i]["errors"] for i in ids], float)
        eq = np.array([b[i]["errors"] for i in ids], float)
        acc = lambda e, ww: 1 - e.sum(-1) / ww.sum(-1)
        ref, q = acc(er, w), acc(eq, w)
        bs = 100 * np.clip(acc(eq[idx], w[idx]), 0, None) / acc(er[idx], w[idx])
        return {"ref": 100 * ref, "q": 100 * max(q, 0), "n": len(ids),
                "lo": float(np.percentile(bs, 2.5)), "hi": float(np.percentile(bs, 97.5))}
    # segmentation: the released mIoU averages over classes, which needs per-class pixel counts that the
    # item files do not store, so no interval is computed; the item count is still reported
    return {"n": len(ids), "lo": None, "hi": None}


def csv_values(root):
    """{(model, metric, precision): value} from the harness CSVs (precision = last token of settings)."""
    import csv as _csv
    out = {}
    for f in sorted((root / "data/measured/quality").glob("*.csv")):
        for r in _csv.DictReader(f.open()):
            if r.get("evidence_level") != "MEASURED":
                continue
            prec = r["settings"].split(";")[-1].strip()
            try:
                out[(r["source_model"], r["metric"], prec)] = float(r["value"])
            except ValueError:
                pass
    return out



TIER_ORDER = [("sbc_4g", "Board 4\\,GB"), ("cpu_4c_8g", "CPU 8\\,GB"), ("phone_8g", "Phone 8\\,GB"),
              ("apple_8g", "Mac 8\\,GB"), ("jetson_8g", "Jetson 8\\,GB"), ("sbc_8g", "Board 8\\,GB"),
              ("gpu_8g", "GPU 8\\,GB"), ("cpu_4c_16g", "CPU 16\\,GB (measured speed)"), ("apple_16g", "Mac 16\\,GB"),
              ("gpu_16g", "GPU 16\\,GB")]


def tier_usable(root):
    """Usable memory per tier, as the pipeline computes it (compute_tiers.yaml + pipeline.yaml fit_fallback)."""
    import yaml
    ct = yaml.safe_load((root / "config/compute_tiers.yaml").read_text())
    fb = yaml.safe_load((root / "config/pipeline.yaml").read_text())["fit_fallback"]["by_class"]
    out = {}
    for t in ct["tiers"]:
        u = (t.get("usable_mem_gb") or {}).get("value")
        if u is None:
            c = fb.get(t.get("class"), {})
            u = t["memory_gb"] * c["share"] if "share" in c else t["memory_gb"] - c.get("reserve_gb", 0.0)
        out[t["id"]] = u
    return out


def tier_sensitivity(atlas, root, out, nums, F):
    """P4-26: per-tier memory sensitivity. Edge models that fit, and task cells (best scored model that fits)
    that change, when (a) tight files are excluded, (b) text and vision GGUF files of >= 2 GB need the largest
    measured excess over the computed need (memory check), (c) both."""
    recs = atlas["records"]
    usable = tier_usable(root)
    buf = None
    m = re.search(r"\\AtlasSet\{mem\.diff\.max\}\{([0-9.]+)\}", (out / "numbers.tex").read_text())
    buf = float(m.group(1)) if m else 1.43
    edge = {r["model_id"] for r in recs if r.get("role") == "edge"}
    # best published/measured task score per model (from the model's original record)
    score = defaultdict(dict)
    for r in recs:
        for sid, ns in (r.get("norm_score") or {}).items():
            if ns and ns.get("value") is not None and ns.get("evidence_level") in ("MEASURED", "PUBLISHED"):
                score[sid][r["model_id"]] = max(ns["value"], score[sid].get(r["model_id"], -1e9))

    def feasible(r, t, strict, extra):
        cf = (r.get("compute_fit") or {}).get(t)
        if cf not in F.FEASIBLE:
            return False
        if strict and cf != "fits":
            return False
        if extra and r.get("area") in ("text", "vision") and r.get("format") == "gguf" and (r.get("disk_gb") or 0) >= 2.0:
            mm = r.get("min_mem_gb")
            if mm is None or mm + buf > usable[t] * (0.9 if strict else 1.0):
                return False
        return True

    def fit_set(t, strict, extra):
        ok = [r for r in recs if feasible(r, t, strict, extra)]
        orig = {r["model_id"] for r in ok if r.get("quant_method") == "none"}
        return {r["model_id"] for r in ok if (F.bits_of(r) or 16) >= F.MIN_FIT_BITS
                and (r.get("quant_method") != "torch_dynamic" or r["model_id"] in orig)} & edge

    def cells(fs):
        best = {}
        for sid, sc in score.items():
            c = [(v, mid) for mid, v in sc.items() if mid in fs]
            if c:
                best[sid] = max(c)[1]
        return best

    rows, tot = [], defaultdict(int)
    for t, label in TIER_ORDER:
        if t not in usable:
            continue
        base = fit_set(t, False, False)
        b_cells = cells(base)
        vals = [f"{len(base):,}"]
        for k, (strict, extra) in (("strict", (True, False)), ("buf", (False, True)), ("both", (True, True))):
            fs = fit_set(t, strict, extra)
            c = cells(fs)
            ch = sum(1 for sid in set(b_cells) | set(c) if b_cells.get(sid) != c.get(sid))
            tot[k + ".cells"] += ch
            tot[k + ".models"] += len(base) - len(fs)
            vals.append(f"{len(fs):,} ({ch})")
        tot["cells"] += len(b_cells)
        rows.append(f"{label} & {usable[t]:.1f} & " + " & ".join(vals) + " \\\\")
    for k, v in tot.items():
        nums.set(f"dmlr.tiersens.{k}", f"{v:,}")
    nums.set("dmlr.tiersens.buf", f"{buf:.2f}")
    (out / "tab_dmlr_tiersens.tex").write_text("\n".join([
        "% Generated by paper-dmlr/dmlr_figures.py. Do not edit.",
        r"\begin{tabular}{@{}lrrrrr@{}}", r"\toprule",
        r"Tier & Usable (GB) & As released & No tight files & +buffer & Both \\", r"\midrule",
        *rows, r"\bottomrule", r"\end{tabular}"]) + "\n")


CHANGELOG_ROWS = [  # (label, key) shown before/after in the changelog appendix
    ("Models cataloged", "models.total"), ("Edge models", "edge.models"), ("Reference models", "models.reference"),
    ("Files on the Hub", "dmlr.files.hub"), ("Load-time int8 variants", "dmlr.files.loadtime"),
    ("Edge models with a score", "edge.models.scored"), ("Edge models released in 2026", "dmlr.fmt.releases2026"),
    (r"\ldots{} of them scored", "x.retro.scored.2026"),
    ("Models with a hand-audited license", "license.curated.n"), (r"Tier A share (\%)", "license.all.A.pct"),
    (r"Tier E share (\%)", "license.all.E.pct"),
    (r"Edge models that fit 16\,GB", "fitsens.base.n"), ("Released cells that fit or are tight", "x.qaudit.cells"),
    ("Cells labelled fits whose named file is tight", "x.qaudit.mislab"),
    (r"\lev{predicted} LLM speeds", "x.qaudit.speeds"),
    (r"Gap metrics (\frontierref)", "frontier.large.n"),
    (r"Gap, median (\%)", "frontier.large.ratio.median"), (r"Gap, min (\%)", "frontier.large.ratio.min"),
    (r"Gap, max (\%)", "frontier.large.ratio.max"),
    ("Metrics with no commercial cost", "gap.nzero"), ("Metrics with a commercial comparison", "gap.nmetrics"),
    (r"Non-text metrics within 5\%", "fig1.near"), (r"Replay median, Dec 2024 (\%)", "x.retro.gap.202412.median"),
    (r"Replay median, Dec 2025 (\%)", "x.retro.gap.202512.median"), ("Tasks with a limited reference", "refs.limited.n"),
]
RULES = [("R1", "R1_int8_fit_without_original", "load-time int8 variant fits where its original does not"),
         ("R2", "R2_null_params_models", "model without a parameter count (all became references)"),
         ("R3", "R3_cpu_speed_on_gpu_tier", "CPU-calibrated speed predicted on a GPU tier"),
         ("R4", "R4_license_lineage_suspects", "Llama or Gemma derivative without a base model, tier A or B"),
         ("R5", "R5_low_bit_picks", "matrix cell names a file below 3.5 bits"),
         ("R6", "R6_more_permissive_than_base", "tier more permissive than the declared base model's"),
         ("R7", "R7_reference_eligibility", "reference without a weight file or canonical score"),
         ("R8", "R8_published_score_dated_at_build", "published score dated with the build date")]


def changelog_table(out, nums):
    """C1: before/after numbers for the corrected snapshot. 'Before' = the paper's numbers on snapshot 2026-12
    (paper-dmlr/prior/, generated by build_generated.sh without SNAPSHOT_FILE); 'after' = this build."""
    repo = Path(__file__).resolve().parent.parent
    def load(fs):
        d = {}
        for f in fs:
            if f.exists():
                d.update(re.findall(r"\\AtlasSet\{([^}]*)\}\{(.*)\}\s*$", f.read_text(), re.M))
        return d
    prior = Path(__file__).resolve().parent / "prior"
    before = load([prior / "numbers_2026-12.tex", prior / "numbers_dmlr_2026-12.tex"])
    after = {**load([out / "numbers.tex"]), **{k: str(v) for k, v in nums.vals.items()}}
    if not before:
        return
    rows = []
    for lab, k in CHANGELOG_ROWS:
        b, a = before.get(k), after.get(k)
        if b is None:
            continue
        a = a if a is not None else "?"
        mark = "" if a == b else r"$\ast$"
        rows.append(f"{lab} & {b} & {a}{mark} \\\\")
    rb = {}
    ver = after.get("atlas.version", "")
    # 'before' = tools/check_snapshot_rules.py on the 2026-12 file (prior/); 'after' = the workflow's check
    for tag, f in (("before", prior / "rules_2026-12.txt"), ("after", repo / "snapshots" / ver / "rules_after.txt")):
        if f.exists():
            rb[tag] = dict(re.findall(r"^(R\d_\w+): (\d+)", f.read_text(), re.M))
    ident = repo / "snapshots" / ver / "rebuild_identity.txt"
    if ident.exists():
        t = ident.read_text()
        m = re.search(r"records_new=(\d+) records_committed=(\d+) identical=(\w+)", t)
        if m:
            nums.set("dmlr.ident.records", f"{int(m.group(1)):,}")
            nums.set("dmlr.ident.result", "identical" if m.group(3) == "True" else "not identical")
    if len(rb) == 2:
        rows.append(r"\midrule")
        for short, key, desc in RULES:
            rows.append(f"{short}: {desc} & {int(rb['before'].get(key, 0)):,} & {int(rb['after'].get(key, 0)):,} \\\\")
            nums.set(f"dmlr.rule.{short}.before", f"{int(rb['before'].get(key, 0)):,}")
            nums.set(f"dmlr.rule.{short}.after", f"{int(rb['after'].get(key, 0)):,}")
    (out / "tab_dmlr_changelog.tex").write_text("\n".join([
        "% Generated by paper-dmlr/dmlr_figures.py. Do not edit.",
        r"\begin{tabular}{@{}lrr@{}}", r"\toprule", f"Quantity & 2026-12 & {ver} \\\\", r"\midrule",
        *rows, r"\bottomrule", r"\end{tabular}"]) + "\n")
    for k in ("x.qaudit.mislab", "x.qaudit.cells", "x.qaudit.speeds", "models.total", "edge.models"):
        if k in before:
            nums.set("dmlr.prev." + k, before[k])

def install_nmi_rules(F, AN, unflagged, snapshot):
    """NMI paper rules (paper-nmi/rules_nmi.py) for the frontier table (Extended Data Table 1), Figure 1E, the replay
    (Figure 2, Extended Data Fig. 4), the measured compute-tier matrix (Extended Data Fig. 5) and the toolkit (Extended
    Data Table 4). The pinned functions run unchanged; their fit inputs are replaced: per (model, task, metric) credit
    from rules_nmi instead of the catalog's per-model fit, and the arena as an expected win rate."""
    import rules_nmi as RN
    import reach_bounds as RB
    from figures import tiers as _tiers
    rules = RN.Rules(snapshot, tiers=tuple(_tiers()))
    rows = {(o["sid"], o["metric"]): o for o in rules.rows()}
    MP = ("MEASURED", "PUBLISHED")
    keys = {}          # nmi.fr.* numbers of the rewritten frontier table and Figure 1E (numbers_nmi_rules.tex)
    _cache = {}

    def credit(mid, sid, metric, tier=RN.TIER):
        k = (mid, sid, metric, tier)
        if k not in _cache:
            _cache[k] = rules.credit(mid, sid, metric, tier) if metric is not None else \
                (None, rules.credit_sub(mid, sid, tier))
        return _cache[k]

    # Extended Data Table 1 and Figure 1E: the pinned frontier table runs as before (its numbers are not used by the
    # NMI paper); its table and the rows of Figure 1E are then rewritten from the rules' per-metric bounds.
    _ft = F.frontier_table

    def frontier_table(atlas_, subs_, rows_, nums_):
        res = _ft(atlas_, subs_, rows_, nums_)
        lic = {r["model_id"]: r.get("license_tier") for r in F.originals(atlas_["records"])}
        out, frows = [], []
        for o in F.FRONTIER_OUT:
            s_, m, n, nb, top, _be, _ratio, _rn, cls0, _rlo, pts, hib = o
            R = rows.get((s_["id"], m["id"]))
            if R is None or R["n"] != n:
                raise SystemExit(f"nmi rules: {s_['id']}/{m['id']}: n {n} vs {R and R['n']}")
            kind = m.get("kind")
            cand = [x for x in R["pts"] if x["up"]]
            eq1 = lambda x: None if x is None else F.per_metric_score(x["v"], R["top"]["v"], kind, hib)
            harness_only = all(x[4] == "MEASURED" for x in pts)
            if not cand:
                cls = "no-edge"
            elif not nb or harness_only:
                cls = "by-design"
            else:
                cls = "large" if eq1(R["bu"]) < 99.95 else "edge-wins"
            out.append((s_, m, n, nb, top, R["bu"], R["up"], R["up_rng"], cls, R["lo"]))
            if cls in ("large", "edge-wins"):
                key = (lambda x: x["v"]) if hib else (lambda x: -x["v"])

                def best(cap, ab=False):
                    c = [x for x in cand if x["p"] and x["p"] <= cap and (not ab or lic.get(x["id"]) in ("A", "B"))]
                    return eq1(max(c, key=key)) if c else None
                # Eq. 1 values, as the pinned drawing expects (it labels the arena with half of them: the win rate)
                frows.append((s_, m, best(1e9), best(F.CORE_MAX_PARAMS), best(F.EDGE_MAX_PARAMS),
                              best(F.EDGE_MAX_PARAMS, True), nb, n, cls, eq1(R["bl"]), top[0] * top[6]))
        F.FRONTIER_ROWS[:] = frows
        # numbers of the Supplementary text on this table and Figure 1E (as the pinned frontier.* / fig1.* keys)
        cls_of = [(o, o[8]) for o in out]
        for c in ("large", "edge-wins", "by-design", "no-edge"):
            keys[f"nmi.fr.{c.replace('-', '')}.n"] = sum(1 for _, c_ in cls_of if c_ == c)
        keys["nmi.fr.metrics.n"] = len(out)
        keys["nmi.fr.edgewins.names"] = ", ".join(F.METRIC_SHORT.get(o[1]["id"], o[1]["id"]) for o in
                                                  sorted(out, key=lambda o: -o[3]) if o[8] == "edge-wins")
        LONGM = {"swebench_verified": "SWE-bench Verified", "t2i_arena": "the text-to-image arena",
                 "edit_arena": "the image-edit arena"}
        nn = [LONGM.get(o[1]["id"], F.METRIC_SHORT.get(o[1]["id"], o[1]["id"])) for o in out if o[8] == "no-edge"]
        keys["nmi.fr.noedge.names"] = (", ".join(nn[:-1]) + (" and " if len(nn) > 1 else "") + nn[-1]) if nn else "none"
        lg = [o[6] for o in out if o[8] == "large" and o[1].get("kind") != "arena_elo"]
        if lg:
            keys["nmi.fr.large.ratio.min"], keys["nmi.fr.large.ratio.max"] = f"{min(lg):.0f}", f"{max(lg):.0f}"
            keys["nmi.fr.large.ratio.n"] = len(lg)
        counted = [r for r in frows if r[0]["id"] not in F.UNDER_REVIEW]
        near = [r for r in counted if any(v is not None and v >= 95 for v in r[2:5])]
        keys["nmi.fr.fig1.rows"] = len(counted)
        keys["nmi.fr.fig1.near"] = len(near)
        keys["nmi.fr.fig1.text.rows"] = sum(1 for r in counted if r[0]["area"] == "text")
        keys["nmi.fr.fig1.text.near"] = sum(1 for r in near if r[0]["area"] == "text")
        keys["nmi.fr.fig1.near.names"] = ", ".join(f"{F.short_sub(r[0]['id'])} ({F.SHORT_METRIC.get(r[1]['id'], r[1]['id'])})"
                                                   for r in near)
        # Supplementary table of the models behind each row (as names_table above, under these rules)
        def nm(t):
            e = t.replace("_", "\\_").replace("&", "\\&")
            return ("\\texttt{" + e.split(":", 1)[1] + "}$^h$") if t.startswith("leaderboard:") else ("\\texttt{" + e + "}")
        nl = []
        for s_, m, n, nb, top, bu, up, rn, cls, lo in out:
            if not nb:
                continue
            R = rows[(s_["id"], m["id"])]
            metric = F.SHORT_METRIC.get(m["id"], m["id"]).replace("_", " ")
            nl.append(f"{s_['id'].split('.', 1)[-1].replace('_', ' ')} & {metric} & {nm(R['top']['id'])} & "
                      f"{nm(R['bu']['id']) if R['bu'] else '--'} & {nm(R['bl']['id']) if R['bl'] else '--'} \\\\")
        (F.OUT_DIR_HOLDER[0] / "tab_dmlr_frontier_names.tex").write_text("\n".join([
            "% Generated by paper-dmlr/dmlr_figures.py --nmi-rules (paper-nmi/rules_nmi.py). Do not edit.",
            r"\begin{tabular}{@{}lllll@{}}", r"\toprule",
            r"Task & Metric & Best open model & Best that fits (upper bound) & Best that fits (lower bound) \\",
            r"\midrule", *nl, r"\bottomrule", r"\end{tabular}"]) + "\n")

        def esc(x):
            return str(x).replace("_", r"\_")

        def size(p):
            return "?" if not p else (f"{p / 1e9:.0f}B" if p >= 10e9 else f"{p / 1e9:.1f}B")
        f0 = lambda v: "--" if v is None else f"{v:.0f}"
        order = {"large": 0, "edge-wins": 1, "by-design": 2, "no-edge": 3}
        body, design = [], []
        for s_, m, n, nb, top, bu, up, rn, cls, lo in sorted(out, key=lambda o: (order[o[8]], -(o[6] or 0))):
            if cls != "by-design" and not nb:    # no model fits and none above 10B is scored: in neither table
                continue
            l_ = F.short_sub(s_["id"])
            if len({o[0]["id"] for o in out if F.short_sub(o[0]["id"]) == l_}) > 1:
                l_ = f"{l_.replace('reasoning', 'reas.')} ({F.AREA_LABEL[s_['area']].lower()})"
            mname = esc(F.METRIC_SHORT.get(m["id"], m["name"].split(" (")[0]))
            if n < 20 and cls != "by-design":
                mname += "$^\\dagger$"
            if m["id"] in F.STALE_REF:
                mname += "$^\\#$"
            if m.get("kind") == "arena_elo" and bu:
                mname += "$^w$"          # expected win rate against the reference, percent
            if cls == "by-design":   # Supplementary table of metrics on which no model above 10B is scored
                design.append(f"{esc(l_)} & {mname} & {n} & {size(top[1])} & {size(bu['p']) if bu else '--'} & "
                              f"{f0(lo)} & {f0(up)} & {f0(rn) if bu else '--'} \\\\")
                continue
            body.append(f"{esc(l_)} & {mname} & {n} & {nb} & {size(top[1])} & {size(bu['p']) if bu else '--'} & "
                        f"{f0(lo)} & {f0(up)} & {f0(rn) if bu else '--'} & {F.CLS_SHORT[cls]} \\\\")
        (F.OUT_DIR_HOLDER[0] / "tab_frontier.tex").write_text("\n".join([
            "% Generated by paper-dmlr/dmlr_figures.py --nmi-rules (paper-nmi/rules_nmi.py). Do not edit.",
            r"\begin{tabular}{@{}llrrrrrrrl@{}}", r"\toprule",
            r"Task & Metric & $n$ & $>$10B & Best & Edge & Lower & Upper & Rng. & Class \\", r"\midrule",
            *body, r"\bottomrule", r"\end{tabular}"]) + "\n")
        (F.OUT_DIR_HOLDER[0] / "tab_frontier_design.tex").write_text("\n".join([
            "% Generated by paper-dmlr/dmlr_figures.py --nmi-rules (paper-nmi/rules_nmi.py). Do not edit.",
            r"\begin{tabular}{@{}llrrrrrr@{}}", r"\toprule",
            r"Task & Metric & $n$ & Best & Edge & Lower & Upper & Rng. \\", r"\midrule",
            *design, r"\bottomrule", r"\end{tabular}"]) + "\n")
        return res
    F.frontier_table = frontier_table

    # Replay (Figure 2A-B, Extended Data Fig. 4): a model fits on a metric if one of its files is credited there
    _fp = AN.frontier_points

    def frontier_points(atlas_, subs_):
        res = _fp(atlas_, subs_)
        for f in res:
            for x in f["pts"]:
                x["fit_orig"], x["fit"] = credit(x["model"], f["sub"], f["metric"])
        return res
    AN.frontier_points = frontier_points
    # the arena is a rating: its win rate is not drawn on the ratio axis of Figure 2A nor pooled in its median
    _dr = AN.draw_retro

    def draw_retro(axes, st, rt):
        rt2 = dict(rt, rows=[dict(r, big=False) if r["metric"] == RB.ARENA else r for r in rt["rows"]])
        return _dr(axes, st, rt2)
    AN.draw_retro = draw_retro
    _drg = AN.draw_retro_grid

    def draw_retro_grid(fig, st, rt):
        return _drg(fig, st, dict(rt, rows=[r for r in rt["rows"] if r["metric"] != RB.ARENA]))
    AN.draw_retro_grid = draw_retro_grid

    # Extended Data Fig. 5: measured / published scores of edge models credited on the task and tier
    _rd = F.reach_data

    def reach_data(atlas_, subs_, tier_ids_, nums_, mode="all"):
        res = _rd(atlas_, subs_, tier_ids_, nums_, mode=mode)
        if mode != "mp":
            return res
        v1 = res[0]
        orig = [r for r in F.originals(atlas_["records"]) if r.get("role") == "edge"]
        fit_tiers = {t for r in atlas_["records"] for t in (r.get("compute_fit") or {})}   # tiers the pipeline fits
        grids = {}
        for frontier in ("overall", "commercial"):
            g = {}
            for s_ in v1:
                for t in tier_ids_:
                    vals = []
                    for r in (orig if t in fit_tiers else ()):
                        ns = (r.get("norm_score") or {}).get(s_["id"]) or {}
                        if ns.get("evidence_level") not in MP or not credit(r["model_id"], s_["id"], None, t)[1]:
                            continue
                        if frontier == "overall":
                            vals.append(ns.get("value"))
                        elif r.get("license_tier") in ("A", "B"):
                            vals.append(ns.get("value_commercial"))
                    vals = [v for v in vals if v is not None]
                    g[(s_["id"], t)] = max(vals) if vals else None
            grids[frontier] = g
        return v1, grids
    F.reach_data = reach_data

    # Extended Data Table 4: the pinned toolkit picks per task from files whose 16 GB fit and memory need are the
    # rules' for that task (safety-flagged models removed first, as in the default run)
    import analyses as _A0
    _tk_pin = _TK_PIN[0]
    HOST = RN.TIER

    def toolkit(atlas_, subs_, nums_, path_):
        a_ = unflagged(atlas_)
        v1 = [s_ for s_ in subs_ if s_.get("scope") == "v1"]
        cands = defaultdict(set)
        for r in a_["records"]:
            if r.get("quant_method") == "none" and r.get("role") == "edge" and r.get("license_tier") in ("A", "B"):
                for sid, ns in (r.get("norm_score") or {}).items():
                    if ns and ns.get("value") is not None and ns.get("evidence_level") != "PREDICTED":
                        cands[sid].add(r["model_id"])
        picked = []
        for s_ in v1:
            ms = [m["id"] for m in s_.get("primary_metrics") or []] or [None]
            st_ = {}
            for mid in cands.get(s_["id"], ()):
                fs = rules.file_statuses(mid, s_["id"], ms[0], HOST)
                o_ok = any(f["orig"] and z in RN.FEASIBLE for f, z, _ in fs)
                for f, z, _ in fs:
                    ok = z in RN.FEASIBLE and (f["qm"] != "torch_dynamic" or o_ok)
                    st_[f["id"]] = (z if ok else ("no" if z in RN.FEASIBLE or z == "no" else "unknown"), f["need"])
            recs = []
            for r in a_["records"]:
                if r["id"] in st_:
                    z, need = st_[r["id"]]
                    r = dict(r, compute_fit=dict(r.get("compute_fit") or {}, **{HOST: z}), min_mem_gb=need)
                recs.append(r)
            picked += _tk_pin(dict(a_, records=recs), [s_], F.Numbers(False), Path("/tmp/tab_x_toolkit_part.tex"))
        # table as the pinned toolkit writes it, from the per-task picks
        distinct = {b[3]["id"]: b[3] for _, b in picked}
        tot = sum(f["disk_gb"] for f in distinct.values())
        L = [r"\begin{tabular}{@{}llrlrrr@{}}", r"\toprule",
             r"Task & Model & Params & File & GB & Mem. & Score \\", r"\midrule"]
        for sid, (sc, so, o, f) in picked:
            fl = f.get("quant_type") or f.get("format")
            pp = o.get("params_total") or 0
            ptxt = f"{pp / 1e9:.2g}B" if pp >= 1e8 else f"{pp / 1e6:.2g}M"
            g = f["disk_gb"]
            head = f"\\texttt{{{_A0.esc(sid)}}} & {_A0.esc(_A0.short_id(o['model_id'])[:36])} & {ptxt} & {_A0.esc(str(fl))} & "
            L.append(head + (f"{g:.1f} & " if g >= 0.1 else f"{g:.2g} & "))
            flag = r"$^\dagger$" if str(fl).upper() == "INT8" and g > _A0.STREAM_GB else ""
            L[-1] += f"{(f.get('min_mem_gb') or 0):.1f}{flag} & {sc:.0f} \\\\"
        L += [r"\midrule", f"Total, {len(distinct)} distinct files & & & & {tot:.1f} & & \\\\", r"\bottomrule",
              r"\end{tabular}"]
        path_.write_text("\n".join(L) + "\n")
        return picked
    AN.toolkit = toolkit
    return keys


_TK_PIN = [None]   # the pinned analyses.toolkit, before any wrapper (set in main)

def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True, help="checkout whose paper/ and data are used (pinned worktree)")
    ap.add_argument("--atlas", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--nmi-rules", metavar="SNAPSHOT",
                    help="draw the frontier items under the NMI paper's rules (paper-nmi/rules_nmi.py) from this snapshot")
    a = ap.parse_args(argv)
    root = Path(a.root).resolve()
    sys.path.insert(0, str(root / "paper"))
    # Figures from paper/figures.py keep their ICML print width (6.75 in) and are set at the DMLR text width
    # (6.0 in) in LaTeX; the figure added here is drawn at 6.0 in.
    import figures as F

    def draw_edge_metric(ax, st, rows):
        saved = dict(F.GPQA_MEAS)
        F.GPQA_MEAS.clear()            # no measured 4-bit GPQA crosses in the data paper
        _orig_draw(ax, st, rows)
        F.GPQA_MEAS.update(saved)
        leg = ax.get_legend()
        if leg is not None:            # drop the "measured 4-bit" legend entry
            hs = [h for h in leg.legend_handles if h.get_label() != "measured 4-bit"]
            leg.remove()
            ax.legend(handles=hs, loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=3,
                      handletextpad=0.1, columnspacing=0.8)
    _orig_draw = F.draw_edge_metric
    F.draw_edge_metric = draw_edge_metric
    F.gpqa_measured_ratios = lambda root_, ref: {}

    # Table 2 names: the best model and the best scored model that fits, per metric, on the same
    # (hand-resolved) atlas that frontier_table sees. Same selection rules as frontier_table.
    def names_table(atlas, subs):
        fits = F.fitting_models(atlas["records"])
        recs = F.originals(atlas["records"])
        fits_orig = {r["model_id"] for r in recs
                     if any((r.get("compute_fit") or {}).get(t) in F.FEASIBLE for t in F.EDGE_TIERS)}
        lines = []
        for s_ in subs:
            if s_["scope"] != "v1" or s_.get("proxy_of") or s_["id"] == "text.small_edge":
                continue
            sid = s_["id"]
            pool = [r for r in recs if (((r.get("norm_score") or {}).get(sid) or {}).get("evidence_level")
                                        in ("MEASURED", "PUBLISHED"))]
            for m in s_.get("primary_metrics") or []:
                hib = m.get("higher_is_better", True)
                pts = []
                for r in pool:
                    v = (r.get("raw_scores") or {}).get(m["id"]) or {}
                    if v.get("value") is None or v.get("evidence_level") not in ("MEASURED", "PUBLISHED"):
                        continue
                    pts.append((v["value"], F.model_params(r), r["model_id"] in fits, r["model_id"],
                                r["model_id"] in fits_orig))
                if not pts:
                    continue
                nbig = sum(1 for x in pts if x[1] and x[1] > F.EDGE_MAX_PARAMS)
                key = (lambda x: x[0]) if hib else (lambda x: -x[0])
                top = max(pts, key=lambda x: (key(x), -(x[1] or 1e15)))
                edge = [x for x in pts if x[1] and x[1] <= F.EDGE_MAX_PARAMS and x[2]]
                be = max(edge, key=key) if edge else None
                lo = [x for x in edge if x[4]]
                bl = max(lo, key=key) if lo else None
                if not nbig:
                    continue
                esc = lambda t: t.replace("_", "\\_").replace("&", "\\&")
                nm = lambda t: ("\\texttt{" + esc(t.split(":", 1)[1]) + "}$^h$") if t.startswith("leaderboard:") \
                    else ("\\texttt{" + esc(t) + "}")
                metric = F.SHORT_METRIC.get(m["id"], m["id"]).replace("_", " ")
                lines.append(f"{esc(sid.split('.', 1)[-1].replace('_', ' '))} & {esc(metric)} & "
                             f"{nm(top[3])} & {nm(be[3]) if be else '--'} & {nm(bl[3]) if bl else '--'} \\\\")
        (out / "tab_dmlr_frontier_names.tex").write_text("\n".join([
            "% Generated by paper-dmlr/dmlr_figures.py. Do not edit.",
            r"\begin{tabular}{@{}lllll@{}}", r"\toprule",
            r"Task & Metric & Best open model & Best that fits (upper bound) & Best that fits (lower bound) \\",
            r"\midrule", *lines, r"\bottomrule", r"\end{tabular}"]) + "\n")

    _orig_ft = F.frontier_table

    def frontier_table(atlas, subs, rows, nums_):
        res = _orig_ft(atlas, subs, rows, nums_)
        names_table(atlas, subs)
        return res
    F.frontier_table = frontier_table


    # License drift compares two builds of the pipeline. The corrected snapshot (2026-12.1) changes tiers by
    # rule (lineage), which is not drift, so the comparison always uses the uncorrected build of 2026-12.
    import license_drift as LD
    _ld_run = LD.run

    def ld_run(atlas_, nums_, out_, root_):
        import subprocess as _sp
        if atlas_.get("atlas_version", "") != "2026-12":
            base = json.loads(_sp.run(["git", "-C", str(root), "show", "cd2fa04:site/data/atlas.json"],
                                      check=True, capture_output=True).stdout)
            return _ld_run(base, nums_, out_, root_)
        return _ld_run(atlas_, nums_, out_, root_)
    LD.run = ld_run

    # D3: keep the replay rows so its gap medians can be recomputed without the metrics that use hand-resolved rows
    import analyses as _AN
    _rt_keep = {}
    _rt_orig = _AN.retrospective

    def _rt(*args, **kw):
        res = _rt_orig(*args, **kw)
        _rt_keep["res"] = res
        return res
    _AN.retrospective = _rt

    # NMI (SI freshness per source): every measured or published score on an original model that the freshness
    # table sees, dated or not, so the SI can count undated scores and give the age per source
    # (paper-nmi/si_tables.py reads nmi_fresh.json)
    _fresh_keep = []
    _fr_orig = _AN.freshness

    def _fr(atlas_, nums_, path_, *a_, **kw_):
        for r_ in atlas_["records"]:
            if r_.get("quant_method") != "none":
                continue
            for m_, v_ in (r_.get("raw_scores") or {}).items():
                if v_.get("evidence_level") not in ("MEASURED", "PUBLISHED"):
                    continue
                if str(v_.get("settings", "")).startswith("self"):
                    continue
                _fresh_keep.append(dict(metric=m_, area=r_.get("area") or "other", ev=v_["evidence_level"],
                                        asof=str(v_.get("as_of") or "")[:10], model=r_["model_id"],
                                        rel=(r_.get("release_date") or "")[:10],
                                        settings=str(v_.get("settings", ""))[:60]))
        return _fr_orig(atlas_, nums_, path_, *a_, **kw_)
    _AN.freshness = _fr

    # NMI: keep the measured/published reach grid so it can be summarised per area
    _reach_keep = {}
    _reach_orig = F.reach_data

    def _reach(atlas_, subs_, tier_ids_, nums_, mode="all"):
        res = _reach_orig(atlas_, subs_, tier_ids_, nums_, mode=mode)
        _reach_keep[mode] = res
        return res
    F.reach_data = _reach

    # Pick tables (local toolkit, worked queries) never suggest a safety-modified model: models flagged by
    # paper-nmi/safety_flags.py (refusal removed, sexual content, safety-configurable / declared uncensored), and
    # files whose own repository is flagged, are removed from the atlas these two tables select from.
    sys.path.append(str(HERE.parent / "paper-nmi"))
    import safety_flags as SF
    import analyses as _AN2

    def _unflagged(atlas_):
        fl_models, fl_files = SF.flag_atlas(atlas_)
        recs_ = [r for r in atlas_["records"] if r["model_id"] not in fl_models and r["id"] not in fl_files]
        cells_ = [c for c in atlas_.get("cells") or [] if c.get("model_id") not in fl_models
                  and c.get("best_variant_id") not in fl_files]
        return dict(atlas_, records=recs_, cells=cells_)
    _tk_orig, _wq_orig = _AN2.toolkit, _AN2.worked_queries
    _TK_PIN[0] = _tk_orig
    _AN2.toolkit = lambda atlas_, subs_, nums_, path_: _tk_orig(_unflagged(atlas_), subs_, nums_, path_)
    def _wq(atlas_, nums_, path_):
        # the audit of released cells (x.qaudit.*) covers every cell of the snapshot, flagged or not
        full = F.Numbers(False)
        _wq_orig(atlas_, full, Path("/tmp/tab_x_queries_unfiltered.tex"))
        res = _wq_orig(_unflagged(atlas_), nums_, path_)
        nums_.vals.update({k: v for k, v in full.vals.items() if k.startswith("x.qaudit.")})
        return res
    _AN2.worked_queries = _wq

    if a.nmi_rules:
        nmi_keys = install_nmi_rules(F, _AN2, _unflagged, a.nmi_rules)
        _rd_nmi = F.reach_data

        def _reach_nmi(atlas_, subs_, tier_ids_, nums_, mode="all"):
            res = _rd_nmi(atlas_, subs_, tier_ids_, nums_, mode=mode)
            _reach_keep[mode] = res          # the grid under the NMI rules, for nmi.reach.* and nmi_reach_grid.json
            return res
        F.reach_data = _reach_nmi

    out = Path(a.out)
    F.main(["--atlas", a.atlas, "--out", str(out)])
    # The paper inputs filter (paper_inputs.py) drops non-canonical score rows from the working copy;
    # the checksum printed in the paper stays that of the released snapshot file.
    snap = root / "site/data/atlas.snapshot.json"
    paper_in = {}
    if snap.exists():
        import csv as _csv, json as _json
        def _nscores(f):
            return sum(len(r.get("raw_scores") or {}) for r in _json.load(open(f))["records"])
        paper_in["dmlr.unused.n"] = f"{_nscores(snap) - _nscores(a.atlas):,}"
        allrows = subprocess.run(["git", "-C", str(HERE.parent), "show", "3998dd9:curated/headline_match_overrides.csv"],
                                 check=True, capture_output=True, text=True).stdout
        paper_in["dmlr.override.all"] = str(len(list(_csv.DictReader(allrows.splitlines()))))
        paper_in["dmlr.override.keep"] = str(len(list(_csv.DictReader(open(root / "curated/headline_match_overrides.csv")))))
    if snap.exists():
        import hashlib as _hl, re as _re0
        nt = out / "numbers.tex"
        sha = _hl.sha256(snap.read_bytes()).hexdigest()[:16]
        nt.write_text(_re0.sub(r"\\AtlasSet\{atlas\.sha\}\{[0-9a-f]+\}", lambda _m: "\\AtlasSet{atlas.sha}{" + sha + "}",
                               nt.read_text()))
    # Table 2 column names as dataset fields: lower bound (originals only) / upper bound (any >=3.5-bit file)
    tf = out / "tab_frontier.tex"
    tf.write_text(tf.read_text().replace("& Orig. & Ratio &", "& Lower & Upper &"))
    # Worked queries: language-model choice belongs to the companion study, so the chat query is dropped;
    # predicted speeds are shown to two significant figures
    import re as _re2
    tq = out / "tab_x_queries.tex"
    ql = []
    for line in tq.read_text().splitlines():
        if line.startswith("Chat,"):
            continue
        if "& predicted / predicted &" in line or "/ predicted &" in line:
            line = _re2.sub(r"(\d+\.\d+) tok/s", lambda m_: f"{float(f'{float(m_.group(1)):.2g}'):g} tok/s", line)
        ql.append(line)
    tq.write_text("\n".join(ql) + "\n")

    # ---- DMLR additions -------------------------------------------------------------------------------
    # P4-27: level sensitivity of the gap ratios (accuracy-type gap metrics; the arena is reported apart)
    lg = [o for o in F.FRONTIER_OUT if o[8] == "large" and o[1]["id"] != "lmarena_text"]
    nums = F.Numbers(False)
    for k_, v_ in paper_in.items():
        nums.set(k_, v_)
    # NMI keys that rest on the fit rule (reach per tier, leader tenure) and their JSON inputs to paper-nmi/si_tables.py
    # and nmi_figures.py are written by the --nmi-rules run only (numbers_nmi_rules.tex), under the NMI paper's rules
    rnums = F.Numbers(False)
    if "mp" in _reach_keep:
        v1_, grids_ = _reach_keep["mp"]
        # tasks where at least one model above the edge bound is scored on some primary metric
        _big_subs = {o[0]["id"] for o in F.FRONTIER_OUT if o[3]}
        for tier_ in ("cpu_4c_16g", "cpu_4c_8g", "sbc_8g"):
            for fr_ in ("overall", "commercial"):
                g_ = grids_[fr_]
                grp = defaultdict(list)
                for s_ in v1_:
                    v_ = g_.get((s_["id"], tier_))
                    if v_ is None:
                        continue
                    area_ = s_["id"].split(".")[0]
                    grp["text" if area_ == "text" else "nontext"].append(v_)
                    grp["area." + area_].append(v_)
                    grp["all"].append(v_)
                    if area_ != "text":
                        grp["nontext.withlarge" if s_["id"] in _big_subs else "nontext.nolarge"].append(v_)
                for k_, xs in grp.items():
                    pre_ = f"nmi.reach.{tier_.replace('_', '')}.{fr_}.{k_}"
                    rnums.set(pre_ + ".median", statistics.median(xs), "{:.0f}")
                    rnums.set(pre_ + ".min", min(xs), "{:.0f}")
                    rnums.set(pre_ + ".n", len(xs))
                    rnums.set(pre_ + ".n100", sum(1 for x in xs if x >= 99.5))
                    rnums.set(pre_ + ".n95", sum(1 for x in xs if x >= 95))
        if a.nmi_rules:
            (out / "nmi_reach_grid.json").write_text(json.dumps(
                {fr_: {f"{k[0]}|{k[1]}": v for k, v in g_.items()} for fr_, g_ in grids_.items()}, indent=0))
    if "res" in _rt_keep:
        import numpy as _np
        _rows, _months = _rt_keep["res"]["rows"], _rt_keep["res"]["months"]
        _idx = {d: k for k, d in enumerate(_months)}
        # NMI: how long a model stays on top (reader question). A spell is the time one model is the best
        # fitting model (or the best open model) on a metric; the last spell of each metric is still running.
        _ten = {}
        for who, key in (("fit", "changes"), ("open", "fchanges")):
            done, cur = [], []
            _ten[who] = {"done": done, "current": cur}
            for r in _rows:
                ch = sorted(r[key])
                first = next((k for k, x in enumerate(r["ser"]) if x["e" if who == "fit" else "o"]), None)
                if first is None:
                    continue
                starts = [first] + [k for k in ch if k > first]
                for a_, b_ in zip(starts, starts[1:]):
                    done.append(b_ - a_)
                cur.append(len(_months) - 1 - starts[-1])
            if done:
                rnums.set(f"nmi.tenure.{who}.spells", len(done))
                rnums.set(f"nmi.tenure.{who}.median", float(_np.median(done)), "{:.0f}")
                rnums.set(f"nmi.tenure.{who}.lt6.pct", 100 * sum(1 for x in done if x < 6) / len(done), "{:.0f}")
            if cur:
                rnums.set(f"nmi.tenure.{who}.current.median", float(_np.median(cur)), "{:.0f}")
                rnums.set(f"nmi.tenure.{who}.current.n", len(cur))
                rnums.set(f"nmi.tenure.{who}.current.ge12", sum(1 for x in cur if x >= 12))
        # per-metric leader spells for the Supplementary timeline and table
        _ten["months"] = list(_months)
        _ten["rows"] = []
        for r in _rows:
            row = {"sub": r["sub"], "metric": r["metric"], "n": r["n"], "big": bool(r.get("big")), "under": bool(r.get("under"))}
            # source activity (NMI SI tenure strata): newest Hub release date among all models scored on the metric
            # (any size), newest source date of a score, and the evidence levels present
            _pts = r["f"]["pts"]
            row["last_rel"] = max((x["rel"] for x in _pts if x["rel"]), default="")
            row["last_asof"] = max((x["asof"] for x in _pts if x["asof"]), default="")
            row["undated"] = sum(1 for x in _pts if not x["asof"])
            row["ev"] = sorted({x["ev"] for x in _pts})
            row["rels"] = sorted(x["rel"] for x in _pts if x["rel"])
            for who, w in (("fit", "e"), ("open", "o")):
                sp, prev = [], None
                for k, x in enumerate(r["ser"]):
                    m_ = x[w]["model"] if x[w] else None
                    if m_ != prev:
                        if sp:
                            sp[-1]["end"] = k
                        if m_ is not None:
                            sp.append({"model": m_, "start": k, "end": None})
                        prev = m_
                row[who] = sp
            _ten["rows"].append(row)
        if a.nmi_rules:
            (out / "nmi_tenure.json").write_text(json.dumps(_ten))
        if _fresh_keep:
            (out / "nmi_fresh.json").write_text(json.dumps({"snapshot_month_end": "2026-12-01", "scores": _fresh_keep}))
        HAND = ("lmarena_text", "gpqa_diamond")
        _gap = [r for r in _rows if r["big"] and not r["under"] and r["metric"] not in HAND]
        nums.set("dmlr.retro.nohand.n", len(_gap))
        nums.set("dmlr.retro.nohand.excluded", sum(1 for r in _rows if r["big"] and not r["under"] and r["metric"] in HAND))
        for d in ("2024-12-31", "2025-12-31", "2026-12-01"):
            v = [r["ser"][_idx[d]]["r"] for r in _gap if r["ser"][_idx[d]]["r"] is not None]
            if v:
                nums.set(f"dmlr.retro.nohand.{d[:7].replace('-', '')}.median", float(_np.median(v)), "{:.0f}")
        if a.nmi_rules:
            # NMI: the replay's numbers under the NMI rules, as nmi.retro.* (the x.retro.* keys of numbers.tex, with the
            # gap medians recomputed without the arena, a rating that Figure 2A does not draw), the arena reported as
            # the expected win rate (half of Eq. 1), and its row of tab_x_retro.tex rewritten on that scale
            for k_, v_ in re.findall(r"\\AtlasSet\{x\.retro\.([^}]*)\}\{(.*)\}\s*$", (out / "numbers.tex").read_text(), re.M):
                if not k_.startswith("gap."):
                    rnums.set("nmi.retro." + k_, v_.replace("\\_", "_").replace("\\%", "%"))
            _marks = ("2024-12-31", "2025-06-30", "2025-12-31", "2026-06-30", "2026-12-01")
            _g2 = [r for r in _rows if r["big"] and not r["under"] and r["metric"] != "lmarena_text"]
            rnums.set("nmi.retro.gap.n", len(_g2))
            for d in _marks:
                v = [r["ser"][_idx[d]]["r"] for r in _g2 if r["ser"][_idx[d]]["r"] is not None]
                if v:
                    rnums.set(f"nmi.retro.gap.{d[:7].replace('-', '')}.median", float(_np.median(v)), "{:.0f}")
                    rnums.set(f"nmi.retro.gap.{d[:7].replace('-', '')}.n", len(v))
            for k_ in ("n", "excluded", "202412.median", "202512.median", "202612.median"):
                if f"dmlr.retro.nohand.{k_}" in nums.vals:
                    rnums.set(f"nmi.retro.nohand.{k_}", nums.vals[f"dmlr.retro.nohand.{k_}"])
            _ar = next((r for r in _rows if r["metric"] == "lmarena_text"), None)
            if _ar:
                for d in _marks:
                    w_ = _ar["ser"][_idx[d]]["r"]
                    if w_ is not None:
                        rnums.set(f"nmi.retro.lmarenatext.{d[:7].replace('-', '')}.win", w_ / 2, "{:.0f}")
                tx = out / "tab_x_retro.tex"
                cells_ = " & ".join("--" if _ar["ser"][_idx[d]]["r"] is None else f"{_ar['ser'][_idx[d]]['r'] / 2:.0f}"
                                    for d in _marks)
                tx.write_text(re.sub(r"^(text\.chat & LMArena text)( & [^&]+){5}( & .*)$",
                                     lambda m_: m_.group(1) + "$^w$ & " + cells_ + m_.group(3),
                                     tx.read_text(), flags=re.M))
    if lg:
        def med(xs):
            xs = [x for x in xs if x is not None]
            return (statistics.median(xs), min(xs), max(xs), len(xs)) if xs else None
        dflt, top3, chance, rng = [], [], [], []
        for o in lg:
            m, pts, hib, top, be = o[1], o[10], o[11], o[4], o[5]
            key = (lambda x: x[0]) if hib else (lambda x: -x[0])
            ranked = sorted(pts, key=key, reverse=True)
            dflt.append(o[6])
            ref3 = ranked[min(2, len(ranked) - 1)]
            top3.append(F.per_metric_score(be[0], ref3[0], m.get("kind"), hib) if be else None)
            rng.append(o[7])
            if m["id"] in F.CHANCE_FLOOR and be is not None:
                f = F.CHANCE_FLOOR[m["id"]]
                b, t = be[0] * be[6], top[0] * top[6]
                chance.append(max(0.0, 100 * (b - f) / (t - f)) if t > f else None)
            else:
                chance.append(o[6])
        for k, xs in (("default", dflt), ("top3", top3), ("chance", chance), ("rng", rng)):
            r_ = med(xs)
            if r_:
                nums.set(f"dmlr.lvl.{k}.median", r_[0], "{:.0f}")
                nums.set(f"dmlr.lvl.{k}.min", r_[1], "{:.0f}")
                nums.set(f"dmlr.lvl.{k}.max", r_[2], "{:.0f}")
                nums.set(f"dmlr.lvl.{k}.n", r_[3])
        nums.set("dmlr.lvl.chance.nfloor", sum(1 for o in lg if o[1]["id"] in F.CHANCE_FLOOR))
        # D2: medians per scale family (higher-is-better ratio, lower-is-better inverse ratio)
        fam = defaultdict(list)
        for o, v_ in zip(lg, dflt):
            if v_ is not None:
                fam["hib" if o[11] else "lib"].append(v_)
        for k_, xs in fam.items():
            nums.set(f"dmlr.lvl.fam.{k_}.median", statistics.median(xs), "{:.0f}")
            nums.set(f"dmlr.lvl.fam.{k_}.min", min(xs), "{:.0f}")
            nums.set(f"dmlr.lvl.fam.{k_}.max", max(xs), "{:.0f}")
            nums.set(f"dmlr.lvl.fam.{k_}.n", len(xs))
        ar = [o for o in F.FRONTIER_OUT if o[8] == "large" and o[1]["id"] == "lmarena_text"]
        if ar:
            nums.set("dmlr.lvl.arena.ratio", ar[0][6], "{:.0f}")
    atlas = json.loads(Path(a.atlas).read_text())
    # files on the Hub vs load-time int8 variants (no file of their own), counted separately
    lt = sum(1 for r in atlas["records"] if r["quant_method"] == "torch_dynamic")
    nums.set("dmlr.files.hub", f"{len(atlas['records']) - lt:,}")
    nums.set("dmlr.files.loadtime", f"{lt:,}")
    nums.set("dmlr.snapshot.version", atlas.get("atlas_version", ""))
    F.apply_load_rule(atlas)
    scratch = F.Numbers(False)
    F.OUT_DIR_HOLDER[0] = Path("/tmp")          # retention_data writes a text table we do not use
    pts = F.retention_data(atlas, scratch)
    spd = F.speed_data(str(root / "bench/results/calibration.csv"), scratch)
    import analyses
    other = analyses.other_speed(atlas, scratch)
    nontext = [p for p in pts if p["area"] in ("speech", "vision") and F.is_8bit(p) and p["level"] == "MEASURED"]
    if nontext:
        v = [p["ret"] for p in nontext]
        nums.set("dmlr.ret8.n", len(v))
        nums.set("dmlr.ret8.nmodels", len({p["model"] for p in nontext}))
        nums.set("dmlr.ret8.median", statistics.median(v), "{:.1f}")
        nums.set("dmlr.ret8.n95", sum(1 for x in v if x >= 95))
        nums.set("dmlr.ret8.min", min(v), "{:.0f}")
        worst = min(nontext, key=lambda p: p["ret"])
        nums.set("dmlr.ret8.minname", worst["model"].split("/")[-1].replace("_", r"\_"))
        for area in ("speech", "vision"):
            s = [p for p in nontext if p["area"] == area]
            if s:
                nums.set(f"dmlr.ret8.{area}.n", len(s))
                nums.set(f"dmlr.ret8.{area}.median", statistics.median(p["ret"] for p in s), "{:.1f}")
                nums.set(f"dmlr.ret8.{area}.n95", sum(1 for p in s if p["ret"] >= 95))
        lows = [p for p in nontext if p["ret"] < 95]
        nums.set("dmlr.ret8.below", len(lows))
        items = load_items(root)
        cv = csv_values(root)
        rows = []
        _short = defaultdict(set)
        for p in nontext:
            _short[p["model"].split("/")[-1]].add(p["model"])
        for area in ("speech", "vision"):
            s = sorted((p for p in nontext if p["area"] == area), key=lambda p: p["ret"])
            for p in s:
                st_ = paired_ci(items, p["model"], p["metric"])
                fr, qq = cv.get((p["model"], p["metric"], "fp32")), cv.get((p["model"], p["metric"], "int8dyn"))
                if "wer" in p["metric"] and fr is not None and qq is not None:
                    fr, qq = 100 * (1 - fr), 100 * max(0.0, 1 - qq)      # word accuracy, %
                elif fr is not None and qq is not None:
                    fr, qq = 100 * fr, 100 * qq
                _nm = p['model'] if len(_short[p['model'].split('/')[-1]]) > 1 else p['model'].split('/')[-1]
                name = _nm.replace('_', chr(92) + '_')
                flag = "$^\\ell$" if NON_ENGLISH.search(p["model"]) else ""
                if fr is not None and qq is not None and fr > 50 and qq < 5:
                    flag += "$^\\dagger$"   # degenerate int8 output: kept as measured, flagged
                fq = (f"{fr:.1f} & {qq:.1f}") if fr is not None and qq is not None else "-- & --"
                n_ = str(st_["n"]) if st_ else "--"
                ci = f"[{st_['lo']:.1f}, {st_['hi']:.1f}]" if st_ and st_.get("lo") is not None else "--"
                rows.append(f"{F.AREA_LABEL.get(area, area) if hasattr(F, 'AREA_LABEL') else area} & "
                            f"\\texttt{{{name}}}{flag} & {p['size'].replace('<', '$<$')} & "
                            f"{METRIC_NAME.get(p['metric'], p['metric'].replace('_', ' '))} & {fq} & {n_} & "
                            f"{p['ret']:.1f} & {ci} \\\\")
        nums.set("dmlr.ret8.ci.n", sum(1 for r_ in rows if r_.count("[") == 1))
        (out / "tab_dmlr_ret8.tex").write_text("\n".join([
            "% Generated by paper-dmlr/dmlr_figures.py. Do not edit.",
            r"\begin{tabular}{@{}llllrrrrl@{}}", r"\toprule",
            r"Area & Model & Size & Metric & FP32 & int8 & Items & Retained (\%) & 95\% CI of retained \\", r"\midrule",
            *rows, r"\bottomrule", r"\end{tabular}"]) + "\n")
    _atl = json.loads(Path(a.atlas).read_text())
    tier_sensitivity(_atl, root, out, nums, F)
    # share of edge models with a PUBLISHED quantized file (load-time int8 variants have no file of their own)
    _edge = {r["model_id"] for r in _atl["records"] if r.get("quant_method") == "none" and r.get("role") == "edge"}
    _pubq = {r["model_id"] for r in _atl["records"] if r["model_id"] in _edge
             and r.get("quant_method") not in ("none", "torch_dynamic")}
    _ltq = {r["model_id"] for r in _atl["records"] if r["model_id"] in _edge and r.get("quant_method") == "torch_dynamic"}
    nums.set("dmlr.eco.pubquant.n", f"{len(_pubq):,}")
    nums.set("dmlr.eco.pubquant.pct", f"{100 * len(_pubq) / max(len(_edge), 1):.0f}")
    nums.set("dmlr.eco.loadtime.pct", f"{100 * len(_ltq) / max(len(_edge), 1):.0f}")
    nums.set("dmlr.eco.edge.n", f"{len(_edge):,}")
    # C8: models whose name says the safety tuning was removed, and NSFW detectors (a different thing)
    _all_ids = {r["model_id"] for r in _atl["records"]}
    _unsafe = {m for m in _all_ids if re.search(r"uncensor|abliterat|heretic|zero.refusal", m, re.I)}
    _nsfw = {m for m in _all_ids if re.search(r"nsfw|lewd|erotic|porn|hentai", m, re.I)}
    _det = {m for m in _nsfw if re.search(r"detect|classif|filter|safety", m, re.I)}
    nums.set("dmlr.flag.unsafe.n", f"{len(_unsafe):,}")
    nums.set("dmlr.flag.nsfw.n", f"{len(_nsfw - _det - _unsafe):,}")
    nums.set("dmlr.flag.detector.n", f"{len(_det):,}")
    _m_e = re.search(r"\\AtlasSet\{edge\.models\}\{([\d,]+)\}", (out / "numbers.tex").read_text())
    if _m_e:
        nums.set("dmlr.eco.quantonly.n", f"{int(_m_e.group(1).replace(',', '')) - len(_edge):,}")
    # thousands separator for a count that paper/figures.py writes unformatted
    import re as _re
    _m = _re.search(r"\\AtlasSet\{x\.retro\.releases\.2026\}\{(\d+)\}", (out / "numbers.tex").read_text())
    if _m:
        nums.set("dmlr.fmt.releases2026", f"{int(_m.group(1)):,}")
    changelog_table(out, nums)
    nums.write(out / "numbers_dmlr.tex")
    if a.nmi_rules:
        for k_, v_ in nmi_keys.items():
            rnums.set(k_, v_)
        rnums.write(out / "numbers_nmi_rules.tex")

    # Speed-rank stability only (the quality rows of tab_rob_hw are left out of the data paper)
    t = (out / "tab_rob_hw.tex").read_text().splitlines()
    (out / "tab_dmlr_rob_hw.tex").write_text("\n".join(
        l for l in t if not (l.startswith("ASR WER") or l.startswith("Embedding nDCG"))) + "\n")

    # Host-tier fit sensitivity without the robust-set (headline) columns, which belong to the companion study
    rows = []
    for line in (out / "tab_fit_sens.tex").read_text().splitlines():
        if "&" in line:
            cells = [c.strip() for c in line.rstrip("\\ ").split("&")]
            rows.append(f"{cells[0]} & {cells[1]} \\\\")
    (out / "tab_dmlr_fit_sens.tex").write_text("\n".join([
        "% Generated by paper-dmlr/dmlr_figures.py from tab_fit_sens.tex. Do not edit.",
        r"\begin{tabular}{@{}lr@{}}", r"\toprule", rows[0], r"\midrule", *rows[1:], r"\bottomrule",
        r"\end{tabular}"]) + "\n")

    plt, st = F.setup_style()
    fig, axes = plt.subplots(1, 3, figsize=(6.0, 2.5), layout="constrained",
                             gridspec_kw={"width_ratios": [1.0, 1.05, 1.2]})
    # A: int8 speech recognition as relative change in word error rate (WER), by size band. Retained word
    # accuracy, 1 - WER, sits near 100% whenever WER is small, so the panel shows the error rate itself; the
    # median retained word accuracy goes in the caption for contrast. Vision retention is in the Extended Data table.
    import matplotlib.lines as ml
    ax = axes[0]
    cv_ = csv_values(root)
    sp_ = []
    for p in nontext:
        f_, q_ = cv_.get((p["model"], p["metric"], "fp32")), cv_.get((p["model"], p["metric"], "int8dyn"))
        if p["area"] == "speech" and "wer" in p["metric"] and f_ and q_ is not None:
            sp_.append({"size": p["size"], "rel": 100 * (q_ - f_) / f_, "acc": p["ret"],
                        "off": bool(NON_ENGLISH.search(p["model"]))})
    lo_, hi_ = -20, 100
    buckets = [b for b in F.SIZE_BUCKETS if any(s["size"] == b for s in sp_)]
    col = st.AREA_COLOR["speech"]
    ax.axhline(0, color="0.45", linewidth=0.8, zorder=1)
    nout = 0
    for j, b in enumerate(buckets):
        xs = sorted((s for s in sp_ if s["size"] == b), key=lambda s: s["rel"])
        step = min(0.07, 0.7 / max(len(xs), 1))
        for k, s in enumerate(xs):
            x = j + (k - (len(xs) - 1) / 2) * step
            c_ = "0.55" if s["off"] else col
            if s["rel"] > hi_:          # off-scale: arrow at the top, value printed
                ax.scatter([x], [hi_ - 4], marker="^", s=14, color=c_, zorder=3)
                ax.annotate(f"+{s['rel']:,.0f}%", (x, hi_ - 4), xytext=(5, -9 * nout), textcoords="offset points",
                            fontsize=6.5, va="center", ha="left", color=c_)
                nout += 1
            else:
                ax.scatter([x], [s["rel"]], marker="o", s=12, facecolors="none", edgecolors=c_, linewidths=0.8,
                           zorder=2)
        ax.plot([j - 0.35, j + 0.35], [statistics.median(s["rel"] for s in xs)] * 2, color=st.INK, linewidth=1.4,
                zorder=4)
    ax.set_ylim(lo_, hi_)
    ax.set_xlim(-0.6, len(buckets) - 0.4)
    ax.set_xticks(range(len(buckets)), buckets, rotation=35, ha="right", rotation_mode="anchor")
    ax.set_xlabel("Model size")
    ax.set_ylabel("WER change at int8 (%)")
    ax.legend(handles=[ml.Line2D([], [], marker="o", ls="", mfc="none", mec=col, ms=4, label="English"),
                       ml.Line2D([], [], marker="o", ls="", mfc="none", mec="0.55", ms=4, label="off-language")],
              loc="upper right", bbox_to_anchor=(1.0, 0.8), frameon=False, handletextpad=0.1, fontsize=6.5,
              borderaxespad=0.2)
    F.draw_speed(axes[1], st, spd)
    ax = axes[2]
    names = {"rtfx": "ASR: real time", "texts_s": "Embed: 10 texts/s", "pairs_s": "Rerank: 10 pairs/s",
             "s_per_image": "T2I: 1 image/min", "images_s": "Classif.: 1 image/s"}
    items = sorted(((names[k], v[4] / v[3] * 100, v[3]) for k, v in other.items()), key=lambda z: z[1])
    ax.barh(range(len(items)), [z[1] for z in items], color=st.RED, height=0.6)
    ax.set_yticks(range(len(items)), [f"{z[0]} (n={z[2]})" for z in items])
    ax.set_xlim(0, 100)
    ax.set_xlabel("Models meeting the bar (%)")
    st.panel_labels(axes)
    fig.savefig(out / "fig_dmlr_fields.pdf")
    F.embed_fonts(out / "fig_dmlr_fields.pdf")
    fig.savefig(out / "fig_dmlr_fields.png", dpi=200)
    plt.close(fig)
    print(f"dmlr extras -> {out}")


if __name__ == "__main__":
    main()
