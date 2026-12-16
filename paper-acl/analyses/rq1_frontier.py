"""The local language-model frontier under deployment constraints (ACL version, RQ1 and RQ4; existing data only).

Language-centric tasks of the atlas (chat / instruction following, science QA and reasoning, coding, long context,
embeddings, reranking), each on its own primary metric. For every metric we ask: how close does the best model that
is allowed by a constraint get to the best open-weight model of any size (the reference), and what kind of evidence
supports that number?

Constraints
  size cap        parameters <= 1, 2, 4, 7, 10 B (no memory rule; every score is for the original checkpoint)
  memory budget   memory available to the model, 1-16 GB, on the CPU path (formats and quantization methods that
                  run on a CPU; GPU-only AWQ/GPTQ/EXL2/FP8/bitsandbytes files excluded); a file fits when its
                  predicted peak memory (record min_mem_gb: weights + 4k-token cache + runtime) is within the budget
  device tier     the atlas's own fit labels (compute_fit: fits or tight) for three named edge tiers:
                  4 GB single-board computer, 8 GB and 16 GB 4-core CPU laptops
  license         commercially usable = license tier A or B (atlas classification, not legal advice)

Evidence classes (never pooled; every table and figure keeps them apart)
  PUB-orig   PUBLISHED or MEASURED score of the original (16/32-bit) checkpoint, and that same file fits
  PRED-q     a quantized file (>= 3.5 bits) fits; its score is PREDICTED = original score x the variant's retention
             (record quality_retained_pct; measured on a multiple-choice proxy or predicted by the pipeline)
  INH-q      a quantized file (>= 3.5 bits) fits and is credited the original's score as if lossless (the ICML
             paper's upper bound, kept for continuity)
  MEAS-q     our own run of the task metric on the exact quantized file (IFEval Q4_K_M / Q8_0, GPQA Diamond
             Q4_K_M / Q8_0 with thinking closed at 4,096 tokens), and that file fits

Reference = the best open model of any size and license with a PUBLISHED or MEASURED score on the metric (model-card
self-reports excluded; hand-resolved leaderboard rows joined as in the ICML paper). Score = figures.per_metric_score
(100 = matches the reference). LMArena is reported as an Elo-implied expected win rate (score / 2) and never pooled.
Metrics where no model above 10B is scored ("by design", e.g. our reranking harness) are shown but left out of medians.

Outputs (paper-acl/generated/; nothing under paper/ is written):
  acl_rq1_numbers.tex        \\AtlasSet{acl.rq1.*}{...} lines, read with \\AV{acl.rq1.*}
  fig_acl_frontier.{pdf,png} main figure (ACL Fig. 1 candidate); tab_acl_frontier.tex main table
  tab_acl_rq1_*.tex          appendix tables; acl_rq1_frontier.json every result with model names
Run: python paper-acl/analyses/rq1_frontier.py [--atlas site/data/atlas.json]
"""
from __future__ import annotations

import os
import argparse
import csv
import re
import json
import math
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "paper"))   # reuse the ICML paper's helpers and style; nothing under paper/ is written
import figures as F  # noqa: E402

OUT = ROOT / "paper-acl" / "generated"

LANG_SUBS = ["text.chat", "text.reasoning", "text.coding", "text.long_context", "retrieval.embeddings",
             "retrieval.reranking"]
TASK_LABEL = {"text.chat": "Chat / instr.", "text.reasoning": "Reasoning / sci. QA", "text.coding": "Coding",
              "text.long_context": "Long context", "retrieval.embeddings": "Embeddings",
              "retrieval.reranking": "Reranking"}
MLABEL = {"ifeval": "IFEval", "lmarena_text": "LMArena", "gpqa_diamond": "GPQA Diamond", "aime": "AIME",
          "bigcodebench_complete": "BigCodeBench", "swebench_verified": "SWE-bench Verified",
          "ruler_128k": "RULER 128k", "longbench_v2": "LongBench v2", "mteb_mean": "MTEB mean",
          "rerank_ndcg10": "Rerank nDCG@10"}
CAPS = [1e9, 2e9, 4e9, 7e9, 10e9]
CAP_GRID = [0.5e9, 0.75e9, 1e9, 1.5e9, 2e9, 3e9, 4e9, 5e9, 6e9, 7e9, 8e9, 9e9, 10e9]
MEM_GRID = [1, 1.5, 2, 3, 4, 5, 6, 8, 10, 12, 16]
TIERS = [("sbc_4g", "4 GB board"), ("cpu_4c_8g", "8 GB laptop"), ("cpu_4c_16g", "16 GB laptop")]   # main table
TIERS_ALL = [("sbc_4g", "Pi 5 4 GB"), ("sbc_8g", "Pi 5 8 GB"), ("phone_8g", "Phone 8 GB"), ("jetson_8g", "Jetson 8 GB"),
             ("cpu_4c_8g", "Laptop 8 GB"), ("apple_8g", "Mac 8 GB"), ("gpu_8g", "GPU 8 GB"), ("cpu_4c_16g", "Laptop 16 GB"),
             ("apple_16g", "Mac 16 GB"), ("gpu_16g", "GPU 16 GB")]   # the 10 edge tiers (<= 16 GB, not retired)
HOST = "cpu_4c_16g"
FEASIBLE = {"fits"}            # ONE fit rule: the file fits with the 10% reserve (<= 0.9 x usable), as RQ3 and acl.api.ratio
NORESERVE = {"fits", "tight"}  # sensitivity only: up to 100% of usable memory
CPU_FORMATS = {"safetensors", "gguf", "onnx", "pytorch_bin"}
GPU_ONLY = {"awq", "gptq", "exl2", "fp8", "bnb"}
MIN_BITS = 3.5
STALE_MONTHS = 12
COMMERCIAL = ("A", "B")
BANDS = [("<=1B", 0, 1e9), ("1-2B", 1e9, 2e9), ("2-4B", 2e9, 4e9), ("4-7B", 4e9, 7e9), ("7-10B", 7e9, 1.0001e10)]
EV_ORDER = ["PUB-orig", "MEAS-q", "PRED-q", "INH-q"]


# --------------------------------------------------------------------------- numbers

class Nums:
    def __init__(self):
        self.v = {}

    def set(self, k, val, fmt="{:.0f}"):
        if val is None or (isinstance(val, float) and math.isnan(val)):
            return
        s = val if isinstance(val, str) else fmt.format(val)
        self.v["acl.rq1." + k] = s.replace("%", r"\%").replace("_", r"\_").replace("&", r"\&")

    def write(self, p):
        p.write_text("% Generated by paper-acl/analyses/rq1_frontier.py. Do not edit.\n"
                     + "\n".join(f"\\AtlasSet{{{k}}}{{{v}}}" for k, v in sorted(self.v.items())) + "\n")


def esc(s):
    return str(s).replace("_", r"\_").replace("&", r"\&").replace("%", r"\%")


def kslug(s):
    return "".join(ch for ch in s if ch.isalnum())


def short(mid):
    return mid.replace("leaderboard:", "").split("/")[-1]


def months(d0, d1):
    return (d1 - d0).days / 30.44


def to_date(s):
    try:
        return date.fromisoformat(str(s)[:10])
    except ValueError:
        return None


# --------------------------------------------------------------------------- data

def load(atlas_path):
    atlas = json.loads(Path(atlas_path).read_text())
    F.apply_load_rule(atlas)
    subs = F.taxonomy()
    F.apply_hand_resolution(atlas, subs)
    return atlas, subs


def files_by_model(atlas):
    """model_id -> list of files (original + variants) with what the fit rules need."""
    out = defaultdict(list)
    for r in atlas["records"]:
        if r.get("hand_resolved"):
            continue
        ret = r.get("quality_retained_pct")
        rv = ret.get("value") if isinstance(ret, dict) else (ret if isinstance(ret, (int, float)) else None)
        out[r["model_id"]].append(dict(
            id=r["id"], orig=r.get("quant_method") == "none", qm=r.get("quant_method"), qt=r.get("quant_type"),
            bits=F.bits_of(r) or 16, fmt=r.get("format"), mem=r.get("min_mem_gb"), fit=r.get("compute_fit") or {},
            disk=r.get("disk_gb"), ctx=r.get("context_length"), area=r.get("area"),
            ret=rv, ret_ev=(ret or {}).get("evidence_level") if isinstance(ret, dict) else None,
            repo=r.get("variant_repo_id"), file=r.get("variant_file")))
    return out


GPQA_MODE = "nothink"   # GPQA protocol of `meas` (split.*, prior.*, cap.*, fixed.* keep the thinking-off runs)
# The Measured frontier cell (tier.*.measq, mem.*, view.*, nocap.*, the 16 GB table and figure panel A) is
# mode-matched to the published reference, which used long reasoning: it takes the budget-forced reasoning runs.
# The thinking-off value is kept as a sensitivity (keys with a .nothink suffix).
GPQA_FRONT_MODE = "forced"


def measured_quant(gpqa_mode=GPQA_MODE):
    """(model_id, metric) -> list of our own runs on a quantized file: dict(value %, quant, repo, file, lo, hi)."""
    out = defaultdict(list)
    for p in ("docs/reports/ifeval_recheck_run47686575302.csv", "docs/reports/ifeval_recheck_run48226983155.csv"):
        f = ROOT / p
        if not f.exists():
            continue
        for r in csv.DictReader(open(f)):
            if not r.get("measured"):
                continue
            out[(r["model_id"], "ifeval")].append(dict(
                value=100 * float(r["measured"]), quant=r["quant"], repo=r["variant_repo"], file=r["variant_file"],
                lo=100 * float(r["ci95_lo"]), hi=100 * float(r["ci95_hi"]), mode="", src=p))
    for f in sorted((ROOT / "docs/reports").glob("gpqa_run*.csv")):
        for r in csv.DictReader(open(f)):
            if not r.get("n") or int(r["n"]) < 150 or r.get("mode") != gpqa_mode:
                continue   # one GPQA protocol per call: nothink (primary) or forced (thinking closed at the budget)
            out[(r["model_id"], "gpqa_diamond")].append(dict(
                value=100 * float(r["accuracy"]), quant=r["quant"], repo=r["repo"], file=r["file"],
                lo=100 * float(r["ci95_lo"]), hi=100 * float(r["ci95_hi"]), mode=r["mode"],
                truncated=int(r["truncated"]) if r.get("truncated") else None, n=int(r["n"]),
                src=str(f.relative_to(ROOT))))
    return out


def frontier_meas(meas):
    """`meas` with the GPQA runs swapped for the mode-matched protocol (GPQA_FRONT_MODE) used by the frontier cell."""
    out = defaultdict(list, {k: v for k, v in meas.items() if k[1] != "gpqa_diamond"})
    for k, v in measured_quant(GPQA_FRONT_MODE).items():
        if k[1] == "gpqa_diamond":
            out[k] = v
    return out


TIERS_G = {}   # metric -> tier -> evidence -> best pick (set in run)
ELIG = {}   # (tier or capXb, metric) -> eligible counts, for the main table
LIC_RULE = ["inherited"]   # inherited (default): a derivative takes the stricter of its own and its base's tier


def metric_pools(atlas, subs, include_self=False):
    """Per language (task, metric): every scored original, as in figures.frontier_table (pool = originals whose
    norm_score for the task is PUBLISHED or MEASURED)."""
    recs = F.originals(atlas["records"])
    pools = []
    for s in subs:
        if s["id"] not in LANG_SUBS or s["scope"] != "v1":
            continue
        sid = s["id"]
        def selfrow(r):   # a model-card row: its record's norm_score is PREDICTED, so admit it explicitly
            return include_self and any((v.get("settings") or "").lower().startswith("self-reported")
                                        for k_, v in (r.get("raw_scores") or {}).items()
                                        if k_ in {m["id"] for m in s.get("primary_metrics") or []})
        pool = [r for r in recs if (((r.get("norm_score") or {}).get(sid) or {}).get("evidence_level")
                                    in ("MEASURED", "PUBLISHED")) or selfrow(r)]
        for m in s.get("primary_metrics") or []:
            pts = []
            for r in pool:
                v = (r.get("raw_scores") or {}).get(m["id"]) or {}
                if v.get("value") is None or v.get("evidence_level") not in ("MEASURED", "PUBLISHED"):
                    continue
                selfrep = (v.get("settings") or "").lower().startswith("self-reported")
                if selfrep and not include_self:
                    continue
                sc = 100.0 if v.get("unit") == "fraction" else 1.0
                lt, blic = inherited_tier(r["model_id"], r.get("license_tier"), r.get("base_model"))
                pts.append(dict(model=r["model_id"], y=float(v["value"]) * sc, params=F.model_params(r),
                                lic=lt if LIC_RULE[0] == "inherited" else r.get("license_tier"),
                                lic_declared=r.get("license_tier"), lic_inherited=lt, lic_base=blic, ev=v["evidence_level"], role=r.get("role"),
                                hand=bool(r.get("hand_resolved")) or (v.get("settings") or "").startswith("hand-resolved"),
                                rel=(r.get("release_date") or "")[:10], asof=(v.get("as_of") or "")[:10],
                                selfrep=selfrep, base=r.get("base_model")))
            if pts:
                pools.append(dict(sub=sid, metric=m["id"], kind=m.get("kind"), hib=m.get("higher_is_better", True),
                                  pts=pts))
    return pools


# --------------------------------------------------------------------------- feasibility

LC_CTX = {"ruler_128k": 131072, "longbench_v2": 131072}   # task context: RULER at 128k; LongBench v2 run truncated to 128k
CTX_FILES = {}        # metric -> files re-fitted at the task context (set by context_files)
KV_BYTES = [2]        # 2 = 16-bit KV cache (default), 1 = 8-bit KV cache


def context_files(files, ctx, kv_bytes=2):
    """Re-fit every text file at a long task context, with the KV-cache rule of paper/longctx.py: need = file +
    0.5 GB runtime + KV(4k) x ctx/4096 (x 1/2 for an 8-bit cache) + flash-attention mask; KV(4k) recovered from
    the snapshot as min_mem - disk - 0.5 (median over the model's files); the model needs a native window of
    >= 128,000 tokens. Tier fit as the pipeline: fits <= 0.9 x usable memory, tight <= usable, format support."""
    import longctx as LC
    import yaml
    pipe = yaml.safe_load((ROOT / "config/pipeline.yaml").read_text())
    fmt_ok, gpu_only = pipe["format_support"], set(pipe["gpu_only_quant"])
    cuda = set(pipe.get("cuda_classes") or ["gpu", "gpu_node"])
    oh = pipe["memory_model"]["overhead_gb"]["text"]
    frac = 0.9
    tl = LC.tiers(ROOT)
    out = {}
    for mid, fs in files.items():
        if not fs or fs[0]["area"] != "text":
            out[mid] = fs
            continue
        kvs = [f["mem"] - f["disk"] - oh for f in fs if f["mem"] is not None and f["disk"] is not None]
        kv4k = float(np.median(kvs)) if kvs else None
        win = max([f["ctx"] or 0 for f in fs])
        new = []
        for f in fs:
            g = dict(f)
            need = None
            if kv4k is not None and f["disk"] is not None and win >= 128000:
                need = f["disk"] + oh + max(kv4k, 0) * (ctx / 4096) * (kv_bytes / 2) + max(0, ctx - 4096) * LC.UBATCH * 2 / 1e9
            g["mem"] = need
            fit = {}
            for t, cls, usable in tl:
                if need is None or f["fmt"] not in fmt_ok.get(cls, []) or (f["qm"] in gpu_only and cls not in cuda) \
                        or (f["fmt"] == "mlx" and cls != "apple"):
                    fit[t] = "no"
                else:
                    fit[t] = "fits" if need <= frac * usable else ("tight" if need <= usable else "no")
            g["fit"] = fit
            new.append(g)
        out[mid] = new
    return out


def set_context(files, kv_bytes=2):
    CTX_FILES.clear()
    for m, ctx in LC_CTX.items():
        CTX_FILES[m] = context_files(files, ctx, kv_bytes)

def file_ok_tier(f, tier, files, strict=False, min_bits=MIN_BITS, loose=False):
    ok = NORESERVE if loose else FEASIBLE   # strict is the default rule now; kept for old call sites
    if f["fit"].get(tier) not in ok or (not f["orig"] and f["bits"] < min_bits):
        return False
    if f["qm"] == "torch_dynamic":
        return any(g["orig"] and g["fit"].get(tier) in ok for g in files)
    return True


def file_ok_mem(f, gb, files, min_bits=MIN_BITS, buffer=0.0):
    if f["mem"] is None or f["fmt"] not in CPU_FORMATS or f["qm"] in GPU_ONLY:
        return False
    if not f["orig"] and f["bits"] < min_bits:
        return False
    if f["mem"] + buffer > gb:
        return False
    if f["qm"] == "torch_dynamic":
        return any(g["orig"] and g["mem"] is not None and g["mem"] + buffer <= gb for g in files)
    return True


def model_scores(p, files, meas, metric, ok):
    """Score of one scored model under a constraint `ok(file)`, per evidence class (None = not available)."""
    fs = (CTX_FILES.get(metric) or files).get(p["model"], [])
    s = {}
    if p["hand"] and not files.get(p["model"]):
        return s   # leaderboard-only row (no files): can be a reference, never a local pick
    orig_fit = any(f["orig"] and ok(f) for f in fs)
    q = [f for f in fs if not f["orig"] and ok(f)]
    if orig_fit:
        s["PUB-orig"] = p["y"]
    if orig_fit or q:
        s["INH-q"] = p["y"]
    preds = [p["y"] * min(f["ret"], 100.0) / 100 for f in q if f["ret"] is not None]
    if orig_fit:
        preds.append(p["y"])
    if preds:
        s["PRED-q"] = max(preds)
    mq = []
    for run in meas.get((p["model"], metric), []):
        f = next((f for f in fs if f["repo"] == run["repo"] and f["file"] == run["file"]), None)
        if f is None:   # the run's file is not a cataloged variant: match by quant type
            f = next((f for f in fs if (f["qt"] or "").upper() == run["quant"].upper()), None)
        if f is not None and ok(f):
            mq.append(run["value"])
    if mq:
        s["MEAS-q"] = max(mq)
    return s


def reference(pool, ref_ok=None, drop_top=0, rank=1):
    key = (lambda x: x["y"]) if pool["hib"] else (lambda x: -x["y"])
    pts = sorted([x for x in pool["pts"] if (ref_ok or (lambda x: True))(x)],
                 key=lambda x: (key(x), -(x["params"] or 1e15)), reverse=True)
    if drop_top:
        gone = {x["model"] for x in [x for x in pts if (x["params"] or 1e15) > 1e10][:drop_top]}
        pts = [x for x in pts if x["model"] not in gone]
    return pts[rank - 1] if len(pts) >= rank else None


SCORE_MODE = ["ratio"]   # ratio (default) | chance (GPQA: (x-25)/(ref-25)) | range ((x-min)/(ref-min) over the pool)
CHANCE = {"gpqa_diamond": 25.0}


def score(pool, y, ref):
    mode = SCORE_MODE[0]
    if mode == "chance" and pool["metric"] in CHANCE:
        c = CHANCE[pool["metric"]]
        return max(0.0, min(100.0, 100 * (y - c) / (ref["y"] - c)))
    if mode == "range" and pool["metric"] != "lmarena_text":
        lo = min(x["y"] for x in pool["pts"]) if pool["hib"] else max(x["y"] for x in pool["pts"])
        return 100.0 if ref["y"] == lo else max(0.0, min(100.0, 100 * (y - lo) / (ref["y"] - lo)))
    return F.per_metric_score(y, ref["y"], pool["kind"], pool["hib"])


def best_under(pool, files, meas, cand_ok, file_ok, ref, classes=EV_ORDER):
    """Best model per evidence class among candidates (cand_ok on the point, file_ok on its files)."""
    out = {}
    for x in pool["pts"]:
        if not cand_ok(x):
            continue
        for ev, y in model_scores(x, files, meas, pool["metric"], file_ok).items():
            if ev not in classes:
                continue
            sc = score(pool, y, ref)
            if sc is not None and (ev not in out or sc > out[ev]["score"] + 1e-9):
                out[ev] = dict(score=sc, model=x["model"], params=x["params"], lic=x["lic"], raw=y)
    return out


def best_capped(pool, files, meas, cap, ref, lic_ok=None, host_file=True):
    """Size-cap view: PUB-orig = best original checkpoint <= cap (no memory rule); MEAS-q / PRED-q = best <= cap
    through a 4-5-bit or 8-bit file that fits the 16 GB host tier."""
    lic_ok = lic_ok or (lambda x: True)
    out = {}
    for x in pool["pts"]:
        if not (x["params"] and x["params"] <= cap and lic_ok(x)) or (x["hand"] and not files.get(x["model"])):
            continue
        sc = score(pool, x["y"], ref)
        if sc is not None and ("PUB-orig" not in out or sc > out["PUB-orig"]["score"] + 1e-9):
            out["PUB-orig"] = dict(score=sc, model=x["model"], params=x["params"], lic=x["lic"], raw=x["y"])
    host_ok = lambda f, x=None: True  # noqa: E731
    for x in pool["pts"]:
        if not (x["params"] and x["params"] <= cap and lic_ok(x)):
            continue
        fs = files.get(x["model"], [])
        ok = (lambda f, fs=fs: file_ok_tier(f, HOST, fs)) if host_file else host_ok
        for ev, y in model_scores(x, files, meas, pool["metric"], ok).items():
            if ev in ("MEAS-q", "PRED-q", "INH-q"):
                sc = score(pool, y, ref)
                if sc is not None and (ev not in out or sc > out[ev]["score"] + 1e-9):
                    out[ev] = dict(score=sc, model=x["model"], params=x["params"], lic=x["lic"], raw=y)
    return out


def klass(pool):
    nbig = sum(1 for x in pool["pts"] if (x["params"] or 0) > 1e10)
    harness_only = all(x["ev"] == "MEASURED" for x in pool["pts"])
    if pool["metric"] == "lmarena_text":
        return "arena"
    if not nbig or harness_only:
        return "by-design"
    ref = reference(pool)
    if ref and (ref["params"] or 0) <= 1e10:
        return "edge-ref"        # the best open model is itself edge-sized (e.g. MTEB): no size gap to measure
    return "gap"


# --------------------------------------------------------------------------- analyses

def run(atlas_path, out=OUT, make_fig=True):
    out.mkdir(parents=True, exist_ok=True)
    atlas, subs = load(atlas_path)
    snap = to_date(atlas.get("generated_at", "")) or date.today()
    files = files_by_model(atlas)
    set_context(files, 2)
    meas = measured_quant()
    meas_front = frontier_meas(meas)   # frontier cells: GPQA measured under budget-forced reasoning (mode-matched)
    pools = metric_pools(atlas, subs)
    nums = Nums()
    res = dict(snapshot=str(snap), atlas_version=atlas.get("atlas_version"), metrics=[])
    nums.set("snapshot", str(snap))

    for pool in pools:
        pool["class"] = klass(pool)
        pool["ref"] = reference(pool)
        pool["n"] = len(pool["pts"])
        pool["nedge"] = sum(1 for x in pool["pts"] if x["params"] and x["params"] <= 1e10)
        pool["nbig"] = sum(1 for x in pool["pts"] if (x["params"] or 0) > 1e10)
    shown = [p for p in pools if p["nedge"] > 0]
    gap = [p for p in shown if p["class"] == "gap"]
    for p in shown:
        REFS[p["metric"]] = p["ref"]["y"]
    res["no_edge"] = [p["metric"] for p in pools if p["nedge"] == 0]
    nums.set("metrics.noedge.names", ", ".join(MLABEL.get(m, m) for m in res["no_edge"]) or "none")
    nums.set("metrics.n", len(shown))
    nums.set("metrics.gap.n", len(gap))
    nums.set("metrics.gap.names", ", ".join(MLABEL.get(p["metric"], p["metric"]) for p in gap))
    nums.set("metrics.design.names", ", ".join(MLABEL.get(p["metric"], p["metric"]) for p in shown
                                               if p["class"] == "by-design"))

    def med(v):
        v = [x for x in v if x is not None]
        return float(np.median(v)) if v else None

    # measured quantized runs whose file is not a cataloged variant (fit unknown, so never credited)
    unc = []
    for (mid, m), runs in meas.items():
        fs = files.get(mid, [])
        for r_ in runs:
            if not any(f["repo"] == r_["repo"] and f["file"] == r_["file"] for f in fs) and \
                    not any((f["qt"] or "").upper() == r_["quant"].upper() for f in fs):
                unc.append((mid, m, r_["quant"], r_["value"]))
    res["measured_uncataloged"] = unc
    nums.set("meas.runs.n", sum(len(v) for v in meas.values()))
    nums.set("meas.uncataloged.n", len(unc))
    for mid, m, q, v in unc:
        if m == "gpqa_diamond":
            nums.set(f"meas.uncataloged.{kslug(short(mid))}.{q.lower().replace('_', '')}", v, "{:.1f}")

    # (1) size caps x evidence class -------------------------------------------------------------------------
    caps = {}
    for p in shown:
        caps[p["metric"]] = {c: best_capped(p, files, meas, c, p["ref"]) for c in CAP_GRID}
    cap_rows = []
    for p in shown:
        row = dict(metric=p["metric"], sub=p["sub"], cls=p["class"], ref=p["ref"]["model"], n=p["n"])
        for c in CAPS:
            row[c] = caps[p["metric"]][c]
        cap_rows.append(row)
    for c in CAPS:
        cn = f"{c / 1e9:g}b".replace(".", "p")
        for ev in ("PUB-orig", "PRED-q", "MEAS-q"):
            v = [caps[p["metric"]][c].get(ev, {}).get("score") for p in gap]
            m = med(v)
            if m is not None:
                nums.set(f"cap.{cn}.{kslug(ev).lower()}.median", m)
                vv = [x for x in v if x is not None]
                nums.set(f"cap.{cn}.{kslug(ev).lower()}.min", min(vv))
                nums.set(f"cap.{cn}.{kslug(ev).lower()}.max", max(vv))
                nums.set(f"cap.{cn}.{kslug(ev).lower()}.n", len(vv))
        for p in shown:
            b = caps[p["metric"]][c].get("PUB-orig")
            if b:
                k = kslug(p["metric"])
                val = b["score"] / 2 if p["class"] == "arena" else b["score"]
                nums.set(f"cap.{cn}.{k}", val)
                nums.set(f"cap.{cn}.{k}.model", short(b["model"]))
    # smallest cap within 5 / 10 points of the 10B-cap best (original precision)
    for p in shown:
        k = kslug(p["metric"])
        top = (caps[p["metric"]][10e9].get("PUB-orig") or {}).get("score")
        if top is None:
            continue
        for tol in (5, 10):
            c = next((c for c in CAP_GRID if (caps[p["metric"]][c].get("PUB-orig") or {}).get("score", -1) >= top - tol), None)
            if c:
                nums.set(f"within{tol}.{k}", f"{c / 1e9:g}")
                p.setdefault("within", {})[tol] = c

    # (2) device tiers and memory budgets x evidence class --------------------------------------------------------
    tiers = {}
    nt = {}   # tier -> {"MEAS-q": GPQA thinking-off pick}
    for p in shown:
        tiers[p["metric"]] = {}
        for t, _ in TIERS_ALL:
            per = {}
            for x in p["pts"]:
                fs = files.get(x["model"], [])
                ok = (lambda f, fs=fs, t=t: file_ok_tier(f, t, fs))
                for ev, y in model_scores(x, files, meas_front, p["metric"], ok).items():
                    sc = score(p, y, p["ref"])
                    if sc is not None and (ev not in per or sc > per[ev]["score"] + 1e-9):
                        per[ev] = dict(score=sc, model=x["model"], params=x["params"], lic=x["lic"], raw=y)
                if p["metric"] == "gpqa_diamond":   # thinking-off measured pick, kept as a sensitivity
                    y = model_scores(x, files, meas, p["metric"], ok).get("MEAS-q")
                    sc = score(p, y, p["ref"]) if y is not None else None
                    if sc is not None and ("MEAS-q" not in nt.get(t, {}) or sc > nt[t]["MEAS-q"]["score"] + 1e-9):
                        nt.setdefault(t, {})["MEAS-q"] = dict(score=sc, model=x["model"], params=x["params"],
                                                              lic=x["lic"], raw=y)
            tiers[p["metric"]][t] = per
    TIERS_G.clear(); TIERS_G.update(tiers)
    for t, _ in TIERS_ALL:
        tn = t.replace("_", "")
        for ev in EV_ORDER:
            v = [tiers[p["metric"]][t].get(ev, {}).get("score") for p in gap]
            vv = [x for x in v if x is not None]
            if vv:
                nums.set(f"tier.{tn}.{kslug(ev).lower()}.median", med(vv))
                nums.set(f"tier.{tn}.{kslug(ev).lower()}.min", min(vv))
                nums.set(f"tier.{tn}.{kslug(ev).lower()}.max", max(vv))
                nums.set(f"tier.{tn}.{kslug(ev).lower()}.n", len(vv))
        # sensitivity: the same medians with the GPQA measured cell under thinking off (not mode-matched)
        v = [(nt.get(t, {}).get("MEAS-q") if p["metric"] == "gpqa_diamond" else tiers[p["metric"]][t].get("MEAS-q"))
             for p in gap]
        vv = [b["score"] for b in v if b]
        if vv:
            nums.set(f"tier.{tn}.measq.nothink.median", med(vv))
            nums.set(f"tier.{tn}.measq.nothink.min", min(vv))
            nums.set(f"tier.{tn}.measq.nothink.max", max(vv))
            nums.set(f"tier.{tn}.measq.nothink.n", len(vv))
        b = nt.get(t, {}).get("MEAS-q")
        if b and any(p["metric"] == "gpqa_diamond" for p in shown):
            nums.set(f"tier.{tn}.gpqadiamond.measq.nothink", b["score"])
            nums.set(f"tier.{tn}.gpqadiamond.measq.nothink.model", short(b["model"]))
        for p in shown:
            k = kslug(p["metric"])
            for ev, b in tiers[p["metric"]][t].items():
                val = b["score"] / 2 if p["class"] == "arena" else b["score"]
                nums.set(f"tier.{tn}.{k}.{kslug(ev).lower()}", val)
                nums.set(f"tier.{tn}.{k}.{kslug(ev).lower()}.model", short(b["model"]))

    mem = {}
    for p in shown:
        mem[p["metric"]] = {}
        for gb in MEM_GRID:
            per = {}
            for x in p["pts"]:
                fs = files.get(x["model"], [])
                ok = (lambda f, fs=fs, gb=gb: file_ok_mem(f, gb, fs))
                for ev, y in model_scores(x, files, meas_front, p["metric"], ok).items():
                    sc = score(p, y, p["ref"])
                    if sc is not None and (ev not in per or sc > per[ev]["score"] + 1e-9):
                        per[ev] = dict(score=sc, model=x["model"], params=x["params"], lic=x["lic"], raw=y)
            mem[p["metric"]][gb] = per
    for gb in (2, 4, 8, 12):
        for ev in EV_ORDER:
            vv = [mem[p["metric"]][gb].get(ev, {}).get("score") for p in gap]
            vv = [x for x in vv if x is not None]
            if vv:
                nums.set(f"mem.{gb}gb.{kslug(ev).lower()}.median", med(vv))
                nums.set(f"mem.{gb}gb.{kslug(ev).lower()}.n", len(vv))

    for p in shown:   # how far the lossless assumption sits above the best measured quantized file (host tier)
        t = tiers[p["metric"]][HOST]
        if "MEAS-q" in t and "INH-q" in t:
            nums.set(f"tier.cpu4c16g.{kslug(p['metric'])}.overstate", t["INH-q"]["score"] - t["MEAS-q"]["score"])

    # gap split for the metrics with our own quantized runs: published full precision -> our Q8_0 -> our Q4_K_M,
    # on the model that holds the 16 GB measured frontier. harness = published - Q8_0 (protocol, budget, template,
    # build); quant = Q8_0 - Q4_K_M (same harness, same model).
    import longctx as LC
    usable = {t: u for t, _, u in LC.tiers(ROOT)}
    res["split"] = {}
    for p in shown:
        mq = (nt.get(HOST, {}) if p["metric"] == "gpqa_diamond" else tiers[p["metric"]][HOST]).get("MEAS-q")
        if not mq:
            continue
        mid, k = mq["model"], kslug(p["metric"])
        runs = {r_["quant"].upper(): r_ for r_ in meas.get((mid, p["metric"]), [])}
        pub = next((x["y"] for x in p["pts"] if x["model"] == mid), None)
        q8, q4 = runs.get("Q8_0"), runs.get("Q4_K_M")
        sp = dict(model=mid, pub=pub, q8=q8 and q8["value"], q4=q4 and q4["value"], ref=p["ref"]["y"])
        for lab, v in (("pub", pub), ("measq8", q8 and q8["value"]), ("measq4", q4 and q4["value"])):
            if v is not None:
                sp[lab + "_pct"] = score(p, v, p["ref"])
                nums.set(f"split.{k}.{lab}", sp[lab + "_pct"])
                nums.set(f"split.{k}.{lab}.raw", v, "{:.1f}")
        nums.set(f"split.{k}.model", short(mid))
        if sp.get("pub_pct") is not None and sp.get("measq8_pct") is not None:
            nums.set(f"split.{k}.harness", sp["pub_pct"] - sp["measq8_pct"])
        if sp.get("measq8_pct") is not None and sp.get("measq4_pct") is not None:
            nums.set(f"split.{k}.quant", sp["measq8_pct"] - sp["measq4_pct"])
        if q8 is not None:   # Q8_0 file: cataloged fit, else extrapolated from the model's cataloged GGUF files
            fs = (CTX_FILES.get(p["metric"]) or files).get(mid, [])
            f8 = next((f for f in fs if (f["qt"] or "").upper() == "Q8_0"), None)
            if f8 is not None:
                fit8, mem8 = f8["fit"].get(HOST), f8["mem"]
                how = "cataloged"
            else:
                g = [(f["bits"], f["mem"]) for f in fs if f["fmt"] == "gguf" and f["mem"] is not None and f["bits"]]
                if len(g) >= 2:
                    b_, a_ = np.polyfit([x for x, _ in g], [y for _, y in g], 1)
                    mem8 = a_ + b_ * 8.5
                    u = usable[HOST]
                    fit8 = "fits" if mem8 <= 0.9 * u else ("tight" if mem8 <= u else "no")
                else:
                    mem8, fit8 = None, None
                how = "extrapolated"
            sp.update(q8_fit=fit8, q8_mem=mem8, q8_fit_how=how)
            if fit8:
                nums.set(f"split.{k}.measq8.fit", f"{fit8} ({how})")
            if mem8 is not None:
                nums.set(f"split.{k}.measq8.mem", mem8, "{:.1f}")
            if fit8 in FEASIBLE:
                nums.set(f"tier.cpu4c16g.{k}.measq8", sp["measq8_pct"])
        res["split"][p["metric"]] = sp
        SPLIT[p["metric"]] = sp
    # GPQA protocol: the forced-thinking runs (thinking closed and "Answer:" forced at the budget) give the primary
    # (mode-matched) measured cell; the thinking-off cell is the sensitivity; plus truncation of each run
    meas_forced = measured_quant("forced")
    for p in shown:
        if p["metric"] != "gpqa_diamond":
            continue
        k = kslug(p["metric"])
        bestf = None
        for x in p["pts"]:
            fs = files.get(x["model"], [])
            sf = model_scores(x, files, meas_forced, p["metric"], lambda f, fs=fs: file_ok_tier(f, HOST, fs))
            if "MEAS-q" in sf:
                v = score(p, sf["MEAS-q"], p["ref"])
                if bestf is None or v > bestf[0]:
                    bestf = (v, x["model"], sf["MEAS-q"])
        if bestf:
            nums.set(f"tier.cpu4c16g.{k}.measq.forced", bestf[0])
            nums.set(f"tier.cpu4c16g.{k}.measq.forced.raw", bestf[2], "{:.1f}")
            nums.set(f"tier.cpu4c16g.{k}.measq.forced.model", short(bestf[1]))
        mq = tiers[p["metric"]][HOST].get("MEAS-q")   # primary: budget-forced reasoning (mode-matched)
        if mq:
            nums.set(f"tier.cpu4c16g.{k}.measq.raw", mq["raw"], "{:.1f}")
            nums.set(f"tier.cpu4c16g.{k}.measq.mode", "reasoning forced at the budget")
            r0 = max((r_ for r_ in meas_front.get((mq["model"], p["metric"]), []) if abs(r_["value"] - mq["raw"]) < 1e-9),
                     key=lambda r_: r_["value"], default=None)
            if r0 and r0.get("truncated") is not None:
                nums.set(f"tier.cpu4c16g.{k}.measq.truncated", r0["truncated"])
                nums.set(f"tier.cpu4c16g.{k}.measq.truncated.pct", 100 * r0["truncated"] / r0["n"], "{:.0f}")
        mq = nt.get(HOST, {}).get("MEAS-q")   # sensitivity: thinking off (not mode-matched to the reference)
        if mq:
            nums.set(f"tier.cpu4c16g.{k}.measq.nothink.raw", mq["raw"], "{:.1f}")
            nums.set(f"tier.cpu4c16g.{k}.measq.nothink.mode", "thinking off")
            r0 = max((r_ for r_ in meas.get((mq["model"], p["metric"]), []) if abs(r_["value"] - mq["raw"]) < 1e-9),
                     key=lambda r_: r_["value"], default=None)
            if r0 and r0.get("truncated") is not None:
                nums.set(f"tier.cpu4c16g.{k}.measq.nothink.truncated", r0["truncated"])
                nums.set(f"tier.cpu4c16g.{k}.measq.nothink.truncated.pct", 100 * r0["truncated"] / r0["n"], "{:.0f}")
            # forced-thinking split on the same model: published -> Q8_0 -> Q4_K_M
            runs = {r_["quant"].upper(): r_ for r_ in meas_forced.get((mq["model"], p["metric"]), [])}
            pubp = SPLIT.get(p["metric"], {}).get("pub_pct")
            q8f, q4f = runs.get("Q8_0"), runs.get("Q4_K_M")
            if q8f and q4f:
                v8, v4 = score(p, q8f["value"], p["ref"]), score(p, q4f["value"], p["ref"])
                nums.set(f"split.{k}.forced.measq8", v8); nums.set(f"split.{k}.forced.measq4", v4)
                nums.set(f"split.{k}.forced.measq8.raw", q8f["value"], "{:.1f}")
                nums.set(f"split.{k}.forced.measq4.raw", q4f["value"], "{:.1f}")
                nums.set(f"split.{k}.forced.quant", v8 - v4)
                if pubp is not None:
                    nums.set(f"split.{k}.forced.harness", pubp - v8)
                q8n, q4n = (SPLIT.get(p["metric"]) or {}).get("q8"), (SPLIT.get(p["metric"]) or {}).get("q4")
                nums.set(f"split.{k}.q4minusq8.forced.raw", q4f["value"] - q8f["value"], "{:+.1f}")
                if q8n is not None and q4n is not None:
                    nums.set(f"split.{k}.q4minusq8.raw", q4n - q8n, "{:+.1f}")
    # best same-harness Q8_0 value on the 16 GB laptop (cataloged Q8_0 files only), next to the measured Q4 frontier
    for p in shown:
        best8 = None
        for x in p["pts"]:
            fs = (CTX_FILES.get(p["metric"]) or files).get(x["model"], [])
            for r_ in meas.get((x["model"], p["metric"]), []):
                if r_["quant"].upper() != "Q8_0":
                    continue
                f = next((f for f in fs if (f["qt"] or "").upper() == "Q8_0"), None)
                if f is not None and file_ok_tier(f, HOST, fs):
                    v = score(p, r_["value"], p["ref"])
                    if best8 is None or v > best8[0]:
                        best8 = (v, x["model"])
        if best8:
            nums.set(f"tier.cpu4c16g.{kslug(p['metric'])}.measq8best", best8[0])
            nums.set(f"tier.cpu4c16g.{kslug(p['metric'])}.measq8best.model", short(best8[1]))

    # PREDICTED = original score x the variant record's quality_retained_pct (pipeline/normalize.py, from
    # curated/quant_retention.csv): a same-model MEASURED row where one exists, else the median of the measured
    # models in the same size bucket and quant type. All rows are multiple-choice retention (chance-adjusted mean of
    # HellaSwag, WinoGrande, ARC-Challenge, llama.cpp GGUF files vs BF16/F16, or Q8_0 for 7-8B) - never the task metric.
    rc = csv.DictReader(open(ROOT / "curated" / "quant_retention.csv"))
    rows_ = list(rc)
    nums.set("pred.rows", len(rows_))
    nums.set("pred.rows.measured", sum(1 for r_ in rows_ if r_["evidence_level"] == "MEASURED"))
    nums.set("pred.rows.bucket", sum(1 for r_ in rows_ if r_["evidence_level"] == "PREDICTED"))
    nums.set("pred.models", len({r_["model_id"] for r_ in rows_ if r_["model_id"]}))
    nums.set("pred.metric", "chance-adjusted mean of HellaSwag, WinoGrande and ARC-Challenge")
    mpairs = defaultdict(set)   # metric -> models with a same-harness Q4_K_M and Q8_0 run
    for (mid, m), runs in meas.items():
        qs = {r_["quant"].upper() for r_ in runs}
        if {"Q4_K_M", "Q8_0"} <= qs:
            mpairs[m].add(mid)
    for m, v in mpairs.items():
        nums.set(f"pred.taskpairs.{kslug(m)}", len(v))
    untested = [MLABEL.get(p["metric"], p["metric"]) for p in shown
                if p["sub"].startswith("text.") and not mpairs.get(p["metric"])]
    nums.set("pred.untested", ", ".join(untested))
    # which PREDICTED picks rest on a same-model measured retention row vs a size-bucket median
    for p in shown:
        b = tiers[p["metric"]][HOST].get("PRED-q")
        if not b:
            continue
        fs = (CTX_FILES.get(p["metric"]) or files).get(b["model"], [])
        evs = {f["ret_ev"] for f in fs if not f["orig"] and f["ret"] is not None and file_ok_tier(f, HOST, fs)}
        nums.set(f"pred.{kslug(p['metric'])}.retevidence", "/".join(sorted(e.lower() for e in evs if e)) or "original file")

    # (3) four views: unrestricted / memory / commercial / both, at each tier ---------------------------------------
    views = {}
    com = lambda x: x["lic"] in COMMERCIAL  # noqa: E731
    for p in shown:
        v = dict(unrestricted=dict(score=100.0, model=p["ref"]["model"], params=p["ref"]["params"], lic=p["ref"]["lic"]))
        cref = reference(p, ref_ok=lambda x: com(x) and not (x["hand"] and not files.get(x["model"])) or (com(x)))
        if cref:
            v["commercial"] = dict(score=score(p, cref["y"], p["ref"]), model=cref["model"], params=cref["params"],
                                   lic=cref["lic"])
        for t, _ in TIERS_ALL:
            for name, cand in (("memory", lambda x: True), ("both", com)):
                per = {}
                for x in p["pts"]:
                    if not cand(x):
                        continue
                    fs = files.get(x["model"], [])
                    ok = (lambda f, fs=fs, t=t: file_ok_tier(f, t, fs))
                    for ev, y in model_scores(x, files, meas_front, p["metric"], ok).items():
                        sc = score(p, y, p["ref"])
                        if sc is not None and (ev not in per or sc > per[ev]["score"] + 1e-9):
                            per[ev] = dict(score=sc, model=x["model"], params=x["params"], lic=x["lic"], raw=y)
                v[f"{name}.{t}"] = per
        views[p["metric"]] = v
    for t, _ in TIERS_ALL:
        tn = t.replace("_", "")
        for name in ("memory", "both"):
            for ev in ("PUB-orig", "PRED-q", "INH-q"):
                vv = [(views[p["metric"]].get(f"{name}.{t}") or {}).get(ev, {}).get("score") for p in gap]
                vv = [x for x in vv if x is not None]
                if vv:
                    nums.set(f"view.{name}.{tn}.{kslug(ev).lower()}.median", med(vv))
    for p in shown:   # candidates behind the license finding: scored models with a fitting file on the host tier
        fitting = []
        for x in p["pts"]:
            fs = files.get(x["model"], [])
            sc_ = model_scores(x, files, meas, p["metric"], lambda f, fs=fs: file_ok_tier(f, HOST, fs))
            if "INH-q" in sc_:
                fitting.append(x)
        k = kslug(p["metric"])
        nums.set(f"view.{k}.cand.n", len(fitting))
        nums.set(f"view.{k}.cand.comm", sum(1 for x in fitting if x["lic"] in COMMERCIAL))
        nums.set(f"view.{k}.scored.comm", sum(1 for x in p["pts"] if x["lic"] in COMMERCIAL))
        nums.set(f"view.{k}.scored.n", len(p["pts"]))
        p["cand"] = (len(fitting), sum(1 for x in fitting if x["lic"] in COMMERCIAL))
    vc = [views[p["metric"]].get("commercial", {}).get("score") for p in gap]
    nums.set("view.commercial.median", med(vc))
    nums.set("view.commercial.min", min(x for x in vc if x is not None))
    nums.set("view.commercial.same", sum(1 for x in vc if x is not None and x >= 99.95))
    # license cost on top of memory (host tier, upper and predicted bounds): points lost by adding the license rule
    for ev in ("PUB-orig", "PRED-q", "INH-q"):
        d = []
        for p in gap:
            a = (views[p["metric"]].get(f"memory.{HOST}") or {}).get(ev, {}).get("score")
            b = (views[p["metric"]].get(f"both.{HOST}") or {}).get(ev, {}).get("score")
            if a is not None and b is not None:
                d.append(a - b)
        if d:
            nums.set(f"view.licensecost.host.{kslug(ev).lower()}.median", med(d), "{:.1f}")
            nums.set(f"view.licensecost.host.{kslug(ev).lower()}.max", max(d), "{:.1f}")
            nums.set(f"view.licensecost.host.{kslug(ev).lower()}.zero", sum(1 for x in d if x < 0.05))
            nums.set(f"view.licensecost.host.{kslug(ev).lower()}.changed", sum(1 for x in d if x >= 0.05))
            nums.set(f"view.licensecost.host.{kslug(ev).lower()}.n", len(d))
    # how many 16 GB best picks (lossless) are not commercially usable (license tier A or B)
    picks = [(p, (views[p["metric"]].get(f"memory.{HOST}") or {}).get("INH-q")) for p in shown]
    picks = [(p, b) for p, b in picks if b]
    nc_ = [(p, b) for p, b in picks if b["lic"] not in COMMERCIAL]
    nums.set("view.notcommercial.host.n", len(nc_))
    nums.set("view.notcommercial.host.of", len(picks))
    nums.set("view.notcommercial.host.names", ", ".join(f"{MLABEL.get(p['metric'], p['metric'])} "
                                                        f"({short(b['model'])}, tier {b['lic']})" for p, b in nc_) or "none")
    for p in shown:
        k = kslug(p["metric"])
        v = views[p["metric"]]
        arena = p["class"] == "arena"
        if "commercial" in v:
            nums.set(f"view.{k}.commercial", v["commercial"]["score"] / (2 if arena else 1))
            nums.set(f"view.{k}.commercial.model", short(v["commercial"]["model"]))
        for name in ("memory", "both"):
            for ev in ("PUB-orig", "PRED-q", "INH-q", "MEAS-q"):
                b = (v.get(f"{name}.{HOST}") or {}).get(ev)
                if b:
                    nums.set(f"view.{k}.{name}.{kslug(ev).lower()}", b["score"] / (2 if arena else 1))
                    nums.set(f"view.{k}.{name}.{kslug(ev).lower()}.model", short(b["model"]))

    # (4) coverage by task, size, popularity; reference age -------------------------------------------------------
    cov = coverage(atlas, subs, nums)
    age = ref_age(pools, shown, snap, files, meas, nums)

    # (5) sensitivity ------------------------------------------------------------------------------------------------
    sens = sensitivity(atlas, subs, pools, gap, files, meas_front, nums, meas_nothink=meas)

    # (6) round-2 checks: predicted-cell provenance, prior validation, intervals, fixed-set medians, official pool
    res["round2"] = round2(atlas, shown, gap, files, meas, caps, tiers, views, snap, nums, out, meas_front=meas_front)

    # (7) round-3 checks: no parameter cap on the 16 GB laptop; license tiers of derivatives
    res["nocap"] = nocap(shown, gap, files, meas_front, pools, tiers, nums, out)
    license_check(atlas, subs, shown, gap, files, meas_front, views, nums)
    round4(atlas, subs, shown, gap, files, meas, caps, tiers, views, nums, out)
    kvcount(atlas, nums)
    offload(atlas, subs, shown, files, meas, tiers, nums, out)
    res["harness"] = harness_check(nums, out)
    res["memerr"] = memerr(atlas, files, nums, out)
    ELIG.clear(); ELIG.update(eligible(shown, files, meas, caps, nums))

    # tables -----------------------------------------------------------------------------------------------------
    write_tables(out, shown, caps, tiers, views, cov, age, sens, res["round2"])
    res["metrics"] = [dict(sub=p["sub"], metric=p["metric"], cls=p["class"], n=p["n"], n_edge=p["nedge"],
                           n_big=p["nbig"], ref=p["ref"]["model"], ref_raw=p["ref"]["y"],
                           caps={f"{c / 1e9:g}B": caps[p["metric"]][c] for c in CAP_GRID},
                           tiers=tiers[p["metric"]], memory={str(g): mem[p["metric"]][g] for g in MEM_GRID},
                           views=views[p["metric"]]) for p in shown]
    res["coverage"] = cov
    res["reference_age"] = age
    res["sensitivity"] = sens
    (out / "acl_rq1_frontier.json").write_text(json.dumps(res, indent=1, default=str) + "\n")
    nums.write(out / "acl_rq1_numbers.tex")
    if make_fig:
        figure(out, shown, caps, mem, views, cov, tiers, meas_points(meas_front, files), extra=dict(nocap=res["nocap"], age=age))
        app_figures(out, shown, caps, tiers, sens, res["round2"]["cells"], nums)
    print(f"rq1_frontier: {len(nums.v)} keys, {len(shown)} metrics ({len(gap)} gap) -> {out}")
    return res, nums


# --------------------------------------------------------------------------- coverage

def coverage(atlas, subs, nums):
    """Share of edge models (pipeline role=edge, original records) with a PUBLISHED or MEASURED score (model-card
    self-reports excluded), per language metric, by size band and by download quartile (bench/catalog.json, 30-day
    downloads at harvest). Denominator per metric = the edge models that could carry it: every text-area model for the
    text metrics (chat, reasoning, coding and long-context scores all sit on chat-capable LLM records), the task's own
    models for embeddings and reranking. Base (pretrained) checkpoints are counted separately: the pipeline lists them
    but never scores them for chat."""
    cat = ROOT / "bench" / "catalog.json"
    dl = {}
    if cat.exists():
        dl = {m["model_id"]: m.get("hf_downloads") for m in json.loads(cat.read_text())["models"]}
    metric_pool = {"text": [m["id"] for s in subs if s["id"] in LANG_SUBS and s["id"].startswith("text.")
                            for m in (s.get("primary_metrics") or [])],
                   "retrieval.embeddings": ["mteb_mean"], "retrieval.reranking": ["rerank_ndcg10"]}
    rows = []
    for r in F.originals(atlas["records"]):
        if r.get("hand_resolved") or r.get("role") != "edge":
            continue
        grp = "text" if r.get("area") == "text" else r.get("sub_area")
        if grp not in metric_pool:
            continue
        ns = ((r.get("norm_score") or {}).get(r.get("sub_area")) or {})
        sc = {}
        for m in metric_pool[grp]:
            v = (r.get("raw_scores") or {}).get(m) or {}
            sc[m] = (v.get("value") is not None and v.get("evidence_level") in ("MEASURED", "PUBLISHED")
                     and not (v.get("settings") or "").lower().startswith("self-reported"))
        rows.append(dict(grp=grp, model=r["model_id"], params=F.model_params(r), sc=sc, any=any(sc.values()),
                         dl=dl.get(r["model_id"]), base="base_checkpoint" in (ns.get("method") or "")))
    out = dict(by_metric={}, by_metric_band={}, by_band={}, by_pop={}, groups={})
    for grp, ms in metric_pool.items():
        g = [x for x in rows if x["grp"] == grp]
        out["groups"][grp] = dict(n=len(g), base=sum(x["base"] for x in g), any=sum(x["any"] for x in g))
        nums.set(f"cov.{kslug(grp)}.n", len(g), "{:,}")
        nums.set(f"cov.{kslug(grp)}.base", sum(x["base"] for x in g), "{:,}")
        nums.set(f"cov.{kslug(grp)}.any", sum(x["any"] for x in g), "{:,}")
        nums.set(f"cov.{kslug(grp)}.any.pct", 100 * sum(x["any"] for x in g) / max(1, len(g)))
        for m in ms:
            k = sum(x["sc"][m] for x in g)
            out["by_metric"][m] = (grp, len(g), k)
            nums.set(f"cov.m.{kslug(m)}.scored", k, "{:,}")
            nums.set(f"cov.m.{kslug(m)}.pct", 100 * k / max(1, len(g)), "{:.1f}")
            for lab, lo, hi in BANDS:
                b = [x for x in g if x["params"] and lo < x["params"] <= hi]
                if b:
                    out["by_metric_band"][f"{m}|{lab}"] = (len(b), sum(x["sc"][m] for x in b))
    nums.set("cov.all.n", len(rows), "{:,}")
    nums.set("cov.all.scored", sum(x["any"] for x in rows), "{:,}")
    nums.set("cov.all.pct", 100 * sum(x["any"] for x in rows) / max(1, len(rows)))
    for lab, lo, hi in BANDS:
        b = [x for x in rows if x["params"] and lo < x["params"] <= hi]
        if b:
            out["by_band"][lab] = (len(b), sum(x["any"] for x in b))
            nums.set(f"cov.band.{kslug(lab)}.pct", 100 * sum(x["any"] for x in b) / len(b))
            nums.set(f"cov.band.{kslug(lab)}.n", len(b), "{:,}")
    withdl = [x for x in rows if x["dl"] is not None]
    if withdl:
        qs = np.percentile([x["dl"] for x in withdl], [25, 50, 75, 90])
        groups = [("bottom quartile", lambda d: d <= qs[0]), ("2nd quartile", lambda d: qs[0] < d <= qs[1]),
                  ("3rd quartile", lambda d: qs[1] < d <= qs[2]), ("top quartile", lambda d: d > qs[2]),
                  ("top decile", lambda d: d > qs[3])]
        out["by_metric_pop"] = {}
        for lab, f in groups:
            g = [x for x in withdl if f(x["dl"])]
            if g:
                out["by_pop"][lab] = (len(g), sum(x["any"] for x in g))
                for grp, ms in metric_pool.items():
                    gg = [x for x in g if x["grp"] == grp]
                    for m in ms:
                        out["by_metric_pop"][f"{m}|{lab}"] = (len(gg), sum(x["sc"][m] for x in gg))
                nums.set(f"cov.pop.{kslug(lab)}.pct", 100 * sum(x["any"] for x in g) / len(g))
        nums.set("cov.pop.n", len(withdl), "{:,}")
        sc = [x["dl"] for x in withdl if x["any"]]
        un = [x["dl"] for x in withdl if not x["any"]]
        if sc and un:
            nums.set("cov.pop.dl.scored.median", float(np.median(sc)), "{:,.0f}")
            nums.set("cov.pop.dl.unscored.median", float(np.median(un)), "{:,.0f}")
    nb = [x for x in rows if x["base"]]
    nums.set("cov.base.n", len(nb), "{:,}")
    nums.set("cov.base.scored", sum(x["any"] for x in nb), "{:,}")
    return out


def ref_age(pools, shown, snap, files, meas, nums):
    """Age of each reference score (as_of) and of the reference model (release), stale flag, and the best 16 GB
    model's score against the newest self-reported reference (curated/current_frontier_refs.csv)."""
    cur = defaultdict(list)
    p = ROOT / "curated" / "current_frontier_refs.csv"
    if p.exists():
        for r in csv.DictReader(open(p)):
            cur[r["metric"]].append(r)
    rows = []
    nstale = 0
    for pool in shown:
        ref = pool["ref"]
        a = to_date(ref["asof"])
        if a is not None and a >= snap:
            a = None      # as_of = the harvest date (live leaderboard pulled at build time): no score date of its own
        rel = to_date(ref["rel"])
        age = months(a, snap) if a else None
        model_age = months(rel, snap) if rel else None
        stale = age is not None and age > STALE_MONTHS
        nstale += bool(stale) and pool["class"] == "gap"
        newest = None
        if cur.get(pool["metric"]):
            c = max(cur[pool["metric"]], key=lambda r: float(r["value"]) / (100 if r["unit"] == "percent" and pool["metric"] != "lmarena_text" else 1))
            cv = float(c["value"]) * (1 if c["unit"] == "percent" else 100)
            if cv > ref["y"]:
                newest = dict(model=c["model_id"], value=cv, released=c["released"])
        row = dict(metric=pool["metric"], cls=pool["class"], ref=ref["model"], ref_y=ref["y"], ref_params=ref["params"],
                   asof=ref["asof"], released=ref["rel"], age_months=age, model_age_months=model_age, stale=stale,
                   newest=newest,
                   n_after=(sum(1 for x in pool["pts"] if x["rel"] and to_date(x["rel"]) and to_date(x["rel"]) > a) if a else None))
        if newest:
            hostbest = None
            for x in pool["pts"]:
                fs = files.get(x["model"], [])
                s = model_scores(x, files, meas, pool["metric"], lambda f, fs=fs: file_ok_tier(f, HOST, fs))
                for ev in ("PUB-orig", "INH-q"):
                    if ev in s:
                        sc = F.per_metric_score(s[ev], newest["value"], pool["kind"], pool["hib"])
                        row.setdefault(f"vs_newest_{ev}", -1)
                        row[f"vs_newest_{ev}"] = max(row[f"vs_newest_{ev}"], sc)
            k = kslug(pool["metric"])
            for ev in ("PUB-orig", "INH-q"):
                if row.get(f"vs_newest_{ev}", -1) >= 0:
                    nums.set(f"age.{k}.newest.{kslug(ev).lower()}", row[f"vs_newest_{ev}"])
            nums.set(f"age.{k}.newest.model", short(newest["model"]))
        k = kslug(pool["metric"])
        if age is not None:
            nums.set(f"age.{k}.months", age)
        if model_age is not None:
            nums.set(f"age.{k}.modelmonths", model_age)
        nums.set(f"age.{k}.ref", short(ref["model"]))
        nums.set(f"age.{k}.stale", "yes" if stale else "no")
        rows.append(row)
    nums.set("age.stale.n", nstale)
    st = [r for r in rows if r["stale"] and r["cls"] == "gap"]
    nums.set("age.stale.names", ", ".join(MLABEL.get(r["metric"], r["metric"]) for r in st) or "none")
    ages = [r["age_months"] for r in rows if r["cls"] == "gap" and r["age_months"] is not None]
    if ages:
        nums.set("age.min", min(ages)); nums.set("age.max", max(ages))
    return rows


# --------------------------------------------------------------------------- sensitivity

def sensitivity(atlas, subs, pools, gap, files, meas, nums, meas_nothink=None):
    """Median (and range) over the gap metrics of the best host-tier model's score, as each threshold moves.
    Every variant is computed twice: under the lossless bound (INH-q, default) and for original files only
    (PUB-orig), with per-metric values, so the text can quote either bound."""
    def host_score(p, ev="INH-q", ref=None, min_bits=MIN_BITS, strict=False, cand=lambda x: True, tier=HOST,
                   mem_gb=None, buffer=0.0, loose=False, mq=None):
        ref = ref or p["ref"]
        best = None
        for x in p["pts"]:
            if not cand(x):
                continue
            fs = files.get(x["model"], [])
            if mem_gb is None:
                ok = (lambda f, fs=fs: file_ok_tier(f, tier, fs, strict=strict, min_bits=min_bits, loose=loose))
            else:
                ok = (lambda f, fs=fs: file_ok_mem(f, mem_gb, fs, min_bits=min_bits, buffer=buffer))
            s = model_scores(x, files, mq or meas, p["metric"], ok)
            if ev in s:
                sc = score(p, s[ev], ref)
                best = sc if best is None else max(best, sc)
        return best

    R = []

    def stats(v):
        v = [x for x in v if x is not None]
        return dict(n=len(v), median=float(np.median(v)) if v else None, lo=min(v) if v else None,
                    hi=max(v) if v else None)

    def row(group, label, key, fn, metrics=None, twin=True):
        """fn(ev) -> values per metric in `metrics` (default: the gap metrics)."""
        ms = metrics if metrics is not None else gap
        vi = fn("INH-q")
        vo = fn("PUB-orig") if twin else [None] * len(ms)
        r = dict(group=group, label=label, key=key, **stats(vi), orig=stats(vo),
                 per={pm["metric"]: (o, i) for pm, o, i in zip(ms, vo, vi)})
        R.append(r)

    diffm = [f"{MLABEL.get(p['metric'], p['metric'])}: {esc(short(TIERS_G[p['metric']][HOST]['PRED-q']['model']))}"
             for p in gap if TIERS_G[p["metric"]][HOST].get("PRED-q") and TIERS_G[p["metric"]][HOST].get("INH-q")
             and TIERS_G[p["metric"]][HOST]["PRED-q"]["model"] != TIERS_G[p["metric"]][HOST]["INH-q"]["model"]]
    row("Evidence class (16 GB laptop)", "quantized, predicted (MC prior; not in the headline"
        + (f"; {', '.join(diffm)}, a different model from the lossless pick" if diffm else "") + ")", "ev.predq",
        lambda ev: [host_score(p, "PRED-q") for p in gap], twin=False)
    # measured cell (our runs): GPQA under budget-forced reasoning (default, mode-matched to the reference) and
    # under thinking off (sensitivity); other metrics unchanged
    gq = [p for p in gap if p["metric"] == "gpqa_diamond"]
    if meas_nothink is not None and gq:
        row("Evidence class (16 GB laptop)", "measured (our runs; GPQA reasoning forced at the budget, default)",
            "ev.measq", lambda ev: [host_score(p, "MEAS-q") for p in gap], twin=False)
        row("Evidence class (16 GB laptop)", "measured, GPQA thinking off (not mode-matched)", "ev.measq.nothink",
            lambda ev: [host_score(p, "MEAS-q", mq=meas_nothink if p["metric"] == "gpqa_diamond" else None)
                        for p in gap], twin=False)
    for b in (2.5, 3.5, 4.5, 6.0, 8.0):
        row("Lowest bit width counted (16 GB laptop)", f"$\\geq${b:g} bits", f"bits.{kslug(str(b))}",
            lambda ev, b=b: [host_score(p, ev, min_bits=b) for p in gap])
    row("Fit rule (16 GB laptop)", "fits with the 10\\% reserve (default)", "fit.default",
        lambda ev: [host_score(p, ev) for p in gap])
    row("Fit rule (16 GB laptop)", "no reserve (up to 100\\% of usable memory)", "fit.noreserve",
        lambda ev: [host_score(p, ev, loose=True) for p in gap])
    for buf in (0.0, 1.5):
        row("Fit rule (16 GB laptop)", f"12 GB for the model, +{buf:g} GB buffer", f"fit.buf{kslug(str(buf))}",
            lambda ev, buf=buf: [host_score(p, ev, mem_gb=12, buffer=buf) for p in gap])
    for lab, kw, k in (("best open model (default)", {}, "ref.best"), ("second-best open model", dict(rank=2), "ref.second"),
                       ("best after dropping the top large model", dict(drop_top=1), "ref.drop1"),
                       ("best after dropping the top 3 large models", dict(drop_top=3), "ref.drop3"),
                       ("best open model without hand-resolved rows", dict(ref_ok=lambda x: not x["hand"]), "ref.nohand")):
        row("Reference (16 GB laptop)", lab, k,
            lambda ev, kw=kw: [host_score(p, ev, ref=reference(p, **kw)) if reference(p, **kw) else None for p in gap])
    snapd = to_date(atlas.get("generated_at", "")) or date.today()
    for mo in (24, 12):
        def recent(x, mo=mo):
            a = to_date(x["asof"])
            return a is not None and months(a, snapd) <= mo

        def fn(ev, recent=recent):
            out_ = []
            for p in gap:
                r_ = reference(p, ref_ok=recent)
                out_.append(host_score(p, ev, ref=r_, cand=recent) if r_ else None)
            return out_
        row("Score age (16 GB laptop)", f"scores at most {mo} months old (both sides)", f"age.le{mo}", fn)
    pools_self = {p["metric"]: p for p in metric_pools(atlas, subs, include_self=True)}

    def fn_self(ev):
        out_ = []
        for p in gap:
            q = dict(pools_self[p["metric"]])
            q["ref"] = reference(q)
            out_.append(host_score(q, ev, ref=q["ref"]))
        return out_
    row("Score source (16 GB laptop)", "self-reported model-card rows included", "self", fn_self)
    for mode, lab in (("chance", "GPQA chance-adjusted (25\\% floor)"), ("range", "range-normalized (min to reference)")):
        SCORE_MODE[0] = mode
        row("Score scale (16 GB laptop)", lab, f"scale.{mode}", lambda ev: [host_score(p, ev) for p in gap])
        for ev in ("PUB-orig", "INH-q", "MEAS-q"):
            for p in gap:
                v = host_score(p, ev)
                if v is not None:
                    nums.set(f"scale.{mode}.{kslug(p['metric'])}.{kslug(ev).lower()}", v)
        for c in CAPS:
            for p in gap:
                b = best_capped(p, files, meas, c, p["ref"]).get("PUB-orig")
                if b:
                    nums.set(f"scale.{mode}.{kslug(p['metric'])}.cap{c / 1e9:g}b", b["score"])
        SCORE_MODE[0] = "ratio"
    snapd0 = to_date(atlas.get("generated_at", "")) or date.today()
    fresh = [p for p in gap if to_date(p["ref"]["asof"]) and months(to_date(p["ref"]["asof"]), snapd0) <= STALE_MONTHS
             or (to_date(p["ref"]["asof"]) and to_date(p["ref"]["asof"]) >= snapd0)]
    row("Reference age (16 GB laptop)", "only metrics with a reference score $\\leq$12 months old",
        "freshref", lambda ev: [host_score(p, ev) for p in fresh], metrics=fresh)
    nums.set("sens.freshref.names", ", ".join(MLABEL.get(p["metric"], p["metric"]) for p in fresh))
    set_context(files, 1)
    row("Long-context KV cache (16 GB laptop)", "8-bit KV cache at 128k", "kv8", lambda ev: [host_score(p, ev) for p in gap])
    for p in gap:
        if p["metric"] in LC_CTX:
            for ev in ("PUB-orig", "INH-q"):
                v = host_score(p, ev)
                if v is not None:
                    nums.set(f"kv8.{kslug(p['metric'])}.{kslug(ev).lower()}", v)
    CTX_FILES.clear()
    row("Long-context KV cache (16 GB laptop)", "4k-token cache (catalog default, not task-aware)", "kv4k",
        lambda ev: [host_score(p, ev) for p in gap])
    set_context(files, 2)
    for t, lab in TIERS_ALL:
        row("Device tier", lab, f"tier.{t.replace('_', '')}", lambda ev, t=t: [host_score(p, ev, tier=t) for p in gap])
    for r in R:
        for suffix, st in (("", r), (".orig", r["orig"])):
            if st["median"] is not None:
                nums.set(f"sens.{r['key']}{suffix}.median", st["median"])
                nums.set(f"sens.{r['key']}{suffix}.n", st["n"])
                nums.set(f"sens.{r['key']}{suffix}.min", st["lo"])
                nums.set(f"sens.{r['key']}{suffix}.max", st["hi"])
        for m, (o, i) in r["per"].items():   # per-metric values: sens.<key>.<metric>.{inhq,puborig}
            if i is not None:
                nums.set(f"sens.{r['key']}.{kslug(m)}.inhq", i)
            if o is not None:
                nums.set(f"sens.{r['key']}.{kslug(m)}.puborig", o)
    for bound, get in (("", lambda r: r["median"]), (".orig", lambda r: r["orig"]["median"])):
        meds = [get(r) for r in R if get(r) is not None
                and not r["group"].startswith(("Device", "Evidence", "Lowest", "Score scale", "Long-context"))]
        nums.set(f"sens.robust{bound}.min", min(meds)); nums.set(f"sens.robust{bound}.max", max(meds))
    # per-metric score-age effect: how far each metric moves when only scores <= 24 / 12 months old count
    for mo in (24, 12):
        r = next(r for r in R if r["key"] == f"age.le{mo}")
        base = next(r for r in R if r["key"] == "fit.default")
        moved = [m for m in r["per"] if r["per"][m][1] is not None and base["per"][m][1] is not None
                 and abs(r["per"][m][1] - base["per"][m][1]) >= 0.5]
        lost = [m for m in r["per"] if r["per"][m][1] is None and base["per"][m][1] is not None]
        nums.set(f"sens.age.le{mo}.moved", ", ".join(MLABEL.get(m, m) for m in moved) or "none")
        nums.set(f"sens.age.le{mo}.moved.n", len(moved))
        nums.set(f"sens.age.le{mo}.lost", ", ".join(MLABEL.get(m, m) for m in lost) or "none")
        nums.set(f"sens.age.le{mo}.lost.n", len(lost))
        for p in gap:   # how many of the metric's scores are that recent
            nums.set(f"sens.age.le{mo}.{kslug(p['metric'])}.pool",
                     sum(1 for x in p["pts"] if to_date(x["asof"]) and months(to_date(x["asof"]), snapd) <= mo))
            nums.set(f"sens.age.le{mo}.{kslug(p['metric'])}.poolall", len(p["pts"]))
    # self-reported scores: excluded from every numerator and reference by default; count cells they would change
    r = next(r for r in R if r["key"] == "self")
    base = next(r for r in R if r["key"] == "fit.default")
    nums.set("self.numerator", "no")
    nums.set("self.rows", sum(1 for p in pools_self.values() for x in p["pts"] if x["selfrep"]))
    nums.set("self.rows.edge", sum(1 for p in pools_self.values() for x in p["pts"]
                                   if x["selfrep"] and (x["params"] or 1e15) <= 1e10))
    ch = [m for m in r["per"] for j in (0, 1)
          if (r["per"][m][j] is None) != (base["per"][m][j] is None)
          or (r["per"][m][j] is not None and abs(r["per"][m][j] - base["per"][m][j]) >= 0.5)]
    nums.set("self.cells.changed", len(ch))
    nums.set("self.cells.changed.names", ", ".join(sorted({MLABEL.get(m, m) for m in ch})) or "none")
    return R


# --------------------------------------------------------------------------- round-3 checks

# Bits per weight of llama.cpp GGUF files, measured on Qwen3-8B in the snapshot (disk_gb x 8 / params_total).
SYNTH_BPW = {"Q4_K_M": 4.91, "Q8_0": 8.51}


def synth_files(files, pools):
    """No-parameter-cap variant: models above 10B are reference ceilings in the atlas and carry no quantized files.
    For each scored text or vision-language model above 10B with an original file but no quantized one, add EXTRAPOLATED Q4_K_M and
    Q8_0 GGUF files: disk = params x bpw / 8, need = disk + 0.5 GB runtime + KV(4k) from the original's record,
    tier fit by the pipeline rule (fits <= 0.9 x usable, tight <= usable). Marked synth=True."""
    import longctx as LC
    import yaml
    pipe = yaml.safe_load((ROOT / "config/pipeline.yaml").read_text())
    fmt_ok = pipe["format_support"]
    tl = LC.tiers(ROOT)
    out = {k: list(v) for k, v in files.items()}
    params = {x["model"]: x["params"] for p in pools for x in p["pts"]}
    for mid, fs in files.items():
        pr = params.get(mid)
        if not pr or pr <= 1e10 or not fs or any(not f["orig"] for f in fs) or fs[0]["area"] not in ("text", "vision"):
            continue
        oh = pipe["memory_model"]["overhead_gb"][fs[0]["area"]]
        o = next((f for f in fs if f["orig"]), None)
        if o is None or o["mem"] is None or o["disk"] is None:
            continue
        kv4k = max(0.0, o["mem"] - o["disk"] - oh)
        for qt, bpw in SYNTH_BPW.items():
            disk = pr * bpw / 8 / 1e9
            need = disk + oh + kv4k
            fit = {t: ("no" if "gguf" not in fmt_ok.get(cls, []) else
                       ("fits" if need <= 0.9 * usable else ("tight" if need <= usable else "no"))) for t, cls, usable in tl}
            out[mid].append(dict(id=f"{mid}::{qt}-extrapolated", orig=False, qm="gguf", qt=qt, bits=bpw, fmt="gguf",
                                 mem=need, fit=fit, disk=disk, ctx=o["ctx"], area=fs[0]["area"], ret=None, ret_ev=None,
                                 repo=None, file=None, synth=True))
    return out


def nocap(shown, gap, files, meas, pools, tiers, nums, out=OUT):
    """16 GB laptop frontier with candidates chosen by fit alone (no 10B cap), using extrapolated GGUF files for
    models above 10B. Keys nocap.<metric>.{puborig,measq,inhq}[.model|.synth], nocap.<ev>.median/.n,
    nocap.changed(.n): metrics whose lossless cell moves."""
    sf = synth_files(files, pools)
    saved = dict(CTX_FILES)
    CTX_FILES.clear()
    for m, ctx in LC_CTX.items():
        CTX_FILES[m] = context_files(sf, ctx, 2)
    res = {}
    for p in shown:
        per = {}
        for x in p["pts"]:
            fs = (CTX_FILES.get(p["metric"]) or sf).get(x["model"], [])
            ok = (lambda f, fs=fs: file_ok_tier(f, HOST, fs))
            for ev, y in model_scores(x, sf, meas, p["metric"], ok).items():
                sc = score(p, y, p["ref"])
                if sc is not None and (ev not in per or sc > per[ev]["score"] + 1e-9):
                    per[ev] = dict(score=sc, model=x["model"], params=x["params"], raw=y)
        res[p["metric"]] = per
    CTX_FILES.clear(); CTX_FILES.update(saved)
    nsynth = sum(1 for fs in sf.values() for f in fs if f.get("synth")) // len(SYNTH_BPW)
    nums.set("nocap.models", nsynth)
    changed = []
    for p in shown:
        k = kslug(p["metric"]); ar = p["class"] == "arena"
        for ev in ("PUB-orig", "MEAS-q", "INH-q"):
            b = res[p["metric"]].get(ev)
            if b:
                nums.set(f"nocap.{k}.{kslug(ev).lower()}", b["score"] / (2 if ar else 1))
                nums.set(f"nocap.{k}.{kslug(ev).lower()}.model", short(b["model"]))
                nums.set(f"nocap.{k}.{kslug(ev).lower()}.params", (b["params"] or 0) / 1e9, "{:.1f}")
                nums.set(f"nocap.{k}.{kslug(ev).lower()}.synth", "yes" if (b["params"] or 0) > 1e10 else "no")
    for p in shown:   # which cells move against the capped (cataloged-files) 16 GB laptop
        for ev in ("PUB-orig", "MEAS-q", "INH-q"):
            a = (tiers[p["metric"]][HOST].get(ev) or {}).get("score")
            b = (res[p["metric"]].get(ev) or {}).get("score")
            if (a is None) != (b is None) or (a is not None and abs(a - b) >= 0.5):
                changed.append((p["metric"], ev))
    cm = sorted({m for m, _ in changed}, key=lambda m: [q["metric"] for q in shown].index(m))
    nums.set("nocap.changed", ", ".join(MLABEL.get(m, m) for m in cm) or "none")
    nums.set("nocap.changed.n", len(cm))
    for ev in ("PUB-orig", "MEAS-q", "INH-q"):
        v = [res[p["metric"]].get(ev, {}).get("score") for p in gap]
        v = [x for x in v if x is not None]
        if v:
            nums.set(f"nocap.{kslug(ev).lower()}.median", float(np.median(v)))
            nums.set(f"nocap.{kslug(ev).lower()}.n", len(v))
    # appendix table: 16 GB laptop with and without the 10B cap, both bounds labeled
    L = [r"\begin{tabular}{@{}lrrrrrrl@{}}", r"\toprule",
         r" & \multicolumn{3}{c}{Cataloged files ($\leq$10B)} & \multicolumn{4}{c}{By fit only, any size} \\",
         r"\cmidrule(lr){2-4}\cmidrule(l){5-8}",
         r"Metric & Orig. & Meas. & Lossl. & Orig. & Meas. & Lossl. & Lossless pick \\", r"\midrule"]
    for p in shown:
        ar = p["class"] == "arena"
        tt, nn = tiers[p["metric"]][HOST], res[p["metric"]]
        cells = [fmt(tt.get(ev), ar) for ev in ("PUB-orig", "MEAS-q", "INH-q")]
        cells += [fmt(nn.get(ev), ar) for ev in ("PUB-orig", "MEAS-q", "INH-q")]
        b = nn.get("INH-q")
        pick = (esc(short(b["model"])) + f" ({(b['params'] or 0) / 1e9:.1f}B" + (", extrap." if (b["params"] or 0) > 1e10 else "")
                + ")") if b else "--"
        L.append(f"{MLABEL.get(p['metric'], p['metric'])} & " + " & ".join(cells) + f" & {pick} \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    (out / "tab_acl_rq1_nocap.tex").write_text("% Generated by paper-acl/analyses/rq1_frontier.py. Do not edit.\n"
                                               + "\n".join(L) + "\n")
    return res


# License tiers of derivatives. A fine-tune of a model under a community license (Llama, Gemma, Qwen research)
# must carry that license, whatever its own repository declares. Tier order A (most permissive) .. E.
TIER_ORDER = "ABCDE"
INHERIT = [   # (lowercase token in the model id or Hub base_model, base license, its tier in the atlas)
    ("llama-2", "Llama 2 Community License", "E"), ("llama2", "Llama 2 Community License", "E"),
    ("codellama", "Llama 2 Community License", "E"),
    ("llama-3", "Llama 3.x Community License", "B"), ("llama3", "Llama 3.x Community License", "B"),
    ("gemma", "Gemma Terms of Use", "B"),
    ("qwen2.5-3b", "Qwen Research License", "D"),
]
BASE_ORGS = {"meta-llama", "codellama", "google", "Qwen"}


def inherited_tier(mid, declared, base):
    """(tier, base license or None): the stricter of the declared tier and the base family's tier."""
    if mid.split("/")[0] in BASE_ORGS or not declared:
        return declared, None
    hay = " ".join([mid.lower()] + [str(b).lower() for b in (base if isinstance(base, list) else [base] if base else [])])
    for tok, lic, t in INHERIT:
        if tok in hay and TIER_ORDER.index(t) > TIER_ORDER.index(declared):
            return t, lic
    return declared, None


def license_check(atlas, subs, shown, gap, files, meas, views, nums):
    """How many scored points and frontier cells the inheritance rule changes, against the declared tiers."""
    pools = {p["metric"]: p for p in shown}
    pts = [x for p in shown for x in p["pts"]]
    ch = [x for x in pts if x["lic_inherited"] != x["lic_declared"]]
    flip = [x for x in ch if (x["lic_declared"] in COMMERCIAL) != (x["lic_inherited"] in COMMERCIAL)]
    nums.set("lic.rule", "a derivative takes the stricter of its declared tier and its base model's tier")
    nums.set("lic.changed.models", len({x["model"] for x in ch}))
    nums.set("lic.changed.points", len(ch))
    nums.set("lic.flipped.models", len({x["model"] for x in flip}))
    nums.set("lic.flipped.points", len(flip))
    nums.set("lic.flipped.names", ", ".join(sorted({short(x["model"]) for x in flip})[:6]) or "none")
    for x in ch:
        if "Configurable-Llama" in x["model"]:
            nums.set("lic.configurable.declared", x["lic_declared"]); nums.set("lic.configurable.inherited", x["lic_inherited"])
    # recompute the commercial and commercial+16 GB cells with declared tiers and compare
    cells = moved = 0
    names = set()
    for p in shown:
        v = views[p["metric"]]
        dec = [dict(x, lic=x["lic_declared"]) for x in p["pts"]]
        com = [x for x in dec if x["lic"] in COMMERCIAL]
        cref = max((score(p, x["y"], p["ref"]) for x in com if score(p, x["y"], p["ref"]) is not None), default=None)
        pairs = [((v.get("commercial") or {}).get("score"), cref)]
        for ev in ("PUB-orig", "INH-q", "MEAS-q"):
            best = None
            for x in com:
                fs = files.get(x["model"], [])
                sc_ = model_scores(x, files, meas, p["metric"], lambda f, fs=fs: file_ok_tier(f, HOST, fs))
                if ev in sc_:
                    s_ = score(p, sc_[ev], p["ref"])
                    best = s_ if best is None else max(best, s_)
            pairs.append((((v.get(f"both.{HOST}") or {}).get(ev) or {}).get("score"), best))
        for a, b in pairs:
            if a is None and b is None:
                continue
            cells += 1
            if (a is None) != (b is None) or abs(a - b) >= 0.5:
                moved += 1
                names.add(MLABEL.get(p["metric"], p["metric"]))
    nums.set("lic.cells", cells)
    nums.set("lic.cells.moved", moved)
    nums.set("lic.cells.moved.names", ", ".join(sorted(names)) or "none")


# --------------------------------------------------------------------------- round-4 checks

def round4(atlas, subs, shown, gap, files, meas, caps, tiers, views, nums, out):
    """Measured-value provenance, license cost per tier, scored-model funnel, audit/memory-check scope, and a
    parametric split-half winner's-curse check."""
    import glob
    # 1. Measured provenance: published (leaderboard) minus our Q8_0 re-run on the same models, IFEval
    rows = list(csv.DictReader(open(ROOT / "docs/reports/ifeval_recheck_run47686575302.csv")))
    lb = [r for r in rows if r["source"] == "leaderboard" and r["published"] and r["measured"]]
    d = [100 * (float(r["published"]) - float(r["measured"])) for r in lb]
    nums.set("measprov.ifeval.n", len(d))
    nums.set("measprov.ifeval.diff.mean", float(np.mean(d)), "{:+.1f}")
    md = float(np.median(d))
    nums.set("measprov.ifeval.diff.median", 0.0 if abs(md) < 0.05 else md, "{:+.1f}")
    nums.set("measprov.ifeval.diff.mad", float(np.median(np.abs(np.array(d) - np.median(d)))), "{:.1f}")
    nums.set("measprov.ifeval.pubhigher", sum(1 for x in d if x > 0))
    nums.set("measprov.ifeval.ourshigher", sum(1 for x in d if x < 0))
    nums.set("measprov.ifeval.agg", "mean of prompt-level and instruction-level strict accuracy")
    nums.set("measprov.ifeval.ourtemplate", "on" if all(r["chat_template"] == "on" for r in rows) else "mixed")
    # aggregate used by every PUBLISHED IFEval row that can enter a cell (self-reports excluded)
    agg = Counter()
    tmpl = Counter()
    for r in F.originals(atlas["records"]):
        v = (r.get("raw_scores") or {}).get("ifeval") or {}
        st = v.get("settings") or ""
        if v.get("value") is None or v.get("evidence_level") != "PUBLISHED" or st.lower().startswith("self-reported"):
            continue
        agg["oll" if st.startswith("Open LLM Leaderboard v2") else "other"] += 1
        tmpl["on" if "chat template on" in st else "off"] += 1
    nums.set("measprov.ifeval.pub.n", sum(agg.values()))
    nums.set("measprov.ifeval.pub.oll", agg["oll"])
    nums.set("measprov.ifeval.pub.same", "yes" if agg["other"] == 0 else "no")
    nums.set("measprov.ifeval.pub.tmplon", tmpl["on"]); nums.set("measprov.ifeval.pub.tmploff", tmpl["off"])
    # 2. phone tier: why its cells are empty
    import longctx as LC
    import yaml
    pipe = yaml.safe_load((ROOT / "config/pipeline.yaml").read_text())
    us = {t: u for t, _, u in LC.tiers(ROOT)}
    nums.set("phone.usable", us.get("phone_8g"), "{:.1f}")
    nums.set("phone.formats", ", ".join(pipe["format_support"]["mobile"]).upper())
    # funnel of scored models per metric: coverage (edge records) -> chat-scored edge -> <=10B pool -> fits 16 GB
    pools = {p["metric"]: p for p in shown}
    L = [r"\begin{tabular}{@{}lrrrrr@{}}", r"\toprule",
         r"Metric & Edge, scored & of which base & Frontier pool, edge & Pool $\leq$10B & Fits 16 GB \\", r"\midrule"]
    for p in shown:
        m = p["metric"]
        grp_text = p["sub"].startswith("text.")
        cov = base = 0
        for r in F.originals(atlas["records"]):
            if r.get("hand_resolved") or r.get("role") != "edge":
                continue
            if grp_text and r.get("area") != "text" or (not grp_text and r.get("sub_area") != p["sub"]):
                continue
            v = (r.get("raw_scores") or {}).get(m) or {}
            if v.get("value") is None or v.get("evidence_level") not in ("MEASURED", "PUBLISHED") \
                    or (v.get("settings") or "").lower().startswith("self-reported"):
                continue
            cov += 1
            ns = (r.get("norm_score") or {}).get(r.get("sub_area")) or {}
            base += "base_check" in (ns.get("method") or "")
        pe = sum(1 for x in p["pts"] if x["role"] == "edge")
        p10 = sum(1 for x in p["pts"] if (x["params"] or 1e15) <= 1e10)
        fit = p.get("cand", ("--",))[0]
        k = kslug(m)
        for nm, v in (("cov", cov), ("base", base), ("pooledge", pe), ("pool10b", p10), ("fit16", fit)):
            nums.set(f"funnel.{k}.{nm}", v)
        L.append(f"{MLABEL.get(m, m)} & {cov} & {base} & {pe} & {p10} & {fit} \\\\")
    L += [r"\midrule", r"\multicolumn{6}{@{}p{0.95\linewidth}@{}}{\footnotesize Edge, scored: edge models with a "
          r"published or measured score (coverage table). Base checkpoints are counted there but never enter a frontier. "
          r"The frontier pool adds hand-resolved leaderboard rows and models of 9.8--10B that the catalog lists as "
          r"reference models; Fits 16 GB is the $n$ of the frontier table.} \\", r"\bottomrule", r"\end{tabular}"]
    (out / "tab_acl_rq1_funnel.tex").write_text("% Generated by paper-acl/analyses/rq1_frontier.py. Do not edit.\n"
                                                + "\n".join(L) + "\n")
    # 3. license cost per tier (memory view minus memory+commercial view), both bounds, over the gap metrics
    for t, _ in TIERS_ALL:
        tn = t.replace("_", "")
        for ev in ("PUB-orig", "INH-q"):
            dd = []
            for p in gap:
                a = ((views[p["metric"]].get(f"memory.{t}") or {}).get(ev) or {}).get("score")
                b = ((views[p["metric"]].get(f"both.{t}") or {}).get(ev) or {}).get("score")
                if a is not None:
                    dd.append((p["metric"], a - b if b is not None else None))
            vals = [x for _, x in dd if x is not None]
            e = kslug(ev).lower()
            if vals:
                nums.set(f"licensecost.{tn}.{e}.median", float(np.median(vals)), "{:.1f}")
                nums.set(f"licensecost.{tn}.{e}.max", max(vals), "{:.1f}")
                mx = max(dd, key=lambda z: -1 if z[1] is None else z[1])
                nums.set(f"licensecost.{tn}.{e}.maxmetric", MLABEL.get(mx[0], mx[0]))
                nums.set(f"licensecost.{tn}.{e}.changed", sum(1 for x in vals if x >= 0.5))
                nums.set(f"licensecost.{tn}.{e}.n", len(vals))
            nums.set(f"licensecost.{tn}.{e}.nocomm", sum(1 for _, x in dd if x is None))
    # 5. scope of the memory check and of the two audits
    mrows = []
    for f in sorted(glob.glob(str(ROOT / "docs/reports/memcheck_run*.csv"))):
        mrows = list(csv.DictReader(open(f)))   # the last run, as paper/figures.memcheck_data
    ok = [r for r in mrows if r.get("peak_rss_gb") and r.get("exit") in ("0", 0)]
    nums.set("scope.mem.n", len(ok)); nums.set("scope.mem.nall", len(mrows))
    nums.set("scope.mem.backend", "llama.cpp llama-bench, CPU only, no mmap, 4,096-token context")
    nums.set("scope.mem.hardware", "GitHub-hosted ubuntu-24.04 x64 runners (4 vCPU, 16 GB)")
    cpus = Counter(r["cpu"] for r in ok)
    nums.set("scope.mem.cpus", len(cpus))
    nums.set("scope.mem.format", "GGUF text models only")
    nums.set("scope.mem.quants", ", ".join(q for q, _ in Counter(r["quant"] for r in ok).most_common()).replace("_", "\\_"))
    mp = list(csv.DictReader(open(ROOT / "curated/audit/match_precision.csv")))
    lang = {"ifeval", "gpqa_diamond", "lmarena_text", "mteb_mean", "livecodebench", "swebench_verified",
            "bigcodebench_complete", "ruler_128k", "longbench_v2", "rerank_ndcg10"}
    ml = [r for r in mp if r["metric"] in lang]
    nums.set("scope.match.n", len(mp)); nums.set("scope.match.lang", len(ml))
    cm = Counter(r["metric"] for r in ml)
    nums.set("scope.match.langmetrics", ", ".join(f"{MLABEL.get(k, k)} {v}" for k, v in cm.most_common()))
    nums.set("scope.match.gapcovered", ", ".join(MLABEL.get(p["metric"], p["metric"]) for p in gap if cm.get(p["metric"])))
    nums.set("scope.match.gapuncovered", ", ".join(MLABEL.get(p["metric"], p["metric"]) for p in gap if not cm.get(p["metric"])))
    lc = list(csv.DictReader(open(ROOT / "curated/audit/license_second_coding.csv")))
    nums.set("scope.kappa.n", len(lc))
    ca = Counter(r["area"] for r in lc)
    nums.set("scope.kappa.areas", ", ".join(f"{k} {v}" for k, v in sorted(ca.items())))
    nums.set("scope.kappa.text", ca.get("text", 0) + ca.get("retrieval", 0))
    # 6. winner's curse, parametric split-half: draw two independent halves of the items for every candidate, pick
    # the best on half A, score it on half B; optimism = A minus B, in points of the reference, on the 16 GB laptop
    rng = np.random.default_rng(1)
    for p in gap:
        N = N_ITEMS.get(p["metric"])
        if not N:
            continue
        el = []
        for x in p["pts"]:
            fs = (CTX_FILES.get(p["metric"]) or files).get(x["model"], [])
            if "INH-q" in model_scores(x, files, meas, p["metric"], lambda f, fs=fs: file_ok_tier(f, HOST, fs)):
                el.append(x["y"] / 100)
        if len(el) < 2:
            nums.set(f"wc.{kslug(p['metric'])}.n", len(el))
            continue
        h = N // 2
        ys = np.clip(np.array(el), 0, 1)
        A = rng.binomial(h, np.tile(ys, (4000, 1))) / h
        B = rng.binomial(h, np.tile(ys, (4000, 1))) / h
        w = A.argmax(axis=1)
        opt = 100 * (A[np.arange(len(w)), w] - B[np.arange(len(w)), w]) / (p["ref"]["y"] / 100)
        same = float(np.mean(ys[w] >= ys.max() - 1e-12))
        k = kslug(p["metric"])
        nums.set(f"wc.{k}.n", len(el))
        nums.set(f"wc.{k}.optimism", float(np.mean(opt)), "{:.1f}")
        nums.set(f"wc.{k}.optimism.hi", float(np.percentile(opt, 97.5)), "{:.1f}")
        nums.set(f"wc.{k}.sametop", 100 * same)


# --------------------------------------------------------------------------- LinkedIn questions (existing data)

def kvcount(atlas, nums):
    """Edge language models (text, role=edge) that fit each tier at 32k / 128k tokens with a 16-bit vs an 8-bit KV
    cache: paper/longctx.py's fit rule (native window >= context, >= 3.5-bit files) with the 10% memory reserve."""
    import longctx as LC
    models, oh, tl, _, _, _ = LC.compute(atlas, ROOT)
    pipe_, _ = LC._cfg(ROOT)
    tl_res = [(t, c_, 0.9 * u) for t, c_, u in tl]   # the one fit rule: 10% memory reserve
    Fs = {(c, kb): LC.fits(models, oh, tl_res, pipe_, c, kb) for c in (4096, 32768, 131072) for kb in (2, 1)}
    nums.set("kvcount.models", len(models), "{:,}")
    for c, lab in ((4096, "4k"), (32768, "32k"), (131072, "128k")):
        for kb, name in ((2, "kv16"), (1, "kv8")):
            nums.set(f"kvcount.{lab}.{name}", len(Fs[(c, kb)][HOST]), "{:,}")
            for t, _, _ in tl:
                nums.set(f"kvcount.{t.replace('_', '')}.{lab}.{name}", len(Fs[(c, kb)][t]), "{:,}")
        nums.set(f"kvcount.{lab}.gain", len(Fs[(c, 1)][HOST]) - len(Fs[(c, 2)][HOST]), "{:,}")
    L = [r"\begin{tabular}{@{}lrrrrr@{}}", r"\toprule",
         r" & 4k & \multicolumn{2}{c}{32k} & \multicolumn{2}{c}{128k} \\",
         r"\cmidrule(lr){3-4}\cmidrule(l){5-6}", r"Tier & 16-bit & 16-bit & 8-bit & 16-bit & 8-bit \\", r"\midrule"]
    lab_t = dict(TIERS_ALL)
    for t, _, _ in tl:
        v = [len(Fs[(4096, 2)][t]), len(Fs[(32768, 2)][t]), len(Fs[(32768, 1)][t]), len(Fs[(131072, 2)][t]),
             len(Fs[(131072, 1)][t])]
        L.append(f"{lab_t.get(t, esc(t))} & " + " & ".join(f"{x:,}" for x in v) + r" \\")
    L += [r"\bottomrule", r"\end{tabular}"]
    (OUT / "tab_acl_rq1_kvcount.tex").write_text("% Generated by paper-acl/analyses/rq1_frontier.py. Do not edit.\n"
                                                 + "\n".join(L) + "\n")
    return {(c, kb): {t: len(v) for t, v in Fs[(c, kb)].items()} for (c, kb) in Fs}


# Active parameters of MoE models whose records lack params_active (model cards; checked 2026-12-14).
MOE_ACTIVE = {
    "openai/gpt-oss-20b": 3.6e9, "unsloth/gpt-oss-20b-BF16": 3.6e9, "allenai/OLMoE-1B-7B": 1.3e9,
    "deepseek-ai/DeepSeek-V2-Lite": 2.4e9, "deepseek-ai/deepseek-moe-16b": 2.8e9, "microsoft/Phi-3.5-MoE": 6.6e9,
    "microsoft/Phi-mini-MoE": 2.4e9, "microsoft/Phi-tiny-MoE": 1.1e9, "Mixtral-8x7B": 12.9e9, "-a400m": 0.4e9,
    "-a800m": 0.8e9, "-a600m": 0.6e9, "ibm-research/PowerMoE-3b": 0.8e9,
}


def active_params(r):
    pt, pa = F.model_params(r), r.get("params_active")
    if not pt:
        return None
    if pa and pa < 0.9 * pt:
        return pa
    m = re.search(r"-A(\d+(?:\.\d+)?)B(?![a-z])", r["model_id"])
    if m and float(m.group(1)) * 1e9 < 0.9 * pt:
        return float(m.group(1)) * 1e9
    for k, v in MOE_ACTIVE.items():
        if k.lower() in r["model_id"].lower() and v < 0.9 * pt:
            return v
    return None


def offload(atlas, subs, shown, files, meas, tiers, nums, out):
    """PREDICTED, unmeasured fit variant for mixture-of-experts models: llama.cpp keeps the expert weights memory-
    mapped on SSD and only the active parameters resident. Resident need = file size x active/total + 0.5 GB runtime
    + KV(4k); GGUF files of >= 3.5 bits only (expert offload needs llama.cpp). MoE models above 10B carry no quantized
    files in the atlas, so their Q4_K_M/Q8_0 sizes are extrapolated as in the no-cap variant. Speed under offload is
    not modelled."""
    import longctx as LC
    tl = LC.tiers(ROOT)
    pools = metric_pools(atlas, subs)
    sf = synth_files(files, pools)
    act = {}
    for r in F.originals(atlas["records"]):
        if r.get("area") == "text":
            a = active_params(r)
            if a:
                act[r["model_id"]] = (a, F.model_params(r), r.get("role"))
    nums.set("offload.moe", len(act))
    nums.set("offload.moe.edge", sum(1 for v in act.values() if v[2] == "edge"))

    def res_need(f, frac):
        return f["disk"] * frac + 0.5 + max(0.0, (f["mem"] or 0) - (f["disk"] or 0) - 0.5)

    def ok_off(mid, f, t, usable):
        if mid not in act or f["fmt"] != "gguf" or f["disk"] is None or f["mem"] is None:
            return False
        if not f["orig"] and f["bits"] < MIN_BITS:
            return False
        return res_need(f, act[mid][0] / act[mid][1]) <= 0.9 * usable   # the one fit rule: 10% reserve

    host_new = []
    usable_host = dict((t, u) for t, _, u in tl)[HOST]
    for t, cls, usable in tl:
        tn = t.replace("_", "")
        base_c, off_c, off_x = set(), set(), set()
        for mid in act:
            fs = files.get(mid, [])
            if any(file_ok_tier(f, t, fs) for f in fs):
                base_c.add(mid)
            if any(ok_off(mid, f, t, usable) for f in fs):
                off_c.add(mid)
            if any(ok_off(mid, f, t, usable) for f in sf.get(mid, [])):
                off_x.add(mid)
        nums.set(f"offload.{tn}.base", len(base_c))
        nums.set(f"offload.{tn}.added", len(off_c - base_c))
        nums.set(f"offload.{tn}.added.extrap", len((off_c | off_x) - base_c))
        if t == HOST:
            host_new = sorted((off_c | off_x) - base_c)
    # PREDICTED decode-speed range for the MoE models that offload newly admits on the 16 GB laptop (never pooled
    # with measured speeds). Bytes read per token = the offloading file's size x active/total parameters.
    #   upper: every active expert is already cached in RAM -> the atlas bandwidth model (estimate_speed.py:
    #          tier bandwidth x fitted llama.cpp efficiency / bytes per token)
    #   lower: every token streams all its active weights from SSD at SSD_GBPS (no cache hits)
    # Real speed sits between the two; the expert eviction policy and routing locality decide where.
    sys.path.insert(0, str(ROOT / "pipeline"))
    import estimate_speed as ES
    SSD_GBPS = 2.0   # a typical consumer NVMe SSD, sustained reads of MB-sized expert chunks (stated assumption)
    nums.set("offload.speed.ssdgbps", SSD_GBPS, "{:.1f}")
    rows = []
    for mid in host_new:
        fq = [f for f in files.get(mid, []) + [f for f in sf.get(mid, []) if f.get("synth")]
              if ok_off(mid, f, HOST, usable_host)]
        if not fq:
            continue
        f = min(fq, key=lambda f: abs(f["bits"] - 4.9))   # the 4-bit (Q4_K_M-class) file where there is one
        frac = act[mid][0] / act[mid][1]
        gb = f["disk"] * frac
        up = ES.estimate(gb, HOST, quant=f["qt"] or "")
        rows.append(dict(model=mid, qt=f["qt"], synth=bool(f.get("synth")), active=act[mid][0] / 1e9,
                         total=act[mid][1] / 1e9, disk=f["disk"], gbtok=gb, lo=SSD_GBPS / gb,
                         hi=up["value"] if up else None))
    rows.sort(key=lambda r: -r["total"])
    nums.set("offload.speed.n", len(rows))
    if rows:
        nums.set("offload.speed.bw", ES.yaml.safe_load(open(ES.TIERS)) and next(
            t for t in ES.yaml.safe_load(open(ES.TIERS))["tiers"] if t["id"] == HOST)["bandwidth_gbps"]["value"], "{:.1f}")
        nums.set("offload.speed.eff", ES.efficiency_for("llama_cpp_cpu", "Q4_K_M"), "{:.2f}")
        los, his = [r["lo"] for r in rows], [r["hi"] for r in rows if r["hi"]]
        nums.set("offload.speed.lo.min", min(los), "{:.1f}"); nums.set("offload.speed.lo.max", max(los), "{:.1f}")
        nums.set("offload.speed.hi.min", min(his), "{:.0f}"); nums.set("offload.speed.hi.max", max(his), "{:.0f}")
        nums.set("offload.speed.ratio", float(np.median([r["hi"] / r["lo"] for r in rows if r["hi"]])), "{:.0f}")
        for r in rows:
            k = kslug(short(r["model"])).lower()
            nums.set(f"offload.speed.{k}.lo", r["lo"], "{:.1f}")
            if r["hi"]:
                nums.set(f"offload.speed.{k}.hi", r["hi"], "{:.0f}")
            nums.set(f"offload.speed.{k}.gbtok", r["gbtok"], "{:.2f}")
    L = [r"\begin{tabular}{@{}lrrlrrr@{}}", r"\toprule",
         r" & \multicolumn{2}{c}{Params (B)} & & & \multicolumn{2}{c}{Decode tok/s (PREDICTED)} \\",
         r"\cmidrule(lr){2-3}\cmidrule(l){6-7}",
         r"Model (16 GB laptop, offload) & Total & Active & File & GB/token & SSD-bound & RAM-cached \\", r"\midrule"]
    for r in rows:
        L.append(f"{esc(short(r['model']))} & {r['total']:.0f} & {r['active']:.1f} & {esc(r['qt'] or '--')}"
                 f"{'$^\\dagger$' if r['synth'] else ''} & {r['gbtok']:.2f} & {r['lo']:.1f} & "
                 f"{(str(round(r['hi'])) if r['hi'] else '--')} \\\\")
    L += [r"\midrule", r"\multicolumn{7}{@{}p{0.95\linewidth}@{}}{\footnotesize PREDICTED, unmeasured, never pooled "
          r"with measured speeds. GB/token = file size $\times$ active/total parameters. SSD-bound: every token streams "
          rf"its active weights from an SSD at {SSD_GBPS:g}\,GB/s (no cache hits). RAM-cached: all active experts stay "
          r"in RAM, catalog bandwidth model (tier bandwidth $\times$ fitted llama.cpp efficiency / GB per token). The "
          r"expert eviction policy and routing locality decide where real speed falls. $^\dagger$ file size "
          r"extrapolated.} \\", r"\bottomrule", r"\end{tabular}"]
    (out / "tab_acl_rq1_offload_speed.tex").write_text("% Generated by paper-acl/analyses/rq1_frontier.py. Do not "
                                                       "edit.\n" + "\n".join(L) + "\n")
    # 16 GB frontier with offload (cataloged + extrapolated files), lossless bound
    usable = dict((t, u) for t, _, u in tl)[HOST]
    changed = []
    L = [r"\begin{tabular}{@{}lrrl@{}}", r"\toprule", r"Metric & Lossless & With offload & Pick under offload \\",
         r"\midrule"]
    for p in shown:
        ar = p["class"] == "arena"
        base = tiers[p["metric"]][HOST].get("INH-q")
        best = base
        for x in p["pts"]:
            if x["model"] not in act:
                continue
            fs = (CTX_FILES.get(p["metric"]) or {}).get(x["model"]) if p["metric"] in LC_CTX else None
            if p["metric"] in LC_CTX:
                continue   # 128k-token tasks: the cache, not the experts, binds; not modelled here
            if any(ok_off(x["model"], f, HOST, usable) for f in sf.get(x["model"], [])):
                sc = score(p, x["y"], p["ref"])
                if sc is not None and (best is None or sc > best["score"] + 1e-9):
                    best = dict(score=sc, model=x["model"], params=x["params"])
        k = kslug(p["metric"])
        if best:
            nums.set(f"offload.{k}.inhq", best["score"] / (2 if ar else 1))
            nums.set(f"offload.{k}.inhq.model", short(best["model"]))
            if best is not base:
                fq = [f for f in sf.get(best["model"], []) if ok_off(best["model"], f, HOST, usable)]
                f0 = min(fq, key=lambda f: f["disk"])
                nums.set(f"offload.{k}.disk", f0["disk"], "{:.0f}")
                nums.set(f"offload.{k}.resident", res_need(f0, act[best["model"]][0] / act[best["model"]][1]), "{:.1f}")
                nums.set(f"offload.{k}.active", act[best["model"]][0] / 1e9, "{:.1f}")
                nums.set(f"offload.{k}.total", act[best["model"]][1] / 1e9, "{:.0f}")
        if best is not base:
            changed.append(p["metric"])
        L.append(f"{MLABEL.get(p['metric'], p['metric'])} & {fmt(base, ar)} & {fmt(best, ar)} & "
                 f"{esc(short(best['model'])) + (' (MoE, offload)' if best is not base else '') if best else '--'} \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    (out / "tab_acl_rq1_offload.tex").write_text("% Generated by paper-acl/analyses/rq1_frontier.py. Do not edit.\n"
                                                 + "\n".join(L) + "\n")
    nums.set("offload.changed", ", ".join(MLABEL.get(m, m) for m in changed) or "none")
    nums.set("offload.changed.n", len(changed))


# --------------------------------------------------------------------------- outside-review checks (r5e)

def kendall_tau(a, b):
    n = len(a); c = d = 0
    for i in range(n):
        for j in range(i + 1, n):
            s_ = np.sign(a[i] - a[j]) * np.sign(b[i] - b[j])
            c += s_ > 0; d += s_ < 0
    return (c - d) / max(1, n * (n - 1) / 2)


def spearman_r(a, b):
    ra, rb = np.argsort(np.argsort(a)), np.argsort(np.argsort(b))
    return float(np.corrcoef(ra, rb)[0, 1])


def harness_check(nums, out):
    """Does our harness order models like the published scores? IFEval Q8_0 re-runs (run 47686575302, llama.cpp
    b13035; no same-build re-run exists yet) against the Open LLM Leaderboard v2 value of the same model."""
    import yaml
    rows = list(csv.DictReader(open(ROOT / "docs/reports/ifeval_recheck_run47686575302.csv")))
    lb = [r for r in rows if r["source"] == "leaderboard" and r["published"] and r["measured"]]
    pub = np.array([float(r["published"]) for r in lb]); ours = np.array([float(r["measured"]) for r in lb])
    n = len(lb)
    tau, rho = kendall_tau(pub, ours), spearman_r(pub, ours)
    rng = np.random.default_rng(3)
    bt, br = [], []
    for _ in range(2000):
        ix = rng.integers(0, n, n)
        if len(set(ix)) < 3:
            continue
        bt.append(kendall_tau(pub[ix], ours[ix])); br.append(spearman_r(pub[ix], ours[ix]))
    nums.set("harness.ifeval.n", n)
    nums.set("harness.ifeval.run", "47686575302 (llama.cpp b13035, Q8\\_0); no same-build re-run yet")
    nums.set("harness.ifeval.tau", tau, "{:.2f}")
    nums.set("harness.ifeval.tau.lo", float(np.percentile(bt, 2.5)), "{:.2f}")
    nums.set("harness.ifeval.tau.hi", float(np.percentile(bt, 97.5)), "{:.2f}")
    nums.set("harness.ifeval.rho", rho, "{:.2f}")
    nums.set("harness.ifeval.rho.lo", float(np.percentile(br, 2.5)), "{:.2f}")
    nums.set("harness.ifeval.rho.hi", float(np.percentile(br, 97.5)), "{:.2f}")
    top = np.argsort(-pub)[:5]
    disc = sum(1 for i in range(5) for j in range(i + 1, 5)
               if np.sign(pub[top[i]] - pub[top[j]]) * np.sign(ours[top[i]] - ours[top[j]]) < 0)
    nums.set("harness.ifeval.top5.swaps", disc)
    nums.set("harness.ifeval.top5.pairs", 10)
    nums.set("harness.ifeval.top5.kept", len(set(top) & set(np.argsort(-ours)[:5])))
    # failure to run: models listed for the re-run that produced no score
    # the plan is frozen at the run's commit: models.yaml keeps growing (runner anchors, later runs), and a model
    # added after this run was never tried by it
    done = {r["model_id"] for r in rows if r["measured"]}
    tried = [l_.strip() for l_ in open(ROOT / "docs/reports/ifeval_recheck_run47686575302_plan.txt")
             if l_.strip() and not l_.startswith("#")]
    fail = [m for m in tried if m not in done]
    nums.set("harness.ifeval.tried", len(tried)); nums.set("harness.ifeval.failed", len(fail))
    nums.set("harness.ifeval.failrate", 100 * len(fail) / max(1, len(tried)), "{:.0f}")
    nums.set("harness.ifeval.failed.names", ", ".join(short(m) for m in fail) or "none")
    # GPQA: our Q4_K_M forced-mode runs cover one model, too few for a rank statistic
    g = set()
    for f in (ROOT / "docs/reports").glob("gpqa_run*.csv"):
        for r in csv.DictReader(open(f)):
            if r.get("mode") == "forced" and r.get("n") and int(r["n"]) >= 150:
                g.add(r["model_id"])
    nums.set("harness.gpqa.n", len(g))
    nums.set("harness.gpqa.ranked", "no" if len(g) < 5 else "yes")
    return dict(pub=pub, ours=ours, names=[short(r["model_id"]) for r in lb])


def memerr(atlas, files, nums, out):
    """Observed peak memory minus the atlas estimate on the memory-check sample (last run, as paper/figures.py), what
    goes with larger errors, and how many tier-boundary files flip if the 90th-percentile error is added."""
    import glob
    import longctx as LC
    rows = []
    for f in sorted(glob.glob(str(ROOT / "docs/reports/memcheck_run*.csv"))):
        rows = list(csv.DictReader(open(f)))
    ok = [r for r in rows if r.get("peak_rss_gb") and r.get("exit") in ("0", 0)]
    err = np.array([float(r["peak_rss_gb"]) - float(r["predicted_gb"]) for r in ok])
    disk = np.array([float(r["disk_gb"]) for r in ok])
    kv = np.array([float(r["predicted_gb"]) - float(r["disk_gb"]) - 0.5 for r in ok])
    nums.set("memerr.n", len(ok))
    nums.set("memerr.median", float(np.median(err)), "{:+.2f}")
    nums.set("memerr.p90", float(np.percentile(err, 90)), "{:+.2f}")
    nums.set("memerr.max", float(err.max()), "{:+.2f}")
    nums.set("memerr.min", float(err.min()), "{:+.2f}")
    nums.set("memerr.under.n", int((err > 0).sum()))
    nums.set("memerr.under.pct", 100 * float((err > 0).mean()), "{:.0f}")
    rel = err / np.array([float(r["predicted_gb"]) for r in ok])
    nums.set("memerr.rel.median", 100 * float(np.median(rel)), "{:+.0f}")
    # what goes with the error: file size, KV share (architecture proxy), low-bit quant, MoE
    nums.set("memerr.rho.disk", spearman_r(disk, err), "{:+.2f}")
    nums.set("memerr.rho.kv", spearman_r(kv, err), "{:+.2f}")
    big = disk >= 2.0
    nums.set("memerr.big.n", int(big.sum()))
    nums.set("memerr.big.median", float(np.median(err[big])), "{:+.2f}")
    nums.set("memerr.small.median", float(np.median(err[~big])), "{:+.2f}")
    lowbit = np.array([(r["quant"] or "").upper().startswith(("IQ1", "IQ2", "Q2")) for r in ok])
    nums.set("memerr.lowbit.n", int(lowbit.sum()))
    if lowbit.any():
        nums.set("memerr.lowbit.median", float(np.median(err[lowbit])), "{:+.2f}")
    recs = {r["model_id"]: r for r in F.originals(atlas["records"])}
    moe = np.array([bool(recs.get(r["model_id"]) and active_params(recs[r["model_id"]])) for r in ok])
    nums.set("memerr.moe.n", int(moe.sum()))
    nums.set("memerr.ctx", "4,096 tokens for every file (context not varied)")
    nums.set("memerr.vocab", "not recorded in the catalog")
    # flips: text GGUF files whose fit changes from fits/tight to no when the p90 error is added
    p90 = float(np.percentile(err, 90))
    tl = LC.tiers(ROOT)
    flips, host_flips, n_files, feas = 0, 0, 0, 0
    for mid, fs in files.items():
        for f in fs:
            if f["fmt"] != "gguf" or f["area"] != "text" or f["mem"] is None or (not f["orig"] and f["bits"] < MIN_BITS):
                continue
            n_files += 1
            for t, cls, usable in tl:
                feas += f["fit"].get(t) in NORESERVE   # OOM check: against the full usable memory
                if f["fit"].get(t) in NORESERVE and f["mem"] <= usable < f["mem"] + p90:
                    flips += 1
                    host_flips += t == HOST
    nums.set("memerr.flip.files", n_files, "{:,}")
    nums.set("memerr.flip.cells", flips, "{:,}")
    nums.set("memerr.flip.feasible", feas, "{:,}")
    nums.set("memerr.flip.pct", 100 * flips / max(1, feas), "{:.0f}")
    nums.set("memerr.flip.host", host_flips, "{:,}")
    nums.set("memerr.flip.host.of", sum(1 for fs in files.values() for f in fs if f["fmt"] == "gguf" and f["area"] == "text"
                                        and f["fit"].get(HOST) in NORESERVE and (f["orig"] or f["bits"] >= MIN_BITS)), "{:,}")
    # small table
    L = [r"\begin{tabular}{@{}lrrrr@{}}", r"\toprule", r"Files & $n$ & Median & p90 & Max \\", r"\midrule"]
    for lab, m in (("All", np.ones(len(ok), bool)), (r"File $\geq$2 GB", big), (r"File $<$2 GB", ~big),
                   ("IQ1/IQ2/Q2 quant", lowbit)):
        if m.any():
            e = err[m]
            L.append(f"{lab} & {int(m.sum())} & {np.median(e):+.2f} & {np.percentile(e, 90):+.2f} & {e.max():+.2f} \\\\")
    L += [r"\midrule", r"\multicolumn{5}{@{}p{0.95\linewidth}@{}}{\footnotesize Observed peak resident memory minus the "
          r"catalog estimate (GB), llama-bench on CPU, 4,096-token context. Positive = the estimate is too low.} \\",
          r"\bottomrule", r"\end{tabular}"]
    (out / "tab_acl_rq1_memerr.tex").write_text("% Generated by paper-acl/analyses/rq1_frontier.py. Do not edit.\n"
                                                + "\n".join(L) + "\n")
    return dict(err=err, disk=disk, lowbit=lowbit)


def eligible(shown, files, meas, caps, nums):
    """Eligible scored models per (tier, metric) cell and per size-cap cell, by bound."""
    import longctx as LC
    E = {}
    for p in shown:
        k = kslug(p["metric"])
        for t, _, _ in LC.tiers(ROOT):
            no = nl = 0
            for x in p["pts"]:
                fs = (CTX_FILES.get(p["metric"]) or files).get(x["model"], [])
                sc_ = model_scores(x, files, meas, p["metric"], lambda f, fs=fs, t=t: file_ok_tier(f, t, fs))
                no += "PUB-orig" in sc_; nl += "INH-q" in sc_
            tn = t.replace("_", "")
            nums.set(f"elig.{tn}.{k}.orig", no); nums.set(f"elig.{tn}.{k}.lossless", nl)
            E[(t, p["metric"])] = (no, nl)
        for c in CAPS:
            nc = sum(1 for x in p["pts"] if x["params"] and x["params"] <= c and not (x["hand"] and not files.get(x["model"])))
            nums.set(f"elig.cap{c / 1e9:g}b.{k}", nc)
            E[(f"cap{c / 1e9:g}b", p["metric"])] = nc
    return E


# --------------------------------------------------------------------------- round-2 checks

N_ITEMS = {"ifeval": 541, "gpqa_diamond": 198, "bigcodebench_complete": 1140, "longbench_v2": 503}


# Organizations that pretrain and release their own checkpoints (hand list, checked against the snapshot's
# candidate pools on 2026-12-14). Many community fine-tunes carry no Hub base_model, so the base_model rule
# alone counts them as official; the org list closes that hole.
DEVELOPERS = {
    "Qwen", "ibm-granite", "google", "microsoft", "meta-llama", "codellama", "deepseek-ai", "allenai", "mistralai",
    "01-ai", "HuggingFaceTB", "nvidia", "internlm", "tiiuae", "LGAI-EXAONE", "stabilityai", "CohereLabs",
    "CohereForAI", "zai-org", "THUDM", "BSC-LT", "Snowflake", "jinaai", "BAAI", "intfloat", "Alibaba-NLP",
    "mixedbread-ai", "nomic-ai", "sentence-transformers", "cross-encoder", "MongoDB", "infly", "TinyLlama", "Deci",
    "ai-forever", "ai-sage", "togethercomputer", "h2oai", "openai", "apple", "LiquidAI", "baidu", "tencent",
    "moonshotai", "MiniMaxAI", "OpenGVLab", "swiss-ai", "utter-project", "EleutherAI", "bigcode", "Salesforce",
}


def official(x):
    """Released by the model's own developer: the organization is a pretraining developer (DEVELOPERS) and the
    model has no Hub base_model or one from the same organization (e.g. Qwen/Qwen2.5-7B-Instruct from
    Qwen/Qwen2.5-7B). Community fine-tunes, merges and re-uploads are not official."""
    org = x["model"].split("/")[0]
    if org not in DEVELOPERS:
        return False
    b = x.get("base")
    bs = b if isinstance(b, list) else ([b] if b else [])
    return all(str(v).split("/")[0] == org for v in bs)


def pred_detail(x, files, metric, ok):
    """The file behind a model's PREDICTED score: (file id, quant type, retention %, retention evidence) or the
    original file when it fits and beats every quantized prediction."""
    fs = (CTX_FILES.get(metric) or files).get(x["model"], [])
    best = None
    if any(f["orig"] and ok(f) for f in fs):
        best = (x["y"], "original 16-bit file", "--", 100.0, "original")
    for f in fs:
        if f["orig"] or not ok(f) or f["ret"] is None:
            continue
        v = x["y"] * min(f["ret"], 100.0) / 100
        if best is None or v > best[0] + 1e-9:
            best = (v, f["id"], f["qt"], f["ret"], (f["ret_ev"] or "").lower())
    return best


def prior_check(atlas, meas, nums):
    """Does the multiple-choice retention prior (curated/quant_retention.csv through pipeline/normalize.find_retention,
    the rule behind every PREDICTED score) predict the task-metric loss we measured? For each model with a same-harness
    Q4_K_M and Q8_0 run of a task metric: measured = Q4 / Q8 x 100; predicted = prior(Q4_K_M) / prior(Q8_0) x 100
    (prior(Q8_0) = 100 when the model's or bucket's rows are referenced to Q8_0, i.e. 7-8B models)."""
    sys.path.insert(0, str(ROOT))
    from pipeline.normalize import find_retention, load_retention_refs
    rows = [r for r in csv.DictReader(open(ROOT / "curated" / "quant_retention.csv")) if r.get("retained_pct")]
    refs = load_retention_refs()
    orig = {r["model_id"]: r for r in atlas["records"] if r.get("quant_method") == "none"}
    out = []
    for (mid, m), runs in meas.items():
        q = {r_["quant"].upper(): r_ for r_ in runs}
        if not {"Q4_K_M", "Q8_0"} <= set(q):
            continue
        o = orig.get(mid)
        if o is None or not o.get("params_total"):
            continue
        meas_r = 100 * q["Q4_K_M"]["value"] / q["Q8_0"]["value"]
        def prior(qt):
            rec = dict(model_id=mid, quant_method="gguf", quant_type=qt, params_total=o["params_total"], area="text")
            return find_retention(rows, rec)
        r4, r8 = prior("Q4_K_M"), prior("Q8_0")
        if r4 is None:
            out.append(dict(model=mid, metric=m, measured=meas_r, predicted=None, how="no prior (size bucket without rows)"))
            continue
        q8ref = refs.get((mid, "Q4_K_M")) == "Q8_0" or (not r4.get("model_id") and r4.get("size_bucket") == "4-15b")
        v8 = 100.0 if (q8ref or r8 is None) else min(float(r8["retained_pct"]), 100.0)
        pred = 100 * min(float(r4["retained_pct"]), 100.0) / v8
        se4 = (q["Q4_K_M"]["hi"] - q["Q4_K_M"]["lo"]) / 3.92
        se8 = (q["Q8_0"]["hi"] - q["Q8_0"]["lo"]) / 3.92
        noise = 0.6745 * 100 * math.sqrt(se4 ** 2 + se8 ** 2) / q["Q8_0"]["value"]   # expected |error| from item noise
        out.append(dict(model=mid, metric=m, measured=meas_r, predicted=pred, noise=noise,
                        how="same model" if r4.get("model_id") else f"bucket {r4.get('size_bucket')} median",
                        q4=q["Q4_K_M"]["value"], q8=q["Q8_0"]["value"]))
    ok = [r for r in out if r["predicted"] is not None]
    for m in sorted({r["metric"] for r in out}):
        k = kslug(m)
        rs = [r for r in ok if r["metric"] == m]
        nums.set(f"prior.{k}.n", len(rs))
        nums.set(f"prior.{k}.noprior", sum(1 for r in out if r["metric"] == m and r["predicted"] is None))
        if rs:
            err = [r["predicted"] - r["measured"] for r in rs]
            nums.set(f"prior.{k}.mae", float(np.median(np.abs(err))), "{:.1f}")
            nums.set(f"prior.{k}.bias", float(np.median(err)), "{:+.1f}")
            nums.set(f"prior.{k}.maxerr", float(max(np.abs(err))), "{:.1f}")
            nums.set(f"prior.{k}.measured.median", float(np.median([r["measured"] for r in rs])), "{:.1f}")
            nums.set(f"prior.{k}.predicted.median", float(np.median([r["predicted"] for r in rs])), "{:.1f}")
            nums.set(f"prior.{k}.within2", sum(1 for e in err if abs(e) <= 2))
            nums.set(f"prior.{k}.samemodel", sum(1 for r in rs if r["how"] == "same model"))
            nums.set(f"prior.{k}.noise", float(np.median([r["noise"] for r in rs])), "{:.1f}")
            if len(rs) >= 5:
                from figures import spearman as sp
                nums.set(f"prior.{k}.rho", float(sp([r["predicted"] for r in rs], [r["measured"] for r in rs])), "{:+.2f}")
    # GPQA under the forced-thinking protocol (sensitivity): same prior, measured Q4/Q8 ratio of the forced runs
    mf = measured_quant("forced")
    for r in ok:
        if r["metric"] != "gpqa_diamond":
            continue
        q_ = {x["quant"].upper(): x for x in mf.get((r["model"], "gpqa_diamond"), [])}
        if "Q4_K_M" in q_ and "Q8_0" in q_:
            mr = 100 * q_["Q4_K_M"]["value"] / q_["Q8_0"]["value"]
            nums.set("prior.gpqadiamond.forced.measured", mr, "{:.1f}")
            nums.set("prior.gpqadiamond.forced.err", r["predicted"] - mr, "{:+.1f}")
            nums.set("prior.gpqadiamond.forced.model", short(r["model"]))
    allerr = [r["predicted"] - r["measured"] for r in ok]
    nums.set("prior.all.n", len(ok))
    nums.set("prior.all.mae", float(np.median(np.abs(allerr))), "{:.1f}")
    nums.set("prior.all.bias", float(np.median(allerr)), "{:+.1f}")
    return out


def selection_boot(pool, elig, ref_pool, B=2000, seed=0):
    """Selection-aware 95% interval of a 'best eligible model as % of the best open model' cell: every model's
    accuracy is redrawn binomially over the benchmark's items, then the best eligible model and the reference are
    picked again. elig = list of (point, factor) where factor scales the redrawn score (retention for PREDICTED)."""
    N = N_ITEMS.get(pool["metric"])
    if not N or not elig:
        return None
    rng = np.random.default_rng(seed)
    ys = np.array([x["y"] for x in ref_pool]) / 100
    idx = {id(x): i for i, x in enumerate(ref_pool)}
    draws = rng.binomial(N, np.clip(np.tile(ys, (B, 1)), 0, 1)) / N * 100
    ref = draws.max(axis=1)
    cand = np.stack([draws[:, idx[id(x)]] * f for x, f in elig], axis=1).max(axis=1)
    r = np.clip(100 * cand / ref, 0, 100)
    return float(np.percentile(r, 2.5)), float(np.percentile(r, 97.5))


def round2(atlas, shown, gap, files, meas, caps, tiers, views, snap, nums, out, meas_front=None):
    R = {}
    host_ok = lambda fs: (lambda f: file_ok_tier(f, HOST, fs))  # noqa: E731
    # 1. predicted-cell provenance (16 GB laptop and the commercial 16 GB column)
    prov = []
    for p in shown:
        k = kslug(p["metric"])
        for col, cand in (("predq", lambda x: True), ("bothpredq", lambda x: x["lic"] in COMMERCIAL)):
            best = None
            for x in p["pts"]:
                if not cand(x) or (x["hand"] and not files.get(x["model"])):
                    continue
                fs = (CTX_FILES.get(p["metric"]) or files).get(x["model"], [])
                d = pred_detail(x, files, p["metric"], host_ok(fs))
                if d and (best is None or d[0] > best[1][0] + 1e-9):
                    best = (x, d)
            if best:
                x, d = best
                nums.set(f"cell.{k}.{col}.model", short(x["model"]))
                nums.set(f"cell.{k}.{col}.file", d[2] if d[2] != "--" else "16-bit")
                nums.set(f"cell.{k}.{col}.ret", d[3], "{:.1f}")
                nums.set(f"cell.{k}.{col}.retev", d[4])
                prov.append(dict(metric=p["metric"], col=col, model=x["model"], file=d[1], qt=d[2], ret=d[3], retev=d[4],
                                 score=score(p, d[0], p["ref"])))
        # does the lossless pick have a retention estimate?
        inh = tiers[p["metric"]][HOST].get("INH-q")
        if inh:
            fs = (CTX_FILES.get(p["metric"]) or files).get(inh["model"], [])
            has = any(not f["orig"] and f["ret"] is not None and file_ok_tier(f, HOST, fs) for f in fs)
            orig_fits = any(f["orig"] and file_ok_tier(f, HOST, fs) for f in fs)
            nums.set(f"cell.{k}.inhq.model", short(inh["model"]))
            nums.set(f"cell.{k}.inhq.hasprior", "yes" if (has or orig_fits) else "no")
    R["predicted_cells"] = prov

    # 2. validate the prior against measured task retention
    pc = prior_check(atlas, meas, nums)
    R["prior_check"] = pc
    L = [r"\begin{tabular}{@{}llrrrl@{}}", r"\toprule",
         r"Metric & Model & Measured Q4/Q8 (\%) & Predicted (\%) & Error & Prior \\", r"\midrule"]
    for r in sorted(pc, key=lambda r: (r["metric"], r["model"])):
        pr = f"{r['predicted']:.1f}" if r["predicted"] is not None else "--"
        er = f"{r['predicted'] - r['measured']:+.1f}" if r["predicted"] is not None else "--"
        L.append(f"{MLABEL.get(r['metric'], r['metric'])} & {esc(short(r['model']))} & {r['measured']:.1f} & {pr} & {er} & "
                 f"{esc(r['how'])} \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    (out / "tab_acl_rq1_priorcheck.tex").write_text("% Generated by paper-acl/analyses/rq1_frontier.py. Do not edit.\n"
                                                    + "\n".join(L) + "\n")

    # 3. candidate counts and selection-aware intervals for the main-table cells
    cells = {}
    for p in shown:
        k = kslug(p["metric"])
        ref_pool = [x for x in p["pts"]]
        defs = {}
        for c in (4e9, 10e9):
            el = [(x, 1.0) for x in p["pts"] if x["params"] and x["params"] <= c and not (x["hand"] and not files.get(x["model"]))]
            defs[f"cap{c / 1e9:g}b"] = el
        el_o, el_i, el_p = [], [], []
        for x in p["pts"]:
            fs = (CTX_FILES.get(p["metric"]) or files).get(x["model"], [])
            sc_ = model_scores(x, files, meas, p["metric"], host_ok(fs))
            if "PUB-orig" in sc_:
                el_o.append((x, 1.0))
            if "INH-q" in sc_:
                el_i.append((x, 1.0))
            if "PRED-q" in sc_:
                el_p.append((x, sc_["PRED-q"] / x["y"] if x["y"] else 1.0))
        defs.update(host_puborig=el_o, host_inhq=el_i, host_predq=el_p)
        for name, el in defs.items():
            nums.set(f"cell.{k}.{name}.n", len(el))
            ci = selection_boot(p, el, ref_pool) if p["class"] != "arena" else None
            if ci:
                nums.set(f"cell.{k}.{name}.cilo", ci[0]); nums.set(f"cell.{k}.{name}.cihi", ci[1])
            cells[f"{p['metric']}|{name}"] = dict(n=len(el), ci=ci)
        mq = tiers[p["metric"]][HOST].get("MEAS-q")
        if mq:
            run = max((r_ for r_ in (meas_front or meas).get((mq["model"], p["metric"]), [])
                       if abs(r_["value"] - mq["raw"]) < 1e-9),
                      key=lambda r_: r_["value"], default=None)
            if run:
                lo, hi = score(p, run["lo"], p["ref"]), score(p, run["hi"], p["ref"])
                nums.set(f"cell.{k}.host_measq.cilo", lo); nums.set(f"cell.{k}.host_measq.cihi", hi)
                nums.set(f"cell.{k}.host_measq.quant", run["quant"].replace("_", "\\_"))
                nums.set(f"cell.{k}.host_measq.model", short(mq["model"]))
                nums.set(f"cell.{k}.host_measq.file", esc(run["file"]))
                nums.set(f"cell.{k}.host_measq.repo", esc(run["repo"]))
                nums.set(f"cell.{k}.host_measq.raw", run["value"], "{:.1f}")
                nums.set(f"cell.{k}.host_measq.src", esc(run["src"]))
                cells[f"{p['metric']}|host_measq"] = dict(n=1, ci=(lo, hi))
        nmeas = sum(1 for x in p["pts"] for r_ in (meas_front or meas).get((x["model"], p["metric"]), []))
        nums.set(f"cell.{k}.host_measq.runs", nmeas)
    R["cells"] = cells

    # fixed metric set: gap metrics with a value in every compared column
    cols = {"cap4b": lambda p: caps[p["metric"]][4e9].get("PUB-orig"), "cap7b": lambda p: caps[p["metric"]][7e9].get("PUB-orig"),
            "cap10b": lambda p: caps[p["metric"]][10e9].get("PUB-orig"),
            "hostpuborig": lambda p: tiers[p["metric"]][HOST].get("PUB-orig"),
            "hostpredq": lambda p: tiers[p["metric"]][HOST].get("PRED-q"),
            "hostinhq": lambda p: tiers[p["metric"]][HOST].get("INH-q")}
    fixed = [p for p in gap if all(f(p) for f in cols.values())]
    nums.set("fixed.n", len(fixed))
    nums.set("fixed.names", ", ".join(MLABEL.get(p["metric"], p["metric"]) for p in fixed))
    for name, f in cols.items():
        if fixed:
            nums.set(f"fixed.{name}.median", float(np.median([f(p)["score"] for p in fixed])))
    R["fixed"] = [p["metric"] for p in fixed]
    # size curve on one fixed set from 2B up (the 1B cap has only IFEval and BigCodeBench; listed per metric)
    capcols = {f"cap{c / 1e9:g}b": (lambda p, c=c: caps[p["metric"]][c].get("PUB-orig")) for c in CAPS if c >= 2e9}
    fixed2 = [p for p in gap if all(f(p) for f in capcols.values())]
    nums.set("fixedcap.n", len(fixed2))
    nums.set("fixedcap.names", ", ".join(MLABEL.get(p["metric"], p["metric"]) for p in fixed2))
    for name, f in capcols.items():
        if fixed2:
            nums.set(f"fixedcap.{name}.median", float(np.median([f(p)["score"] for p in fixed2])))
    one = [p for p in gap if caps[p["metric"]][1e9].get("PUB-orig")]
    nums.set("cap.1b.names", ", ".join(f"{MLABEL.get(p['metric'], p['metric'])} {caps[p['metric']][1e9]['PUB-orig']['score']:.0f}"
                                        for p in one))

    # 4. stale candidate pool: official releases only; largest recent official model on the 16 GB laptop
    def host_best(p, cand, ev):
        best = None
        for x in p["pts"]:
            if not cand(x) or (x["hand"] and not files.get(x["model"])):
                continue
            fs = (CTX_FILES.get(p["metric"]) or files).get(x["model"], [])
            sc_ = model_scores(x, files, meas, p["metric"], host_ok(fs))
            if ev in sc_:
                v = score(p, sc_[ev], p["ref"])
                if best is None or v > best[0]:
                    best = (v, x)
        return best
    off = {}
    for p in shown:
        k = kslug(p["metric"])
        for ev in ("PUB-orig", "PRED-q", "INH-q"):
            b = host_best(p, official, ev)
            if b:
                nums.set(f"official.{k}.{kslug(ev).lower()}", b[0] / (2 if p["class"] == "arena" else 1))
                nums.set(f"official.{k}.{kslug(ev).lower()}.model", short(b[1]["model"]))
                off[(p["metric"], ev)] = b[0]
        nums.set(f"official.{k}.n", sum(1 for x in p["pts"] if official(x) and (x["params"] or 1e15) <= 1e10))
        nums.set(f"official.{k}.nall", sum(1 for x in p["pts"] if (x["params"] or 1e15) <= 1e10))
    for ev in ("PUB-orig", "PRED-q", "INH-q"):
        v = [off[(p["metric"], ev)] for p in gap if (p["metric"], ev) in off]
        if v:
            nums.set(f"official.{kslug(ev).lower()}.median", float(np.median(v)))
            nums.set(f"official.{kslug(ev).lower()}.n", len(v))
    # largest official model released in the 12 months before the snapshot that fits the 16 GB laptop, per metric
    recent = lambda x: official(x) and x["rel"] and to_date(x["rel"]) and months(to_date(x["rel"]), snap) <= 12  # noqa: E731
    rr = []
    for p in shown:
        k = kslug(p["metric"])
        fit = []
        for x in p["pts"]:
            if not recent(x):
                continue
            fs = (CTX_FILES.get(p["metric"]) or files).get(x["model"], [])
            sc_ = model_scores(x, files, meas, p["metric"], host_ok(fs))
            if "INH-q" in sc_:
                fit.append((x, sc_))
        nums.set(f"recent.{k}.n", len(fit))
        if not fit:
            continue
        x, sc_ = max(fit, key=lambda t: (t[0]["params"] or 0, t[0]["y"]))
        div = 2 if p["class"] == "arena" else 1
        nums.set(f"recent.{k}.model", short(x["model"]))
        nums.set(f"recent.{k}.rel", x["rel"][:7])
        for ev in ("PUB-orig", "PRED-q", "INH-q"):
            if ev in sc_:
                nums.set(f"recent.{k}.{kslug(ev).lower()}", score(p, sc_[ev], p["ref"]) / div)
        bestr = max(fit, key=lambda t: t[1]["INH-q"] if p["hib"] else -t[1]["INH-q"])
        nums.set(f"recent.{k}.best.model", short(bestr[0]["model"]))
        nums.set(f"recent.{k}.best.inhq", score(p, bestr[1]["INH-q"], p["ref"]) / div)
        if p["class"] == "gap" and "PRED-q" in sc_:
            rr.append(score(p, sc_["PRED-q"], p["ref"]))
    if rr:
        nums.set("recent.predq.median", float(np.median(rr))); nums.set("recent.predq.n", len(rr))
    return R


# --------------------------------------------------------------------------- tables

def fmt(b, arena=False):
    if not b:
        return "--"
    return f"{b['score'] / (2 if arena else 1):.0f}"


def write_tables(out, shown, caps, tiers, views, cov, age, sens, R2=None):
    head = "% Generated by paper-acl/analyses/rq1_frontier.py. Do not edit.\n"
    # T1: size caps (published, original precision) + 16 GB evidence split
    L = [r"\begin{tabular}{@{}ll" + "r" * len(CAPS) + "rrrr@{}}", r"\toprule",
         r" & & \multicolumn{" + str(len(CAPS)) + r"}{c}{Size cap, PUB-orig} & \multicolumn{4}{c}{16 GB laptop} \\",
         r"\cmidrule(lr){3-" + str(2 + len(CAPS)) + r"}\cmidrule(l){" + f"{3 + len(CAPS)}-{6 + len(CAPS)}" + "}",
         r"Task & Metric & " + " & ".join(f"$\\leq${c / 1e9:g}B" for c in CAPS) + r" & Orig. & Meas. & Pred. & Lossl. \\",
         r"\midrule"]
    for p in shown:
        ar = p["class"] == "arena"
        mark = "$^\\ddagger$" if ar else ("$^\\circ$" if p["class"] == "by-design" else "")
        cells = [fmt(caps[p["metric"]][c].get("PUB-orig"), ar) for c in CAPS]
        tt = tiers[p["metric"]][HOST]
        cells += [fmt(tt.get(ev), ar) for ev in EV_ORDER]
        L.append(f"{TASK_LABEL[p['sub']]} & {MLABEL.get(p['metric'], p['metric'])}{mark} & " + " & ".join(cells) + r" \\")
    L += [r"\bottomrule", r"\end{tabular}"]
    (out / "tab_acl_rq1_caps.tex").write_text(head + "\n".join(L) + "\n")

    # T2: four views at three tiers
    L = [r"\begin{tabular}{@{}l" + "r" * (1 + 2 * len(TIERS)) + "@{}}", r"\toprule",
         r" & & " + " & ".join(r"\multicolumn{2}{c}{" + lab + "}" for _, lab in TIERS) + r" \\",
         "".join(r"\cmidrule(lr){" + f"{3 + 2 * i}-{4 + 2 * i}" + "}" for i in range(len(TIERS))),
         r"Metric & Comm. & " + " & ".join(["Mem. & Both"] * len(TIERS)) + r" \\", r"\midrule",
         r"\multicolumn{" + str(2 + 2 * len(TIERS)) + r"}{@{}l}{\footnotesize Comm.: commercially usable, any size, "
         r"original checkpoint. Mem./Both cells: Original / Lossless.} \\", r"\midrule"]
    for p in shown:
        ar = p["class"] == "arena"
        v = views[p["metric"]]
        cells = [fmt(v.get("commercial"), ar)]
        for t, _ in TIERS:
            for name in ("memory", "both"):
                d = v.get(f"{name}.{t}") or {}
                lo, up = d.get("PUB-orig"), d.get("INH-q")
                cells.append((fmt(lo, ar) + "/" + fmt(up, ar)) if (lo or up) else "--")
        mark = "$^\\ddagger$" if ar else ("$^\\circ$" if p["class"] == "by-design" else "")
        L.append(f"{MLABEL.get(p['metric'], p['metric'])}{mark} & " + " & ".join(cells) + r" \\")
    L += [r"\bottomrule", r"\end{tabular}"]
    (out / "tab_acl_rq1_views.tex").write_text(head + "\n".join(L) + "\n")

    # T3: coverage by metric x size band x download quartile (% of the edge models in the column that carry a score)
    shown_m = {p["metric"] for p in shown}
    QS = [("bottom quartile", "Q1"), ("2nd quartile", "Q2"), ("3rd quartile", "Q3"), ("top quartile", "Q4")]
    nc = len(BANDS) + len(QS) + 2
    L = [r"\begin{tabular}{@{}l" + "r" * len(BANDS) + "|" + "r" * len(QS) + "r@{}}", r"\toprule",
         r" & \multicolumn{" + str(len(BANDS)) + r"}{c|}{Size band (\% of band scored)} & \multicolumn{" + str(len(QS))
         + r"}{c}{Downloads (\% of quartile scored)} & All \\",
         r"Metric & " + " & ".join(b[0].replace("<=", "$\\leq$") for b in BANDS) + " & "
         + " & ".join(q for _, q in QS) + r" & \% ($n$) \\", r"\midrule"]
    grp_lab = {"text": "Text LLMs", "retrieval.embeddings": "Embedding models", "retrieval.reranking": "Rerankers"}
    cur = None
    for m, (grp, n, k) in cov["by_metric"].items():
        if m not in shown_m:
            continue
        if grp != cur:
            cur = grp
            L.append(r"\multicolumn{" + str(nc) + r"}{@{}l}{\emph{" + grp_lab[grp]
                     + f" ({n:,} edge models)" + r"}} \\")
        cells = []
        for lab, _, _ in BANDS:
            nb, kb = cov["by_metric_band"].get(f"{m}|{lab}", (0, 0))
            cells.append(f"{100 * kb / nb:.0f}" if nb else "--")
        for lab, _ in QS:
            nq, kq = cov.get("by_metric_pop", {}).get(f"{m}|{lab}", (0, 0))
            cells.append(f"{100 * kq / nq:.0f}" if nq else "--")
        cells.append(f"{100 * k / n:.1f} ({k})")
        L.append(f"\\quad {MLABEL.get(m, m)} & " + " & ".join(cells) + r" \\")
    L.append(r"\midrule")
    L.append(r"Edge models (all three groups) & " + " & ".join(f"{cov['by_band'].get(b[0], (0, 0))[0]:,}" for b in BANDS)
             + " & " + " & ".join(f"{cov['by_pop'].get(q, (0, 0))[0]:,}" for q, _ in QS)
             + f" & {sum(v[0] for v in cov['by_band'].values()):,}" + r" \\")
    L.append(r"Scored on any metric (\%) & " + " & ".join(
        f"{100 * cov['by_band'][b[0]][1] / cov['by_band'][b[0]][0]:.0f}" if b[0] in cov["by_band"] else "--" for b in BANDS)
             + " & " + " & ".join(f"{100 * cov['by_pop'][q][1] / cov['by_pop'][q][0]:.0f}" if q in cov["by_pop"] else "--"
                                  for q, _ in QS)
             + f" & {100 * sum(v[1] for v in cov['by_band'].values()) / max(1, sum(v[0] for v in cov['by_band'].values())):.0f}" + r" \\")
    L += [r"\bottomrule", r"\end{tabular}"]
    (out / "tab_acl_rq1_coverage.tex").write_text(head + "\n".join(L) + "\n")

    # T4: reference age
    L = [r"\begin{tabular}{@{}llrrrl@{}}", r"\toprule",
         r"Metric & Reference model & Score age & Model age & Later models & Newer self-reported ref. \\", r"\midrule"]
    for r in age:
        nw = r["newest"]
        nwt = f"{esc(short(nw['model']))} ({nw['value']:.1f})" if nw else "--"
        flag = r" $^\S$" if r["stale"] else ""
        a = f"{r['age_months']:.0f}" if r["age_months"] is not None else "live"
        ma = f"{r['model_age_months']:.0f}" if r.get("model_age_months") is not None else "--"
        L.append(f"{MLABEL.get(r['metric'], r['metric'])}{flag} & {esc(short(r['ref']))} & {a} & {ma} & {r['n_after'] if r['n_after'] is not None else '--'} & {nwt} \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    (out / "tab_acl_rq1_refage.tex").write_text(head + "\n".join(L) + "\n")

    # Main table: one row per metric, RQ1 (size cap; 16 GB bounds and measured file) and RQ4 (license) together.
    # PREDICTED is not in the main table (prior check, tab_acl_rq1_priorcheck); see tab_acl_rq1_pred.
    L = [r"\begin{tabular}{@{}lrrrrrrrr@{}}", r"\toprule",
         r" & \multicolumn{2}{c}{Any device} & \multicolumn{4}{c}{Fits 16 GB laptop} & \multicolumn{2}{c}{Commercial} \\",
         r"\cmidrule(lr){2-3}\cmidrule(lr){4-7}\cmidrule(l){8-9}",
         r"Metric & $\leq$4B & $\leq$10B & Orig. & Meas.$^\ast$ & Lossl. & $n_o$/$n_l$ & Any size & 16 GB \\", r"\midrule"]
    # long-context cells empty under the 16-bit KV cache at 128k: give the 8-bit-cache lossless value in a note
    kv8 = next((r["per"] for r in sens if r["key"] == "kv8"), {})
    kvnote = []
    for p in shown:
        ar = p["class"] == "arena"
        mark = "$^\\ddagger$" if ar else ("$^\\circ$" if p["class"] in ("by-design", "edge-ref") else "")
        tt = tiers[p["metric"]][HOST]
        v = views[p["metric"]]
        cells = [fmt(caps[p["metric"]][4e9].get("PUB-orig"), ar), fmt(caps[p["metric"]][10e9].get("PUB-orig"), ar)]
        cells += [fmt(tt.get(ev), ar) for ev in ("PUB-orig", "MEAS-q", "INH-q")]
        if p["metric"] in LC_CTX and tt.get("INH-q") is None and (kv8.get(p["metric"]) or (None, None))[1] is not None:
            cells[-1] += r"$^\dagger$"
            kvnote.append(f"{kv8[p['metric']][1]:.0f} ({MLABEL.get(p['metric'], p['metric'])})")
        eo, el = ELIG.get((HOST, p["metric"]), (None, None))
        cells.append(f"{eo}/{el}" if el is not None else str(p.get("cand", ("--",))[0]))
        both = v.get(f"both.{HOST}") or {}
        lo, up = fmt(both.get("PUB-orig"), ar), fmt(both.get("INH-q"), ar)
        rng = up if lo == up else (f"--/{up}" if lo == "--" else f"{lo}--{up}")
        cells += [fmt(v.get("commercial"), ar), rng]
        stale = r"$^\S$" if any(a_["metric"] == p["metric"] and a_["stale"] for a_ in age) else ""
        L.append(f"{MLABEL.get(p['metric'], p['metric'])}{mark}{stale} & " + " & ".join(cells) + r" \\")
    if kvnote:
        L += [r"\midrule", r"\multicolumn{9}{@{}p{0.98\linewidth}@{}}{\footnotesize $^\dagger$No scored model fits "
              r"with a 16-bit KV cache at 128k tokens. With an 8-bit KV cache the lossless value is "
              + " and ".join(kvnote) + r".} \\"]
    L += [r"\bottomrule", r"\end{tabular}"]
    (out / "tab_acl_frontier.tex").write_text(head + "\n".join(L) + "\n")

    # Appendix: predicted cells with the model, file and retention behind each, and the lossless pick
    L = [r"\begin{tabular}{@{}llrlrll@{}}", r"\toprule",
         r"Metric & Predicted pick (16 GB) & Score & File & Retention & Prior & Lossless pick \\", r"\midrule"]
    for p in shown:
        pc = next((c for c in R2["predicted_cells"] if c["metric"] == p["metric"] and c["col"] == "predq"), None)
        inh = tiers[p["metric"]][HOST].get("INH-q")
        if not pc:
            continue
        ar = p["class"] == "arena"
        L.append(f"{MLABEL.get(p['metric'], p['metric'])} & {esc(short(pc['model']))} & {pc['score'] / (2 if ar else 1):.0f} & "
                 f"{esc(pc['qt'] if pc['qt'] != '--' else '16-bit')} & {pc['ret']:.1f} & {esc(pc['retev'])} & "
                 f"{esc(short(inh['model'])) if inh else '--'} ({fmt(inh, ar)}) \\\\")
    # Table note: a predicted pick can differ from the lossless pick when the lossless winner has no retention
    # prior (no MC retention row for its family and size bucket); the predicted cell then falls to the best model
    # that has one. Spell out every such case.
    notes = []
    for p in shown:
        pc = next((c for c in R2["predicted_cells"] if c["metric"] == p["metric"] and c["col"] == "predq"), None)
        inh = tiers[p["metric"]][HOST].get("INH-q")
        if pc and inh and pc["model"] != inh["model"]:
            notes.append(f"{MLABEL.get(p['metric'], p['metric'])}: the lossless pick {esc(short(inh['model']))} "
                         f"has no retention value in the catalog, so the predicted cell falls to {esc(short(pc['model']))}, a different "
                         f"model (our measured Q4/Q8 task ratio for it is a check, not a catalog prior)")
    if notes:
        L += [r"\midrule", r"\multicolumn{7}{@{}p{0.95\linewidth}@{}}{\footnotesize Picks differ because a "
              r"predicted score needs a retention prior for the file. " + "; ".join(notes) + ".} \\\\"]
    L += [r"\bottomrule", r"\end{tabular}"]
    (out / "tab_acl_rq1_pred.tex").write_text(head + "\n".join(L) + "\n")

    # Appendix: candidates and selection-aware 95% intervals behind the main-table cells
    L = [r"\begin{tabular}{@{}lllll@{}}", r"\toprule",
         r"Metric & $\leq$4B & $\leq$10B & 16 GB orig. & 16 GB lossless \\", r"\midrule"]
    for p in shown:
        if p["class"] == "arena":
            continue
        row = []
        for name in ("cap4b", "cap10b", "host_puborig", "host_inhq"):
            c = R2["cells"].get(f"{p['metric']}|{name}")
            if not c or not c["n"]:
                row.append("--")
            elif c["ci"]:
                row.append(f"{c['ci'][0]:.0f}--{c['ci'][1]:.0f} ($n$={c['n']})")
            else:
                row.append(f"($n$={c['n']})")
        L.append(f"{MLABEL.get(p['metric'], p['metric'])} & " + " & ".join(row) + r" \\")
    L += [r"\bottomrule", r"\end{tabular}"]
    (out / "tab_acl_rq1_cells.tex").write_text(head + "\n".join(L) + "\n")

    # Appendix: all 10 edge tiers, best model per metric by evidence class (Orig./Pred./Lossless)
    L = [r"\begin{tabular}{@{}l" + "r" * len(shown) + "@{}}", r"\toprule",
         r"\multicolumn{" + str(1 + len(shown)) + r"}{@{}l}{\footnotesize Each cell: Original (16-bit file fits) / "
         r"Lossless (quantized file credited the original score).} \\", r"\midrule",
         r"Tier & " + " & ".join(MLABEL.get(p["metric"], p["metric"]) + ("$^\\ddagger$" if p["class"] == "arena" else "")
                                 for p in shown) + r" \\", r"\midrule"]
    for t, lab in TIERS_ALL:
        cells = []
        for p in shown:
            ar = p["class"] == "arena"
            tt = tiers[p["metric"]][t]
            cells.append("/".join(fmt(tt.get(ev), ar) for ev in ("PUB-orig", "INH-q")))
        L.append(f"{lab} & " + " & ".join(cells) + r" \\")
    L += [r"\bottomrule", r"\end{tabular}"]
    (out / "tab_acl_rq1_tiers.tex").write_text(head + "\n".join(L) + "\n")

    # T5: sensitivity, both bounds labeled
    L = [r"\begin{tabular}{@{}lrrlrrl@{}}", r"\toprule",
         r" & \multicolumn{3}{c}{Original file only (lower)} & \multicolumn{3}{c}{Quantized, lossless (upper)} \\",
         r"\cmidrule(lr){2-4}\cmidrule(l){5-7}",
         r"Variant & $n$ & Median & Range & $n$ & Median & Range \\", r"\midrule"]
    grp = None

    def trip(st):
        return (f"{st['n']} & {st['median']:.0f} & {st['lo']:.0f}--{st['hi']:.0f}" if st["median"] is not None
                else "0 & -- & --")
    for r in sens:
        if r["group"] != grp:
            grp = r["group"]
            L.append(r"\multicolumn{7}{@{}l}{\emph{" + grp + r"}} \\")
        if r["key"] in ("ev.predq", "ev.measq", "ev.measq.nothink"):
            L.append(f"\\quad {r['label']} & \\multicolumn{{3}}{{c}}{{--}} & {trip(r)} \\\\")
            continue
        L.append(f"\\quad {r['label']} & {trip(r['orig'])} & {trip(r)} \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    (out / "tab_acl_rq1_sensitivity.tex").write_text(head + "\n".join(L) + "\n")


# --------------------------------------------------------------------------- figure

def meas_points(meas, files):
    """Our measured quantized runs placed at their file's predicted memory (cataloged files only), as % of the
    reference (filled in run(): REFS[metric] = reference raw value)."""
    out = defaultdict(list)
    for (mid, m), runs in meas.items():
        ref = REFS.get(m)
        if ref is None:
            continue
        fs = files.get(mid, [])
        for r in runs:
            f = next((f for f in fs if f["repo"] == r["repo"] and f["file"] == r["file"]), None) or \
                next((f for f in fs if (f["qt"] or "").upper() == r["quant"].upper()), None)
            if f is None or f["mem"] is None:
                continue
            out[m].append((f["mem"], 100 * r["value"] / ref, 100 * r["lo"] / ref, 100 * min(r["hi"], ref) / ref, r["quant"]))
    # only the best measured file per metric and memory step is informative; keep the top run per model
    return out


REFS = {}
SPLIT = {}   # metric -> gap split of the measured 16 GB pick (filled in run())

FLABEL = {"ifeval": "IFEval", "lmarena_text": "Arena*", "gpqa_diamond": "GPQA", "bigcodebench_complete": "BigCodeBench",
          "ruler_128k": "RULER 128k", "longbench_v2": "LongBench v2", "mteb_mean": "MTEB", "rerank_ndcg10": "Rerank (o)"}


def figure(out, shown, caps, mem, views, cov, tiers=None, meas_pts=None, extra=None):
    """Main figure at print size: 6.3 x 4.0 in (ACL text width), 3 columns x 2 rows; ticks 8 pt, labels 9 pt,
    annotations and legends 7 pt. Included at \textwidth with no scaling."""
    extra = extra or {}
    import matplotlib
    matplotlib.use("Agg")
    import style as st
    st.apply()
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch
    TK, LB, AN = 8, 9, 7
    plt.rcParams.update({"axes.unicode_minus": False, "xtick.labelsize": TK, "ytick.labelsize": TK,
                         "axes.labelsize": LB, "legend.fontsize": AN, "xtick.major.pad": 2, "ytick.major.pad": 2})
    # ACL r6 restructure: the main figure keeps the evidence range (A) and the matched-protocol check (B); the
    # cap heatmap, memory curve, four frontiers and license cost are catalog-level views (cited, not drawn here).
    W, H = 6.3, 2.45
    fig = plt.figure(figsize=(W, H), layout="constrained")
    fig.get_layout_engine().set(w_pad=0.015, h_pad=0.015, wspace=0.06, hspace=0.02)
    top, keyf = fig.subfigures(2, 1, height_ratios=[1.0, 0.2])
    axEV, axF = top.subplots(1, 2, width_ratios=[1.3, 1.0])
    _dummy = plt.figure()
    axA, axB, axC, axD = _dummy.subplots(1, 4)   # legacy panels, drawn off-figure and discarded
    fl = lambda p: FLABEL.get(p["metric"], MLABEL.get(p["metric"], p["metric"]))  # noqa: E731
    dv = lambda p: 2 if p["class"] == "arena" else 1  # noqa: E731

    # A (headline): evidence range on the 16 GB laptop, one row per metric, ranked by the lossless value
    age_ = {r_["metric"]: r_ for r_ in (extra.get("age") or [])}
    ev_rows = sorted(shown, key=lambda p: -(((tiers[p["metric"]][HOST].get("INH-q") or {}).get("score") or -1) / dv(p)))
    for i, p in enumerate(ev_rows):
        t_ = tiers[p["metric"]][HOST]
        g = lambda ev: (t_.get(ev) or {}).get("score")  # noqa: E731
        o_, m_, pr_, l_ = [(g(ev) / dv(p) if g(ev) is not None else None) for ev in ("PUB-orig", "MEAS-q", "PRED-q", "INH-q")]
        if l_ is None:
            axEV.text(2, i, "no fitting scored model", va="center", fontsize=AN, color=st.GRAY)
        else:
            lo_ = o_ if o_ is not None else l_
            axEV.barh(i, max(l_ - lo_, 0.8), left=lo_ if l_ - lo_ >= 0.8 else l_ - 0.8, height=0.5,
                      color=st.GRAY_LIGHT, zorder=1)
            axEV.plot([l_], [i], marker="|", markersize=9, markeredgewidth=1.6, color=st.GRAY_DARK, linestyle="none",
                      zorder=2)
            if o_ is not None:
                axEV.plot([o_], [i], marker="s", markersize=4.4, color=st.INK, linestyle="none", zorder=3)
            if pr_ is not None and abs(pr_ - l_) >= 0.5:
                axEV.plot([pr_], [i], marker="o", markersize=4.6, markerfacecolor="white", markeredgecolor=st.GRAY,
                          markeredgewidth=1.1, linestyle="none", zorder=4)
            if m_ is not None:
                axEV.plot([m_], [i], marker="o", markersize=4.8, color=st.RED, linestyle="none", zorder=5)
        eo, el = ELIG.get((HOST, p["metric"]), (0, 0))
        axEV.text(1.02, i, f"{eo}/{el}", transform=axEV.get_yaxis_transform(), va="center", ha="left", fontsize=AN,
                  color=st.GRAY_DARK, clip_on=False)
    axEV.text(1.02, -0.85, "n", transform=axEV.get_yaxis_transform(), va="center", ha="left", fontsize=AN,
              color=st.GRAY_DARK, style="italic", clip_on=False)
    axEV.set_yticks(range(len(ev_rows)))
    axEV.set_yticklabels([fl(p) + (" \u00a7" if (age_.get(p["metric"]) or {}).get("stale") else "") for p in ev_rows])
    axEV.set_ylim(len(ev_rows) - 0.5, -0.5)
    axEV.tick_params(axis="y", length=0)
    axEV.set_xlim(0, 101)
    axEV.set_xticks([0, 25, 50, 75, 100])
    axEV.set_xlabel("16 GB laptop, % of best open model")
    # B: heatmap, metric x (size cap, original | 16 GB laptop by evidence)
    cols = [(f"{c / 1e9:g}", lambda p, c=c: caps[p["metric"]][c].get("PUB-orig")) for c in CAPS]
    cols += [(lab, lambda p, ev=ev: tiers[p["metric"]][HOST].get(ev))
             for ev, lab in (("PUB-orig", "Orig."), ("MEAS-q", "Meas."), ("INH-q", "Lossl."))]
    M = np.full((len(ev_rows), len(cols)), np.nan)
    for i, p in enumerate(ev_rows):
        for j, (_, f) in enumerate(cols):
            b_ = f(p)
            if b_:
                M[i, j] = b_["score"] / dv(p)
    axA.imshow(np.ma.masked_invalid(M), cmap=st.seq_cmap(), vmin=0, vmax=100, aspect="auto")
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            v = M[i, j]
            axA.text(j, i, "-" if np.isnan(v) else f"{v:.0f}", ha="center", va="center",
                     fontsize=AN - (1.0 if v >= 99.5 else 0),
                     color=st.GRAY if np.isnan(v) else ("white" if v >= 70 else st.INK))
    axA.axvline(len(CAPS) - 0.5, color="white", linewidth=3)
    axA.set_xticks(range(len(cols)))
    axA.set_xticklabels([c[0] for c in cols])
    axA.xaxis.tick_top()
    for lab_ in axA.get_xticklabels()[len(CAPS):]:
        lab_.set_rotation(90)
    axA.tick_params(axis="both", length=0)
    axA.set_yticks(range(len(ev_rows)))
    axA.tick_params(axis="y", labelleft=False)   # rows align with panel A, which carries the metric names
    axA.set_ylim(len(ev_rows) - 0.5, -0.5)
    for sp in axA.spines.values():
        sp.set_visible(False)
    axA.set_xlabel("Size cap (B, orig.) | 16 GB")
    # B: memory curves
    sty = {"PUB-orig": "-", "INH-q": ":"}
    mcol = {"ifeval": st.RED, "gpqa_diamond": st.BLUE}
    for m in ("ifeval", "gpqa_diamond"):
        if m not in mem:
            continue
        for ev, ls in sty.items():
            pts = [(gb, (mem[m][gb].get(ev) or {}).get("score")) for gb in MEM_GRID]
            pts = [(x, y) for x, y in pts if y is not None]
            if pts:
                axB.plot(*zip(*pts), drawstyle="steps-post", linestyle=ls, color=mcol[m], linewidth=1.3)
        mp = [(gb, (mem[m][gb].get("MEAS-q") or {}).get("score")) for gb in MEM_GRID]
        mp = [(x, y) for x, y in mp if y is not None]
        if mp:
            axB.plot(*zip(*mp), linestyle="none", marker="o", markersize=3.2, color=mcol[m], zorder=5)
        sp = SPLIT.get(m) or {}
        if sp.get("q8_fit") in FEASIBLE and sp.get("q8_fit_how") == "extrapolated" and sp.get("q8_mem"):
            axB.plot([sp["q8_mem"]], [sp["measq8_pct"]], linestyle="none", marker="o", markersize=3.2,
                     color=mcol[m], zorder=5)
    axB.text(1.05, 24, "IFEval", color=st.RED, fontsize=AN, va="center")
    axB.text(1.05, 12, "GPQA", color=st.BLUE, fontsize=AN, va="center")
    hs = [Line2D([], [], color=st.GRAY_DARK, linestyle="-", linewidth=1.2, label="Original"),
          Line2D([], [], color=st.GRAY_DARK, linestyle=":", linewidth=1.2, label="Lossless"),
          Line2D([], [], color=st.GRAY_DARK, marker="o", linestyle="none", markersize=3.2, label="Measured")]
    axB.legend(handles=hs, loc="lower right", handlelength=1.4, borderaxespad=0.1, labelspacing=0.15,
               handletextpad=0.3, frameon=False)
    axB.set_xscale("log")
    axB.set_xticks([1, 2, 4, 8, 16])
    axB.set_xticklabels(["1", "2", "4", "8", "16"])
    axB.minorticks_off()
    axB.set_xlim(0.95, 17)
    axB.set_ylim(0, 100)
    axB.set_yticks([0, 25, 50, 75, 100])
    axB.set_xlabel("Memory for the model (GB)")
    axB.set_ylabel("% of best open")
    # C: four frontiers on the 16 GB laptop, as a dot plot (lossless; bar tick = original file only)
    names = [p for p in shown if p["class"] in ("gap", "arena", "edge-ref") and
             (views[p["metric"]].get(f"memory.{HOST}") or {}).get("INH-q")]

    def val(p, key, ev=None):
        v = views[p["metric"]].get(key) or {}
        b_ = v.get(ev) if ev else v
        return b_["score"] / dv(p) if b_ else np.nan
    yy = np.arange(len(names))
    for i, p in enumerate(names):
        c_, m_, b2 = val(p, "commercial"), val(p, f"memory.{HOST}", "INH-q"), val(p, f"both.{HOST}", "INH-q")
        o_ = val(p, f"memory.{HOST}", "PUB-orig")
        lo_, hi_ = np.nanmin([c_, m_, b2]), np.nanmax([c_, m_, b2])
        axC.plot([lo_, hi_], [i, i], color=st.GRAY_BG if hasattr(st, "GRAY_BG") else "#EDEDED", linewidth=3.2,
                 solid_capstyle="round", zorder=1)
        if not np.isnan(o_):
            axC.plot([o_], [i], marker="|", markersize=8, markeredgewidth=1.4, color=st.INK, linestyle="none", zorder=2)
        axC.plot([c_], [i], marker="s", markersize=4.2, color=st.BLUE, linestyle="none", zorder=3)
        axC.plot([m_], [i], marker="D", markersize=4.4, markerfacecolor="white", markeredgecolor=st.RED,
                 markeredgewidth=1.2, linestyle="none", zorder=4)
        axC.plot([b2], [i], marker="v", markersize=4.8, markerfacecolor="white", markeredgecolor=st.RED_DARK,
                 markeredgewidth=1.1, linestyle="none", zorder=5)
    axC.set_yticks(yy)
    axC.set_yticklabels([fl(p) for p in names])
    axC.set_ylim(len(names) - 0.5, -0.5)
    axC.tick_params(axis="y", length=0)
    axC.set_xlim(20, 103)
    axC.set_xticks([25, 50, 75, 100])
    axC.set_xlabel("16 GB, % of best open model")
    hc = [Line2D([], [], marker="s", color=st.BLUE, linestyle="none", markersize=4.2, label="Comm., any size"),
          Line2D([], [], marker="D", color=st.RED, markerfacecolor="white", linestyle="none", markersize=4.4,
                 label="Fits (lossl.)"),
          Line2D([], [], marker="v", color=st.RED_DARK, markerfacecolor="white", linestyle="none", markersize=4.8,
                 label="Fits, comm."),
          Line2D([], [], marker="|", color=st.INK, linestyle="none", markersize=8, markeredgewidth=1.4,
                 label="Orig. file")]
    axC.legend(handles=hc, loc="lower left", handlelength=1.0, handletextpad=0.3, borderaxespad=0.1,
               labelspacing=0.12, frameon=False)
    # D: license cost per device tier, over the gap metrics
    gapm = [p for p in shown if p["class"] == "gap"]
    tl = TIERS_ALL
    med_, max_, sig_ = [], [], []
    pick = lambda p, k, t: ((views[p["metric"]].get(f"{k}.{t}") or {}).get("INH-q") or {})  # noqa: E731
    for t, _ in tl:
        dd, sg = [], []
        for p in gapm:
            a_, b_ = pick(p, "memory", t).get("score"), pick(p, "both", t).get("score")
            if a_ is not None and b_ is not None:
                dd.append(a_ - b_)
                if a_ - b_ > 0:
                    sg.append((p["metric"], pick(p, "memory", t).get("model"), pick(p, "both", t).get("model")))
        sig_.append(tuple(sg))
        med_.append(np.median(dd) if dd else np.nan)
        max_.append(max(dd) if dd else np.nan)
    yy = np.arange(len(tl))
    axD.barh(yy, med_, color=st.RED, height=0.66, label="Median")
    # tiers whose bars come from the very same license swaps (same picks, same cells) say so inside the bar
    for i_, sg in enumerate(sig_):
        if sg and sig_.count(sg) > 1 and med_[i_] > 2.5:
            axD.text(0.25, i_, f"same {len(sg)} swaps", va="center", ha="left", fontsize=AN - 1, color="white")
    axD.plot(max_, yy, linestyle="none", marker="|", markersize=6.5, markeredgewidth=1.6, color=st.INK, label="Max")
    axD.set_yticks(yy)
    axD.set_yticklabels([lab.replace("Laptop ", "Laptop ").replace("Pi 5 ", "Pi ") for _, lab in tl])
    axD.set_ylim(len(tl) - 0.5, -0.5)
    axD.tick_params(axis="y", length=0)
    axD.set_xlim(0, 11)
    axD.set_xticks([0, 5, 10])
    axD.set_xlabel("Points lost, commercial only")
    axD.legend(loc="lower right", handlelength=1.0, borderaxespad=0.1, labelspacing=0.15, handletextpad=0.3,
               frameon=False)
    # F: matched-protocol check (hosted-API references re-run under the edge protocol; acl.api.* keys)
    api = {}
    fa = OUT / "acl_api_numbers.tex"
    if fa.exists():
        for k_, v_ in re.findall(r"\\AtlasSet\{(acl\.api\.ratio\.[a-z.]+)\}\{([^}]*)\}", fa.read_text()):
            api[k_] = v_
    rowsF = [("IFEval", "ifeval.nothink"), ("GPQA, no think", "gpqa.nothink"), ("GPQA, forced", "gpqa.forcedapi")]
    rowsF = [(l_, k_) for l_, k_ in rowsF if f"acl.api.ratio.{k_}" in api]
    yF = np.arange(len(rowsF))
    for i_, (l_, k_) in enumerate(rowsF):
        same_ = float(api[f"acl.api.ratio.{k_}"])
        pub_ = float(api.get(f"acl.api.ratio.{k_}.pubref", "nan"))
        axF.plot([min(pub_, same_), max(pub_, same_)], [i_, i_], color=st.GRAY_LIGHT, linewidth=3.2,
                 solid_capstyle="butt", zorder=1)
        axF.plot(pub_, i_, marker="s", color=st.INK, linestyle="none", markersize=4.4, zorder=3)
        axF.plot(same_, i_, marker="o", color=st.RED, linestyle="none", markersize=4.8, zorder=3)
        axF.text(same_ + (2.5 if same_ >= pub_ else -2.5), i_ - 0.28, f"{same_:.0f}", fontsize=AN,
                 color=st.RED_DARK, ha="left" if same_ >= pub_ else "right", va="center")
    axF.axvline(100, color=st.GRAY, linewidth=0.7, linestyle=":", zorder=0)
    axF.set_yticks(yF)
    axF.set_yticklabels([l_ for l_, _ in rowsF])
    axF.set_ylim(len(rowsF) + 0.75, -0.6)
    axF.tick_params(axis="y", length=0)
    axF.set_xlim(55, 112)
    axF.set_xticks([60, 80, 100])
    axF.set_xlabel("Best edge run, % of reference")
    axF.legend(handles=[Line2D([], [], marker="s", color=st.INK, linestyle="none", markersize=4.2,
                               label="vs published ref."),
                        Line2D([], [], marker="o", color=st.RED, linestyle="none", markersize=4.6,
                               label="vs same-protocol ref.")],
               loc="lower left", handlelength=0.8, handletextpad=0.3, borderaxespad=0.1, labelspacing=0.15,
               frameon=False)
    # shared evidence key
    kx = keyf.add_axes([0, 0, 1, 1]); kx.axis("off")
    kh = [Line2D([], [], marker="s", color=st.INK, linestyle="-", markersize=4.4, linewidth=1.2,
                 label="PUBLISHED: filled square, solid"),
          Line2D([], [], marker="o", color=st.RED, linestyle="none", markersize=4.8, label="MEASURED (our run): filled circle"),
          Line2D([], [], marker="o", color=st.GRAY, markerfacecolor="white", linestyle=":", markersize=4.6, linewidth=1.2,
                 label="PREDICTED / assumed lossless: hollow, dotted"),
          Patch(facecolor=st.GRAY_LIGHT, label="Orig.-to-lossless bar: missing evidence, not a CI")]
    kx.legend(handles=kh, loc="center", ncol=2, frameon=False, fontsize=AN, handlelength=1.6, handletextpad=0.3,
              columnspacing=0.8, borderaxespad=0)
    st.panel_labels([axEV, axF])
    plt.close(_dummy)
    # exact print size: save with a tight crop, measure the PDF page, and resize the canvas until the page is W x H
    import io
    w, h = W, H
    for _ in range(8):
        fig.set_size_inches(w, h)
        if os.environ.get("FIG_DEBUG"):
            fig.savefig("/tmp/fdebug.png", dpi=110); break
        buf = io.BytesIO()
        fig.savefig(buf, format="pdf", bbox_inches="tight", pad_inches=0.01)
        mb = re.search(rb"/MediaBox \[ ?0 0 ([0-9.]+) ([0-9.]+) ?\]", buf.getvalue())
        pw, ph = float(mb.group(1)) / 72, float(mb.group(2)) / 72
        if abs(pw - W) < 0.005 and abs(ph - H) < 0.005:
            break
        w, h = w + (W - pw), h + (H - ph)
    for ext in ("pdf", "png"):
        fig.savefig(out / f"fig_acl_frontier.{ext}", dpi=300 if ext == "png" else None, bbox_inches="tight",
                    pad_inches=0.01)
    plt.close(fig)


def app_figures(out, shown, caps, tiers, sens, cells, nums):
    """Appendix figures: fig_acl_rq1_app_tiers (tier x metric, original / lossless / gain) and fig_acl_rq1_app_ci
    (selection-aware intervals per headline cell, score-age sensitivity per metric, winner's-curse optimism)."""
    import matplotlib
    matplotlib.use("Agg")
    import style as st
    st.apply()
    import matplotlib.pyplot as plt
    plt.rcParams["axes.unicode_minus"] = False
    W = 6.3
    lab = lambda p: MLABEL.get(p["metric"], p["metric"]) + ("*" if p["class"] == "arena" else "")  # noqa: E731
    # ---- tiers x metrics heatmaps
    fig, axs = plt.subplots(1, 3, figsize=(W, 3.0), constrained_layout=True, sharey=True)
    fig.get_layout_engine().set(w_pad=0.02, wspace=0.02)
    T = TIERS_ALL
    mats = {}
    for ev in ("PUB-orig", "INH-q"):
        M = np.full((len(T), len(shown)), np.nan)
        for i, (t, _) in enumerate(T):
            for j, p in enumerate(shown):
                b = tiers[p["metric"]][t].get(ev)
                if b:
                    M[i, j] = b["score"] / (2 if p["class"] == "arena" else 1)
        mats[ev] = M
    G = mats["INH-q"] - np.where(np.isnan(mats["PUB-orig"]), 0, mats["PUB-orig"])
    G[np.isnan(mats["INH-q"])] = np.nan
    cm_seq = st.seq_cmap()
    from matplotlib.colors import LinearSegmentedColormap
    cm_gain = LinearSegmentedColormap.from_list("gain", [st.GRAY_BG if hasattr(st, "GRAY_BG") else "#EDEDED",
                                                         st.BLUE_LIGHT, st.BLUE])
    for ax, M, cm, vmax, title in ((axs[0], mats["PUB-orig"], cm_seq, 100, "Original (16-bit file fits)"),
                                   (axs[1], mats["INH-q"], cm_seq, 100, "Lossless (any file >= 3.5 bits)"),
                                   (axs[2], G, cm_gain, 100, "Gain from quantized files")):
        ax.imshow(np.ma.masked_invalid(M), cmap=cm, vmin=0, vmax=vmax, aspect="auto")
        for i in range(M.shape[0]):
            for j in range(M.shape[1]):
                v = M[i, j]
                ax.text(j, i, "-" if np.isnan(v) else f"{v:.0f}", ha="center", va="center", fontsize=5.8,
                        color=st.GRAY if np.isnan(v) else ("white" if v >= 70 else st.INK))
        ax.set_xticks(range(len(shown)))
        ax.set_xticklabels([lab(p) for p in shown], rotation=55, ha="right", rotation_mode="anchor", fontsize=6.5)
        ax.tick_params(length=0)
        for sp in ax.spines.values():
            sp.set_visible(False)
        ax.set_xlabel(title, fontsize=8)
        ax.xaxis.set_label_position("top")
    axs[0].set_yticks(range(len(T)))
    axs[0].set_yticklabels([l for _, l in T], fontsize=7)
    st.panel_labels(list(axs))
    for ext in ("pdf", "png"):
        fig.savefig(out / f"fig_acl_rq1_app_tiers.{ext}", dpi=300 if ext == "png" else None)
    plt.close(fig)
    # ---- intervals, score age, winner's curse
    gapm = [p for p in shown if p["class"] == "gap" and tiers[p["metric"]][HOST].get("INH-q")]  # LongBench: no 16 GB cell
    fig = plt.figure(figsize=(W, 2.6), constrained_layout=True)
    fig.get_layout_engine().set(w_pad=0.02, wspace=0.03)
    gs = fig.add_gridspec(1, 3, width_ratios=[1.6, 1.25, 1.0])
    axA, axB, axC = (fig.add_subplot(gs[0, i]) for i in range(3))
    cols = [("cap4b", "<=4B, original", lambda p: caps[p["metric"]][4e9].get("PUB-orig"), st.GRAY),
            ("cap10b", "<=10B, original", lambda p: caps[p["metric"]][10e9].get("PUB-orig"), st.GRAY_DARK),
            ("host_puborig", "16 GB, original", lambda p: tiers[p["metric"]][HOST].get("PUB-orig"), st.BLUE),
            ("host_measq", "16 GB, measured", lambda p: tiers[p["metric"]][HOST].get("MEAS-q"), st.RED_DARK),
            ("host_inhq", "16 GB, lossless", lambda p: tiers[p["metric"]][HOST].get("INH-q"), st.RED)]
    off = np.linspace(-0.3, 0.3, len(cols))
    for j, (k, lab_, f, col) in enumerate(cols):
        for i, p in enumerate(gapm):
            b = f(p)
            c = cells.get(f"{p['metric']}|{k}") or {}
            if not b:
                continue
            y = i + off[j]
            if c.get("ci"):
                axA.plot(c["ci"], [y, y], color=col, linewidth=1.4, solid_capstyle="butt")
            axA.plot([b["score"]], [y], marker="o", markersize=3.4, color=col, linestyle="none")
        axA.plot([], [], marker="o", markersize=3.4, color=col, label=lab_)
    axA.set_yticks(range(len(gapm)))
    axA.set_yticklabels([lab(p) for p in gapm], fontsize=7)
    axA.invert_yaxis()
    axA.set_xlim(0, 104)
    axA.set_xlabel("% of best open model (95% interval)", fontsize=8)
    axA.set_ylim(len(gapm) - 0.5, -0.5)
    axA.legend(loc="lower left", bbox_to_anchor=(0.04, 1.0), ncol=3, fontsize=5.6, handletextpad=0.3,
               borderaxespad=0.1, labelspacing=0.15, columnspacing=0.8, frameon=False, handlelength=1.4)
    axA.tick_params(axis="y", length=0)
    # B: score age per metric, lossless
    srow = {r["key"]: r for r in sens}
    keys = [("fit.default", "all scores", st.GRAY_DARK, "o"), ("age.le24", "<=24 months", st.RED, "s"),
            ("age.le12", "<=12 months", st.BLUE, "^")]
    for j, (k, lab_, col, mk) in enumerate(keys):
        r = srow.get(k)
        if not r:
            continue
        for i, p in enumerate(gapm):
            v = (r["per"].get(p["metric"]) or (None, None))[1]
            if v is None:
                axB.text(2, i + (j - 1) * 0.22, "x", fontsize=6, color=col, va="center")
                continue
            axB.plot([v], [i + (j - 1) * 0.22], marker=mk, markersize=3.6, color=col, linestyle="none")
        axB.plot([], [], marker=mk, markersize=3.6, color=col, linestyle="none", label=lab_)
    axB.set_yticks(range(len(gapm)))
    axB.set_yticklabels([])
    axB.invert_yaxis()
    axB.set_xlim(0, 104)
    axB.set_xlabel("16 GB lossless, by score age", fontsize=8)
    axB.legend(loc="lower left", fontsize=5.8, handletextpad=0.3, borderaxespad=0.1, labelspacing=0.2)
    axB.tick_params(axis="y", length=0)
    # C: winner's curse optimism (split-half)
    for i, p in enumerate(gapm):
        k = kslug(p["metric"])
        o = nums.v.get(f"acl.rq1.wc.{k}.optimism")
        hi = nums.v.get(f"acl.rq1.wc.{k}.optimism.hi")
        if o is None:
            axC.text(0.3, i, "n/a", fontsize=6, color=st.GRAY, va="center")
            continue
        axC.barh(i, float(o), color=st.RED_LIGHT, height=0.55)
        if hi is not None:
            axC.plot([float(o), float(hi)], [i, i], color=st.INK, linewidth=0.9)
    axC.axvline(0, color=st.GRAY, linewidth=0.8)
    axC.set_yticks(range(len(gapm)))
    axC.set_yticklabels([])
    axC.invert_yaxis()
    axC.set_xlabel("Winner's-curse optimism (points)", fontsize=8)
    axC.tick_params(axis="y", length=0)
    for ax in (axA, axB, axC):
        ax.tick_params(axis="x", labelsize=7)
    st.panel_labels([axA, axB, axC])
    for ext in ("pdf", "png"):
        fig.savefig(out / f"fig_acl_rq1_app_ci.{ext}", dpi=300 if ext == "png" else None)
    plt.close(fig)



def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--atlas", default=str(ROOT / "site/data/atlas.json"))
    ap.add_argument("--out", default=str(OUT))
    ap.add_argument("--no-figure", action="store_true")
    a = ap.parse_args(argv)
    run(a.atlas, Path(a.out), make_fig=not a.no_figure)


if __name__ == "__main__":
    main()
