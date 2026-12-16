#!/usr/bin/env python3
"""Reach at 16 GB per metric, with lower and upper bounds, three scales and bootstrap intervals (NMI review A2, C2, C3).

The NMI headline (keys nmi.reach.cpu4c16g.overall.{text,nontext.withlarge}.median, paper-dmlr/dmlr_figures.py) is a
per-task composite and an UPPER bound: a model counts as fitting if any published file of >= 3.5 bits fits the
4-core / 16 GB CPU tier, and it is scored by its original's score. This script recomputes the comparison per primary
metric, on the same score set as the paper:

  * inputs as in paper-dmlr/build_generated.sh: self-reported model-card scores and IFEval runs without the chat
    template are dropped (paper-dmlr/paper_inputs.py, imported), the load rule for load-time int8 variants is applied,
    and the hand-resolved leaderboard rows (curated/headline_match_overrides.csv, rows with a Hub repository; still
    unmatched in docs/reports/unmatched_scored.tsv; both at the pinned code commit 3998dd9) are joined in, as
    paper/figures.py does before its frontier table;
  * per metric, only MEASURED or PUBLISHED raw scores of original (unquantized) records in the task's scored pool;
  * reference = best open model of any size on the metric (ties go to the smaller model);
  * lower bound = best model whose ORIGINAL file fits cpu_4c_16g; upper bound = best model with any published file
    of >= 3.5 bits that fits (paper/figures.py fitting_models); "fits" and "tight" both count (paper reading), and a
    strict reading ("fits" only) is reported alongside;
  * fitting models are edge models (role "edge", at most 10B parameters), as in Table 2 and the reach grid.

Scales: ratio (Eq. 1 of the paper: m/m*, m*/m for lower-better, arena 200/(1+10^((R*-R)/400)), capped at 100);
chance-corrected ((m-c)/(m*-c), for metrics with a known chance level c; other metrics keep their ratio); range-scaled
((m-min)/(max-min) over the scored models on the metric, reversed for lower-better).

A metric has a genuine larger reference if the reference has > 10B parameters and at least one fitting model is
scored; only these metrics enter the headline groups (language = area text; non-language = every other area).
Group medians carry 95% bootstrap intervals over metrics (10,000 resamples, seed 0).

Also (C3): score age excluding build-dated scores, and the exact "scored edge models" count of the paper.

Usage: python3 paper-nmi/reach_bounds.py [--atlas snapshots/2026-12.1/atlas-2026-12.1.json]
Writes paper-nmi/generated/numbers_rb.tex, si_reach_bounds.tex, tab_nmi_bounds.tex (main-text table of the genuine
comparisons) and nmi_bounds.json (per-metric bounds for paper-nmi/nmi_figures.py panel A)."""
import argparse
import copy
import csv
import io
import json
import re
import statistics
import subprocess
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

import numpy as np
import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PIN = "3998dd9"   # code and curated inputs of the paper build (paper-dmlr/build_generated.sh)
TIER = "cpu_4c_16g"
FEASIBLE = {"fits", "tight"}
MIN_FIT_BITS = 3.5
EDGE_MAX_PARAMS = 1e10
BIG = 1e10
B = 10_000
SEED = 0

sys.path.insert(0, str(ROOT / "paper-dmlr"))
from paper_inputs import eligible_override, unused_score  # noqa: E402

# Chance levels (percent). Four-option multiple choice from config/taxonomy.yaml chance_floor (GPQA Diamond,
# LongBench v2, Video-MME, OmniBench, MMAU); MMMU val: random-choice baseline 22.1% (Yue et al., CVPR 2024, Table 2);
# MathVista testmini: random chance 17.9% (Lu et al., ICLR 2024, Table 2); ImageNet top-1: 1 in 1,000 classes.
# Metrics with taxonomy chance_floor 0 (IFEval, AIME, SWE-bench, BigCodeBench, RULER) are open-answer: their
# chance-corrected value equals the ratio.
CHANCE_EXTRA = {"mmmu_val": 22.1, "mathvista": 17.9, "imagenet_top1": 0.1}
TASK_SHORT = {"vision.classification_detection": "classif./det.", "vision.ocr_document": "OCR/doc.",
              "text.long_context": "long ctx.", "audio.understanding": "audio underst.",
              "video.understanding": "video underst.", "vision.reasoning": "reasoning (vis.)",
              "text.reasoning": "reasoning (text)"}
TO_PCT = {"fraction": 100.0, "percent": 1.0, "points_0_1000": 0.1}
SHORT = {"lmarena_text": "LMArena text", "ifeval": "IFEval", "gpqa_diamond": "GPQA Diamond", "aime": "AIME",
         "swebench_verified": "SWE-bench V.", "bigcodebench_complete": "BigCodeBench", "ruler_128k": "RULER 128k",
         "longbench_v2": "LongBench v2", "open_asr_wer": "Open ASR WER", "librispeech_clean_wer": "LibriSpeech WER",
         "tts_intel_wer": "Intell. WER", "tts_utmos": "UTMOS", "voicebench": "VoiceBench",
         "speaker_sim": "Speaker sim.", "clone_wer": "Clone WER", "mmmu_val": "MMMU", "openvlm_avg": "OpenVLM avg.",
         "mathvista": "MathVista", "ocrbench": "OCRBench", "docvqa_anls": "DocVQA", "imagenet_top1": "ImageNet top-1",
         "coco_box_map": "COCO box mAP", "ade20k_miou": "ADE20K mIoU", "coco_box_miou": "COCO box mIoU",
         "t2i_arena": "T2I arena", "clipscore_parti": "CLIPScore", "edit_arena": "Edit arena",
         "magicbrush_dino": "MagicBrush DINO", "vbench_total": "VBench", "vbench_i2v": "VBench-I2V",
         "videomme": "Video-MME", "omnibench": "OmniBench", "mteb_mean": "MTEB mean", "rerank_ndcg10": "nDCG@10",
         "fad": "FAD", "clap_musiccaps": "CLAP", "mmau": "MMAU"}


def pinned(rel):
    """File text at the pinned code commit, else the working tree."""
    try:
        return subprocess.run(["git", "-C", str(ROOT), "show", f"{PIN}:{rel}"], check=True, capture_output=True,
                              text=True).stdout
    except (subprocess.CalledProcessError, FileNotFoundError):
        return (ROOT / rel).read_text()


def months(d0, d1):
    a = date.fromisoformat((d0 + "-01")[:10] if len(d0) == 7 else d0[:10])
    return (d1.year - a.year) * 12 + d1.month - a.month


def per_metric_score(m, ref, kind, higher):
    """Eq. 1 (paper/figures.py per_metric_score)."""
    if kind == "arena_elo":
        s = 200 / (1 + 10 ** ((ref - m) / 400))
    elif higher:
        s = 100 * m / ref if ref else None
    else:
        s = 100.0 if m == 0 else 100 * ref / m
    return None if s is None else max(0.0, min(100.0, s))


def bits_of(r):
    return r.get("bits_per_weight") or r.get("quant_bits")


def model_params(r):
    if r.get("params_total"):
        return r["params_total"]
    m = re.search(r"(?<![\d.])(\d+(?:\.\d+)?)[bB](?![a-zA-Z])", r["model_id"].split("/")[-1])
    return float(m.group(1)) * 1e9 if m else None


# ------------------------------------------------------------------------------------------- inputs

def load(path):
    atlas = json.loads(Path(path).read_text())
    n_unused = 0
    for r in atlas["records"]:
        rs = r.get("raw_scores") or {}
        for m in [m for m, sc in rs.items() if unused_score(m, sc)]:
            del rs[m]
            n_unused += 1
    # load rule: a load-time int8 variant fits only where its original fits (paper/figures.py apply_load_rule)
    orig = {r["model_id"]: r for r in atlas["records"] if r.get("quant_method") == "none"}
    for r in atlas["records"]:
        if r.get("quant_method") == "torch_dynamic":
            o = (orig.get(r["model_id"]) or {}).get("compute_fit") or {}
            for t, v in list((r.get("compute_fit") or {}).items()):
                if v in FEASIBLE and o.get(t) not in FEASIBLE:
                    r["compute_fit"][t] = "no"
    return atlas, n_unused


def taxonomy():
    t = yaml.safe_load(pinned("config/taxonomy.yaml"))
    return [{**s, "area": a["id"]} for a in t["areas"] for s in a["sub_areas"]]


def hand_resolution(atlas, subs):
    """paper/figures.py apply_hand_resolution with the paper's eligible rows (paper_inputs.eligible_override)."""
    rows = [r for r in csv.DictReader(io.StringIO(pinned("curated/headline_match_overrides.csv")))
            if eligible_override(r)]
    um = {(r["metric"], r["source_model"])
          for r in csv.DictReader(io.StringIO(pinned("docs/reports/unmatched_scored.tsv")), delimiter="\t")}
    rows = [r for r in rows if (r["metric"], r["source_model"]) in um]
    sub_of = {m["id"]: s["id"] for s in subs if s["scope"] == "v1" for m in (s.get("primary_metrics") or [])}
    orig = {r["model_id"]: r for r in atlas["records"] if r.get("quant_method") == "none"}
    unit = {"gpqa_diamond": "fraction", "lmarena_text": "elo"}
    n = 0
    for row in rows:
        m, sid = row["metric"], sub_of.get(row["metric"])
        if row["decision"] not in ("edge", "large") or not sid:
            continue
        e = dict(value=float(row["value"]), unit=unit.get(m), evidence_level="PUBLISHED", as_of=row["as_of"],
                 settings=f"hand-resolved leaderboard row: {row['source_model']}")
        if row["decision"] == "edge":
            r = orig.get(row["hf_id"])
            if r is None:
                continue
            cur = (r.get("raw_scores") or {}).get(m) or {}
            if cur.get("value") is None or cur.get("evidence_level") not in ("MEASURED", "PUBLISHED"):
                r.setdefault("raw_scores", {})[m] = e
                ns = r.setdefault("norm_score", {})
                if (ns.get(sid) or {}).get("evidence_level") not in ("MEASURED", "PUBLISHED"):
                    ns[sid] = dict(value=None, evidence_level="PUBLISHED")
                n += 1
            continue
        pb = float(row["params_b"]) * 1e9 if row["params_b"] else None
        atlas["records"].append(dict(
            id="leaderboard:" + row["source_model"] + "::" + m, model_id="leaderboard:" + row["source_model"],
            hand_resolved=True, role="reference", quant_method="none", params_total=pb, sub_area=sid,
            area=sid.split(".")[0], release_date="", compute_fit={}, raw_scores={m: e},
            norm_score={sid: dict(value=None, evidence_level="PUBLISHED")}))
        n += 1
    return n


# ------------------------------------------------------------------------------------------- per metric

def metric_rows(atlas, subs, snap):
    recs = atlas["records"]
    edge_models = {r["model_id"] for r in recs if r.get("role") == "edge"}

    def feas(r, strict):
        v = (r.get("compute_fit") or {}).get(TIER)
        return v == "fits" if strict else v in FEASIBLE
    up = {s: {r["model_id"] for r in recs if (bits_of(r) or 16) >= MIN_FIT_BITS and feas(r, s)} for s in (0, 1)}
    lo = {s: {r["model_id"] for r in recs if r.get("quant_method") == "none" and feas(r, s)} for s in (0, 1)}
    origs = [r for r in recs if r.get("quant_method") == "none"]
    out = []
    for s in subs:
        if s["scope"] != "v1" or s.get("proxy_of") or s["id"] == "text.small_edge":
            continue
        sid = s["id"]
        pool = [r for r in origs if ((r.get("norm_score") or {}).get(sid) or {}).get("evidence_level")
                in ("MEASURED", "PUBLISHED")]
        for m in s.get("primary_metrics") or []:
            hib, kind = m.get("higher_is_better", True), m.get("kind")
            pts, units = [], set()
            for r in pool:
                v = (r.get("raw_scores") or {}).get(m["id"]) or {}
                if v.get("value") is None or v.get("evidence_level") not in ("MEASURED", "PUBLISHED"):
                    continue
                units.add(v.get("unit"))
                p = model_params(r)
                mid = r["model_id"]
                edge_ok = mid in edge_models and p is not None and p <= EDGE_MAX_PARAMS
                pts.append(dict(v=v["value"] * TO_PCT.get(v.get("unit"), 1.0), p=p, id=mid,
                                name=mid.replace("leaderboard:", "").split("/")[-1],
                                rel=r.get("release_date") or "", asof=str(v.get("as_of") or ""),
                                ev=v["evidence_level"],
                                up=edge_ok and mid in up[0], lo=edge_ok and mid in lo[0],
                                up_s=edge_ok and mid in up[1], lo_s=edge_ok and mid in lo[1]))
            if not pts:
                continue
            sg = 1 if hib else -1
            top = max(pts, key=lambda x: (sg * x["v"], -(x["p"] or 1e15)))

            def best(flag):
                c = [x for x in pts if x[flag]]
                return max(c, key=lambda x: sg * x["v"]) if c else None
            bl, bu, bls, bus = best("lo"), best("up"), best("lo_s"), best("up_s")
            vals = [x["v"] for x in pts]
            mn, mx = min(vals), max(vals)
            chance = CHANCE_EXTRA.get(m["id"])
            if chance is None and m.get("chance_floor") is not None:
                chance = 100.0 * m["chance_floor"]

            def ratio(x, ref=None):
                return None if x is None else per_metric_score(x["v"], top["v"] if ref is None else ref, kind, hib)

            def cc(x, ref=None):
                if x is None:
                    return None
                r_ = top["v"] if ref is None else ref
                if chance is None or kind == "arena_elo" or r_ <= chance:
                    return ratio(x, ref)
                return max(0.0, min(100.0, 100 * (x["v"] - chance) / (r_ - chance)))

            def rng(x):
                if x is None:
                    return None
                if mx == mn:
                    return 100.0
                return 100 * ((x["v"] - mn) / (mx - mn) if hib else (mx - x["v"]) / (mx - mn))
            age_rel = months(top["rel"], snap) if top["rel"] else None
            age_score = months(top["asof"], snap) if top["asof"] else None
            # reference age: score date, or release date where the score is undated (carries the build date)
            dated = top["asof"] and top["asof"][:10] != snap.isoformat()
            age_ref = months(top["asof"], snap) if dated else age_rel
            out.append(dict(
                sid=sid, area=s["area"], metric=m["id"], kind=kind, hib=hib, n=len(pts), units=units,
                nbig=sum(1 for x in pts if x["p"] and x["p"] > BIG), top=top, bl=bl, bu=bu,
                ref_params=top["p"], age_rel=age_rel, age_score=age_score, age_ref=age_ref, chance=chance,
                lo=ratio(bl), up=ratio(bu), lo_s=ratio(bls), up_s=ratio(bus),
                lo_cc=cc(bl), up_cc=cc(bu), lo_rng=rng(bl), up_rng=rng(bu),
                genuine=bool(top["p"] and top["p"] > BIG and bu is not None),
                reflim=not any(x["p"] and x["p"] > BIG for x in pts),
                ref_fits=bool(top["up"]),
                ratio_fn=ratio, cc_fn=cc))
    return out


# ------------------------------------------------------------------------------------------- statistics

def boot_median(xs, rng):
    xs = np.asarray(xs, float)
    idx = rng.integers(0, len(xs), (B, len(xs)))
    bs = np.median(xs[idx], axis=1)
    return float(np.median(xs)), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5)), bs


def esc(s):
    s = str(s)
    for a, b in (("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("#", r"\#"), ("_", r"\_")):
        s = s.replace(a, b)
    return s


class Nums:
    def __init__(self):
        self.v = {}

    def set(self, k, x, fmt="{:.0f}"):
        if x is None:
            return
        self.v["nmi.rb." + k] = x if isinstance(x, str) else fmt.format(x)

    def write(self, path, src):
        L = [f"% Generated by paper-nmi/reach_bounds.py from {src}. Do not edit."]
        L += [f"\\AtlasSet{{{k}}}{{{esc(v)}}}" for k, v in sorted(self.v.items())]
        path.write_text("\n".join(L) + "\n")


def groups(rows, nums, rng, report):
    """Group medians per bound and scale, with 95% bootstrap CIs over metrics and the non-language minus language
    difference. Headline set = metrics with a genuine larger reference."""
    sets = {"genuine": [o for o in rows if o["genuine"]],
            "all": [o for o in rows if o["bu"] is not None],
            "noarena": [o for o in rows if o["genuine"] and o["kind"] != "arena_elo"]}
    for setname, rs in sets.items():
        fields = ("up", "lo") if setname == "noarena" else ("up", "lo", "up_cc", "lo_cc", "up_rng", "lo_rng", "up_s", "lo_s")
        for field in fields:
            res = {}
            for g, pred in (("text", lambda o: o["area"] == "text"), ("nontext", lambda o: o["area"] != "text")):
                xs = [o[field] for o in rs if pred(o) and o[field] is not None]
                if not xs:
                    continue
                med, a, b, bs = boot_median(xs, rng)
                res[g] = bs
                k = f"{setname}.{field.replace('_', '.')}.{g}"
                nums.set(k + ".median", med)
                nums.set(k + ".cilo", a)
                nums.set(k + ".cihi", b)
                nums.set(k + ".n", len(xs), "{:d}")
                report.append(f"{setname:8s} {field:7s} {g:8s} n={len(xs):2d} median={med:5.1f} [{a:5.1f}, {b:5.1f}]")
            if "text" in res and "nontext" in res:
                d = res["nontext"] - res["text"]
                pt = (statistics.median([o[field] for o in rs if o["area"] != "text" and o[field] is not None])
                      - statistics.median([o[field] for o in rs if o["area"] == "text" and o[field] is not None]))
                k = f"{setname}.{field.replace('_', '.')}.diff"
                nums.set(k, pt)
                nums.set(k + ".cilo", float(np.percentile(d, 2.5)))
                nums.set(k + ".cihi", float(np.percentile(d, 97.5)))
                report.append(f"{'':8s} {'':7s} diff     {pt:5.1f} [{np.percentile(d, 2.5):5.1f}, {np.percentile(d, 97.5):5.1f}]")


def current_vision(rows, nums, rng, report):
    """Vision metrics against the newest large open model's own published score (curated/current_frontier_refs.csv,
    self-reported model cards and reports, read at the pinned commit) where it beats the snapshot reference."""
    cur = defaultdict(list)
    for r in csv.DictReader(io.StringIO(pinned("curated/current_frontier_refs.csv"))):
        cur[r["metric"]].append(r)
    changed = []
    rows2 = []
    for o in rows:
        o2 = dict(o)
        c = cur.get(o["metric"]) if o["area"] == "vision" else None
        if c:
            sg = 1 if o["hib"] else -1
            bc = max(c, key=lambda r: sg * float(r["value"]) * TO_PCT.get(r["unit"], 1.0))
            cv = float(bc["value"]) * TO_PCT.get(bc["unit"], 1.0)
            if sg * cv > sg * o["top"]["v"]:
                for f, x in (("up", o["bu"]), ("lo", o["bl"])):
                    o2[f] = o["ratio_fn"](x, cv)
                    o2[f + "_cc"] = o["cc_fn"](x, cv)
                changed.append((o["metric"], bc["model_id"].split("/")[-1], cv, o["up"], o2["up"], o["lo"], o2["lo"]))
        rows2.append(o2)
    nums.set("cur.vision.changed.n", len(changed), "{:d}")
    nums.set("cur.vision.changed.names", ", ".join(SHORT.get(c[0], c[0]) for c in changed) or "none")
    for m, name, cv, u0, u1, l0, l1 in changed:
        k = m.replace("_", "")
        nums.set(f"cur.{k}.ref", cv, "{:.1f}")
        nums.set(f"cur.{k}.refname", name)
        nums.set(f"cur.{k}.up", u1)
        nums.set(f"cur.{k}.lo", l1)
        report.append(f"current ref {m}: {name} {cv:.1f}; upper {u0:.0f}->{u1:.0f}, lower "
                      f"{'--' if l0 is None else f'{l0:.0f}'}->{'--' if l1 is None else f'{l1:.0f}'}")
    for field in ("up", "lo"):
        xs = [o[field] for o in rows2 if o["genuine"] and o["area"] != "text" and o[field] is not None]
        if xs:
            med, a, b, _ = boot_median(xs, rng)
            nums.set(f"cur.genuine.{field}.nontext.median", med)
            nums.set(f"cur.genuine.{field}.nontext.cilo", a)
            nums.set(f"cur.genuine.{field}.nontext.cihi", b)
            nums.set(f"cur.genuine.{field}.nontext.n", len(xs), "{:d}")
            report.append(f"current-ref genuine {field} nontext n={len(xs)} median={med:.1f} [{a:.1f}, {b:.1f}]")


# ------------------------------------------------------------------------------------------- C3

def freshness(atlas, nums, built, report, snap="2026-12-01"):
    """paper/analyses.py freshness at 3998dd9 (age of PUBLISHED scores of originals at 2026-12-01, areas with at
    least 10 scores per evidence level), with and without the scores dated on the build day."""
    s0 = date.fromisoformat(snap)

    def run(skip_build):
        by, excl = defaultdict(list), 0
        for r in atlas["records"]:
            if r.get("quant_method") != "none":
                continue
            for m, v in (r.get("raw_scores") or {}).items():
                if v.get("evidence_level") not in ("MEASURED", "PUBLISHED") or not v.get("as_of"):
                    continue
                if str(v.get("settings", "")).startswith("self"):
                    continue
                if skip_build and str(v["as_of"])[:10] == built:
                    excl += v["evidence_level"] == "PUBLISHED"
                    continue
                try:
                    age = (s0 - date.fromisoformat(str(v["as_of"])[:10])).days / 30.44
                except ValueError:
                    continue
                by[(r.get("area") or "other", v["evidence_level"])].append(max(age, 0.0))
        allp = [a for (ar, ev), ages in by.items() if ev == "PUBLISHED" and len(ages) >= 10 for a in ages]
        return allp, excl
    base, _ = run(False)
    new, excl = run(True)
    nums.set("fresh.base.median", float(np.median(base)))
    nums.set("fresh.base.n", len(base), "{:,}")
    nums.set("fresh.median", float(np.median(new)))
    nums.set("fresh.n", len(new), "{:,}")
    nums.set("fresh.excluded", excl, "{:,}")
    nums.set("fresh.gt12", 100 * float(np.mean([x > 12 for x in new])))
    nums.set("fresh.gt24", 100 * float(np.mean([x > 24 for x in new])))
    dates = defaultdict(int)
    for r in atlas["records"]:
        if r.get("quant_method") == "none":
            for v in (r.get("raw_scores") or {}).values():
                if v.get("evidence_level") == "PUBLISHED" and v.get("as_of") and str(v["as_of"])[:10] != built \
                        and not str(v.get("settings", "")).startswith("self"):
                    dates[str(v["as_of"])[:10]] += 1
    mode = max(dates, key=dates.get)
    nums.set("fresh.mode.date", mode)
    nums.set("fresh.mode.n", dates[mode], "{:,}")
    report.append(f"freshness: base n={len(base)} median={np.median(base):.1f}; excluding as_of=={built}: "
                  f"n={len(new)} median={np.median(new):.1f} (excluded {excl})")


def scored_share(atlas, nums, report):
    """edge.models.scored as in paper/figures.py edge_data at 3998dd9 (before hand resolution)."""
    recs = atlas["records"]
    edge = {r["model_id"] for r in recs if r.get("role") == "edge"}
    sc = {r["model_id"] for r in recs if r["model_id"] in edge and any(
        (v or {}).get("evidence_level") in ("MEASURED", "PUBLISHED") and (v or {}).get("value") is not None
        for v in (r.get("norm_score") or {}).values())}
    raw = {r["model_id"] for r in recs if r["model_id"] in edge and any(
        (v or {}).get("evidence_level") in ("MEASURED", "PUBLISHED") and (v or {}).get("value") is not None
        for v in (r.get("raw_scores") or {}).values())}
    nums.set("scored.def.n", len(sc), "{:,}")
    nums.set("scored.def.denominator", len(edge), "{:,}")
    nums.set("scored.def.pct", 100 * len(sc) / len(edge))
    nums.set("scored.raw.n", len(raw), "{:,}")
    nums.set("scored.raw.pct", 100 * len(raw) / len(edge))
    report.append(f"scored edge models (norm_score def): {len(sc)}/{len(edge)} = {100 * len(sc) / len(edge):.1f}%;"
                  f" any raw MEASURED/PUBLISHED score: {len(raw)} ({100 * len(raw) / len(edge):.1f}%)")


# ------------------------------------------------------------------------------------------- table

def table(rows, path, src):
    def f(x):
        return "--" if x is None else f"{x:.0f}"

    def size(p):
        return "?" if not p else (f"{p / 1e9:.0f}B" if p >= 10e9 else f"{p / 1e9:.1f}B")
    L = [f"% Generated by paper-nmi/reach_bounds.py from {src}. Do not edit.",
         r"\begin{tabular}{@{}llrlrrrrrrrrc@{}}", r"\toprule",
         r" & & & \multicolumn{3}{c}{Reference} & \multicolumn{2}{c}{Ratio} & \multicolumn{2}{c}{Chance-corr.} & "
         r"\multicolumn{2}{c}{Range-scaled} & \\",
         r"\cmidrule(lr){4-6}\cmidrule(lr){7-8}\cmidrule(lr){9-10}\cmidrule(lr){11-12}",
         r"Task & Metric & $n$ & Model & Size & Age & Lower & Upper & Lower & Upper & Lower & Upper & $>$10B \\",
         r"\midrule"]
    for o in sorted(rows, key=lambda o: (o["area"] != "text", o["sid"], o["metric"])):
        age = "--" if o["age_rel"] is None else str(o["age_rel"])
        if o["age_score"] is not None and o["age_score"] != o["age_rel"]:
            age += f"/{o['age_score']}"
        chance = o["chance"] is not None and o["kind"] != "arena_elo" and o["chance"] > 0
        name = o["top"]["name"]
        name = name if len(name) <= 20 else name[:19] + "."
        L.append(" & ".join([esc(TASK_SHORT.get(o["sid"], o["sid"].split(".", 1)[1].replace("_", " "))), esc(SHORT.get(o["metric"], o["metric"])),
                             str(o["n"]), r"\texttt{" + esc(name) + "}", size(o["ref_params"]), age,
                             f(o["lo"]), f(o["up"]),
                             f(o["lo_cc"]) if chance else "", f(o["up_cc"]) if chance else "",
                             f(o["lo_rng"]), f(o["up_rng"]),
                             "yes" if o["genuine"] else "no"]) + r" \\")
    L += [r"\bottomrule", r"\end{tabular}"]
    path.write_text("\n".join(L) + "\n")


TASK_NAME = {"chat": "chat", "coding": "coding", "long_context": "long context", "reasoning": "reasoning",
             "asr": "speech recognition", "tts": "text-to-speech", "s2s": "speech-to-speech",
             "voice_cloning": "voice cloning", "vqa": "visual QA", "ocr_document": "OCR / documents",
             "classification_detection": "classify / detect", "segmentation": "segmentation",
             "t2i": "text-to-image", "editing": "image editing", "t2v": "text-to-video", "i2v": "image-to-video",
             "understanding": "understanding", "embeddings": "embeddings", "reranking": "reranking",
             "music_gen": "music generation", "generalist": "any-to-any"}
TASK_QUAL = {"video.understanding": "video underst.", "audio.understanding": "audio underst.",
             "vision.reasoning": "visual reasoning", "text.reasoning": "reasoning"}


def task_name(sid):
    return TASK_QUAL.get(sid, TASK_NAME.get(sid.split(".", 1)[1], sid))


def short_ref(name, maxlen=18):
    name = re.sub(r"-(Instruct|Thinking)(-\d{4})?(?=-|$)", "", name)
    return name if len(name) <= maxlen else name[:maxlen - 1] + "."


def main_table(rows, path, src):
    """Main-text Table: the genuine comparisons, language first."""
    def f(x):
        return "--" if x is None else f"{x:.0f}"

    def size(p):
        return "?" if not p else f"{p / 1e9:.0f}B"
    L = [f"% Generated by paper-nmi/reach_bounds.py from {src}. Do not edit.",
         r"\begin{tabular}{@{}llp{2.6cm}rrrrr@{}}", r"\toprule",
         r"Task & Metric & Reference & B & Age & $n$ & Lower & Upper \\", r"\midrule"]
    g = [o for o in rows if o["genuine"]]
    for i, (lab, grp) in enumerate((("Language", [o for o in g if o["area"] == "text"]),
                                    ("Other", [o for o in g if o["area"] != "text"]))):
        if i:
            L.append(r"\midrule")
        L.append(r"\multicolumn{8}{@{}l}{\emph{" + lab + r"}} \\")
        for o in sorted(grp, key=lambda o: (o["sid"], -(o["up"] or 0))):
            L.append(" & ".join([esc(task_name(o["sid"])), esc(SHORT.get(o["metric"], o["metric"])),
                                 esc(short_ref(o["top"]["name"])), size(o["ref_params"]),
                                 "--" if o["age_ref"] is None else str(o["age_ref"]), str(o["n"]),
                                 f(o["lo"]), f(o["up"])]) + r" \\")
    L += [r"\bottomrule", r"\end{tabular}"]
    path.write_text("\n".join(L) + "\n")


def bounds_json(rows, path):
    out = []
    for o in rows:
        out.append(dict(sid=o["sid"], task=task_name(o["sid"]), area=o["area"], metric=o["metric"],
                        metric_label=SHORT.get(o["metric"], o["metric"]), n=o["n"], lower=o["lo"], upper=o["up"],
                        reference=o["top"]["name"], ref_params_b=None if not o["ref_params"] else o["ref_params"] / 1e9,
                        ref_age_months=o["age_ref"], genuine=o["genuine"], reference_limited=o["reflim"],
                        larger_scored=not o["reflim"], ref_fits=o["ref_fits"]))
    path.write_text(json.dumps(out, indent=1) + "\n")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--atlas", default=str(ROOT / "snapshots/2026-12.1/atlas-2026-12.1.json"))
    ap.add_argument("--out", default=str(HERE / "generated"))
    a = ap.parse_args(argv)
    atlas, n_unused = load(a.atlas)
    built = str(atlas.get("generated_at", ""))[:10]
    snap = date.fromisoformat(built)
    subs = taxonomy()
    nums, report = Nums(), []
    nums.set("atlas.version", str(atlas.get("atlas_version")))
    nums.set("unused.n", n_unused, "{:,}")
    scored_share(copy.deepcopy(atlas), nums, report)       # before hand resolution, as in edge_data
    nums.set("handresolved.n", hand_resolution(atlas, subs), "{:d}")
    freshness(atlas, nums, built, report)
    rows = metric_rows(atlas, subs, snap)
    for o in rows:
        if len({u for u in o["units"] if u in TO_PCT}) > 1:
            report.append(f"note: {o['metric']} mixes units {sorted(map(str, o['units']))} (converted to percent)")
    rng = np.random.default_rng(SEED)
    nums.set("metrics.n", len(rows), "{:d}")
    nums.set("metrics.withupper.n", sum(1 for o in rows if o["bu"] is not None), "{:d}")
    nums.set("metrics.genuine.n", sum(1 for o in rows if o["genuine"]), "{:d}")
    nums.set("metrics.genuine.text.n", sum(1 for o in rows if o["genuine"] and o["area"] == "text"), "{:d}")
    nums.set("metrics.genuine.nontext.n", sum(1 for o in rows if o["genuine"] and o["area"] != "text"), "{:d}")
    nums.set("metrics.genuine.nolower.n", sum(1 for o in rows if o["genuine"] and o["bl"] is None), "{:d}")
    nofit = [o for o in rows if o["bu"] is None]
    nums.set("nofit.n", len(nofit), "{:d}")
    nums.set("nofit.names", ", ".join(SHORT.get(o["metric"], o["metric"]) for o in nofit))
    nums.set("genuine.n", sum(1 for o in rows if o["genuine"]), "{:d}")
    nums.set("reflim.nontext.n", sum(1 for o in rows if o["area"] != "text" and o["reflim"] and o["ref_fits"]), "{:d}")
    nums.set("reflim.n", sum(1 for o in rows if o["reflim"] and o["bu"] is not None), "{:d}")
    mid = [o for o in rows if not o["genuine"] and not o["reflim"] and o["bu"] is not None]
    nums.set("smallref.n", len(mid), "{:d}")
    nums.set("smallref.names", ", ".join(SHORT.get(o["metric"], o["metric"]) for o in mid))
    excl = [o for o in rows if o["bu"] is not None and not o["genuine"]]
    nums.set("metrics.excluded.n", len(excl), "{:d}")
    nums.set("metrics.excluded.names", ", ".join(SHORT.get(o["metric"], o["metric"]) for o in excl))
    ch = sorted({(SHORT.get(o["metric"], o["metric"]), o["chance"]) for o in rows
                 if o["chance"] and o["kind"] != "arena_elo"}, key=lambda x: x[0].lower())
    nums.set("boot.B", B, "{:,}")
    nums.set("chance.n", len(ch), "{:d}")
    nums.set("chance.list", "; ".join(f"{n} {c:g}%" for n, c in ch))
    groups(rows, nums, rng, report)
    current_vision(rows, nums, rng, report)
    g = [o for o in rows if o["genuine"]]
    if g:
        ar = [o["age_ref"] for o in g if o["age_ref"] is not None]
        if ar:
            nums.set("genuine.age.median", statistics.median(ar))
        ag = [o["age_rel"] for o in g if o["age_rel"] is not None]
        if ag:
            nums.set("genuine.refage.median", statistics.median(ag))
            nums.set("genuine.refage.max", max(ag))
        for o in g:
            k = (o["metric"]).replace("_", "")
            nums.set(f"m.{k}.lo", o["lo"])
            nums.set(f"m.{k}.up", o["up"])
            nums.set(f"m.{k}.ref", o["top"]["name"])
            nums.set(f"m.{k}.refage", o["age_rel"])
        for field in ("lo", "up"):
            xs = [o for o in g if o[field] is not None]
            for side, grp in (("text", [o for o in xs if o["area"] == "text"]),
                              ("nontext", [o for o in xs if o["area"] != "text"])):
                if grp:
                    mn = min(grp, key=lambda o: o[field])
                    nums.set(f"genuine.{field}.{side}.min", mn[field])
                    nums.set(f"genuine.{field}.{side}.min.metric", SHORT.get(mn["metric"], mn["metric"]))
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    src = Path(a.atlas).name
    nums.write(out / "numbers_rb.tex", src)
    table(rows, out / "si_reach_bounds.tex", src)
    main_table(rows, out / "tab_nmi_bounds.tex", src)
    bounds_json(rows, out / "nmi_bounds.json")
    for o in sorted(rows, key=lambda o: (o["area"] != "text", o["sid"])):
        report.insert(0, f"{o['sid']:32s} {o['metric']:22s} n={o['n']:3d} ref={o['top']['name'][:28]:28s} "
                         f"{(o['ref_params'] or 0) / 1e9:6.1f}B age={o['age_rel']}/{o['age_score']} lo={o['lo']} "
                         f"up={o['up']} cc={o['up_cc']} rng={o['up_rng']} genuine={o['genuine']}")
    print("\n".join(report))
    print(f"-> {out / 'numbers_rb.tex'} ({len(nums.v)} keys), {out / 'si_reach_bounds.tex'} ({len(rows)} rows)")


if __name__ == "__main__":
    main()
