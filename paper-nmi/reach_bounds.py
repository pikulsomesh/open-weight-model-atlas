#!/usr/bin/env python3
"""Reach at 16 GB per metric: lower and upper bounds under two edge rules, with bootstrap intervals and sensitivity
analyses (NMI review A2, C2, C3; cold round 2 asks 1, 4, 7).

Inputs as in paper-dmlr/build_generated.sh: self-reported model-card scores and IFEval runs without the chat template
are dropped (paper-dmlr/paper_inputs.py, imported), the load rule for load-time int8 variants is applied, and the
hand-resolved leaderboard rows (curated/headline_match_overrides.csv, rows with a Hub repository; still unmatched in
docs/reports/unmatched_scored.tsv; both at the pinned code commit 3998dd9) are joined in. No self-reported score
enters any number written here (the former "current vision reference" sensitivity, which used model-card scores, is
removed).

Per primary metric, only MEASURED or PUBLISHED raw scores of original records enter. Reference = best open model of
any size (ties go to the smaller model). A model is credited on the 16 GB CPU tier (cpu_4c_16g; "fits" or "tight",
a strict "fits"-only reading alongside) through its files:

  * lower bound = best candidate whose ORIGINAL file fits; upper bound = best candidate with any file of >= 3.5 bits
    that fits and can do the task, credited with its original's score;
  * long-context metrics (RULER 128k, LongBench v2) are fitted at the benchmark's context (131,072 tokens), not at
    the pipeline's 4,096: need = file + runtime overhead + KV(4k) x ctx/4096 + flash-attention mask (ctx x 512 x 2 B),
    with KV(4k) = 2 x layers x KV heads x head dim x 2 B x 4096 recovered from the record as min_mem_gb - disk_gb -
    overhead (the snapshot stores the pipeline's result, not the architecture fields; paper/longctx.py, the companion's
    rule). A file whose min_mem_gb is null (architecture not in config.json) is NOT DETERMINABLE and does not fit;
    the model also needs a native window (context_length) of >= 128,000 tokens;
  * task-capable files: a GGUF file holds only the language backbone (llama.cpp ships vision/audio encoders and
    projectors as a separate mmproj file, which no snapshot record lists). On metrics whose input or output is speech,
    audio, video, or that are any-to-any or generation pipelines (areas speech, audio, video, multimodal, image_generation),
    a GGUF file is not credited. On image-input metrics (area vision) a GGUF file is credited with the missing
    encoder added at 16 bits: missing parameters = params_total - disk x 8 / nominal bits (when > 5% of the model);
  * a model whose record omits its text encoder (Wan2.1-T2V-1.3B, 5.7 GB DiT) takes the need and fit of its
    Diffusers record (all pipeline components) when the snapshot holds one.

Edge rules:
  cap: candidates are models of at most 10B parameters (the paper's edge set). Genuine comparison: the reference has
       > 10B parameters and a candidate is scored. A genuine reference that itself fits (see below) is FLAGGED, and
       the "cap.x" variant drops it.
  fit: candidates are all models with a crediting file, any size. Models above 10B carry no quantized files in the
       snapshot (reference ceilings), so, as the companion's no-cap table, EXTRAPOLATED Q4_K_M (4.91 bits) and Q8_0
       (8.51 bits) GGUF files are added for text and vision models above 10B: disk = params_total x bits / 8 (all
       experts of an MoE), need = disk + overhead + KV(4k) of the original record. Genuine comparison: the reference
       has no crediting file that fits (it is not itself an edge model) and a candidate is scored.

Known defects of snapshot 2026-12.2 (cold round 3; SI "Known defects"), corrected here unless scenario defects=False:
  * implausible file sizes: a record with more than 33 bits per weight (fp32 is 32) counts duplicated weight files or
    carries a wrong parameter count (musicgen-medium 63.8, DFloat11 Wan2.2-A14B 668). The recorded need counts every
    file on disk, so it is an upper bound: a file that fits as recorded fits. A file that does not fit as recorded has
    a NOT DETERMINABLE need (it neither fits nor makes "the reference has no fitting file" true), unless its need with
    the weights recomputed at 32 bits for the stated parameter count still does not fit, in which case it does not fit;
  * unlinked first-party precision variants: a repository of the same organization named <original>-fp8 / -nvfp4 /
    -fp4 / -int8 / -int4 / -df11 with no other base model (FLUX.2-klein-4b-fp8) is read as a quantized file of its
    original (bits from the suffix; the record's own fit on the tier is kept).
The extrapolated files of the fit rule are PREDICTED inputs; scenario synth=False drops them.

The arena (LMArena text) is a rating, not a ratio: it is left out of every median and reported apart as the Elo gap
d = R(best fitting) - R(reference) and the implied expected win rate against the reference, 100/(1+10^(-d/400)) %
(50% = parity). (Eq. 1 of the paper, 200/(1+10^(-d/400)), is twice this; it is not used here.)

GPQA: the companion's matched runs (paper-nmi/acl_cited.tex) measure the Q4_K_M file of Qwen3.5-9B, the 16 GB pick, at
q8 + delta(4-bit) = 68.7 - 11.6 = 57.1% (reasoning budget 4,096 tokens), against 79.0% published. Variants: GPQA
dropped ("nogpqa"), and that pick re-scored with the measured value ("gpqameas").

Sensitivity: parameter counts labelled PREDICTED (evidence.params_total; name-derived counts too) - models with one
are dropped from candidates and references ("nopred"), or their counts scaled by 0.8 / 1.2 ("p80", "p120").

Group medians (language = area text without the arena; other = every other area) carry 95% bootstrap intervals over
metrics (10,000 resamples, seed 0); diff = language - other.

Also (C3): score age excluding build-dated scores, and the exact "scored edge models" count of the paper.

Usage: python3 paper-nmi/reach_bounds.py [--atlas snapshots/2026-12.2/atlas-2026-12.2.json]
Writes paper-nmi/generated/numbers_rb.tex, si_reach_bounds.tex (three scales, cap rule), si_reach_rules.tex (both rules
per metric), si_reach_sens.tex (sensitivity), si_reach_changes.tex (what the corrections changed), tab_nmi_bounds.tex
(main-text table) and nmi_bounds.json (per-metric bounds for paper-nmi/nmi_figures.py panel A)."""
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



# ------------------------------------------------------------------------------------------- files and edge rules

LC_CTX = {"ruler_128k": 131072, "longbench_v2": 131072}   # benchmark context (LongBench v2 truncated to 128k)
LC_WINDOW = 128000                                         # native window needed for a 128k run
UBATCH = 512                                               # flash-attention KQ mask: ctx x micro-batch x 2 B
NOGGUF_AREAS = {"speech", "audio", "video", "multimodal", "image_generation"}   # GGUF backbone cannot do these tasks
ENC_AREAS = {"vision"}                                     # GGUF + encoder estimate (image input)
SYNTH_BPW = {"Q4_K_M": 4.91, "Q8_0": 8.51}                 # extrapolated files for models above 10B (fit rule)
SYNTH_AREAS = {"text", "vision"}
BPW_MAX = 33.0                                             # above fp32: duplicated files or a wrong parameter count
VARIANT_SUFFIX = re.compile(r"[-_](fp8|nvfp4|fp4|int8|int4|df11)$", re.I)
VARIANT_BITS = {"fp8": 8, "int8": 8, "nvfp4": 4, "fp4": 4, "int4": 4, "df11": 11}
ARENA = "lmarena_text"
GPQA = "gpqa_diamond"


class Cfg:
    """Fit thresholds and runnable formats of one device tier (default: the 16 GB CPU tier). Same rule as the
    pipeline's fit_for (pipeline/classify.py): format support per tier class, GPU-only quantizations only on CUDA
    classes, MLX only on Apple; fits up to fits_fraction x usable memory, tight up to usable memory."""
    def __init__(self, tier=TIER):
        pipe = yaml.safe_load((ROOT / "config/pipeline.yaml").read_text())
        ct = yaml.safe_load((ROOT / "config/compute_tiers.yaml").read_text())
        t = next(t for t in ct["tiers"] if t["id"] == tier)
        self.tier, self.cls = tier, t["class"]
        self.cuda = self.cls in set(pipe.get("cuda_classes") or ["gpu", "gpu_node"])
        c = pipe["fit_fallback"]["by_class"][t["class"]]
        v = (t.get("usable_mem_gb") or {}).get("value")
        self.usable = float(v) if v is not None else (
            t["memory_gb"] * c["share"] if "share" in c else t["memory_gb"] - c.get("reserve_gb", 0))
        self.frac = float(next(v for k, v in _walk(ct) if k == "fits_fraction"))
        self.oh = pipe["memory_model"]["overhead_gb"]
        self.fmt_ok = set(pipe["format_support"][t["class"]])
        self.gpu_only = set(pipe["gpu_only_quant"])

    def status(self, need):
        if need is None:
            return "undet"
        return "fits" if need <= self.frac * self.usable + 1e-9 else ("tight" if need <= self.usable + 1e-9 else "no")

    def runnable(self, f):
        return (f["fmt"] in self.fmt_ok and (f["qm"] not in self.gpu_only or self.cuda)
                and (f["fmt"] != "mlx" or self.cls == "apple"))


def _walk(d):
    if isinstance(d, dict):
        for k, v in d.items():
            yield k, v
            yield from _walk(v)
    elif isinstance(d, list):
        for v in d:
            yield from _walk(v)


def build_files(atlas, tier=TIER):
    """Per model: its files at the 16 GB CPU tier. A model whose record omits pipeline components takes its Diffusers
    sibling's need and fit (when larger); the uncorrected values stay in mem0 / fit0."""
    by = defaultdict(list)
    for r in atlas["records"]:
        if not r.get("hand_resolved"):
            by[r["model_id"]].append(r)
    files, diffusers = {}, {}
    for mid, rs in by.items():
        sib = [r for r in by.get(mid + "-Diffusers", []) if r.get("quant_method") == "none"]
        fl = []
        for r in rs:
            f = dict(id=r["id"], qm=r.get("quant_method"), orig=r.get("quant_method") == "none",
                     bits=float(bits_of(r) or 16), qbits=r.get("quant_bits"), fmt=r.get("format"),
                     disk=r.get("disk_gb"), mem=r.get("min_mem_gb"), fit=(r.get("compute_fit") or {}).get(tier),
                     area=r.get("area"), ctx=r.get("context_length"), synth=False)
            f["mem0"], f["fit0"] = f["mem"], f["fit"]
            if f["orig"] and sib and (sib[0].get("min_mem_gb") or 0) > (f["mem"] or 0):
                f["mem"], f["fit"] = sib[0]["min_mem_gb"], (sib[0].get("compute_fit") or {}).get(tier)
                diffusers[mid] = (f["mem0"], f["fit0"], f["mem"], f["fit"], sib[0]["model_id"])
            fl.append(f)
        files[mid] = fl
    return files, diffusers


def model_meta(atlas):
    """Parameter counts with their evidence label (name-derived counts count as PREDICTED; hand-resolved leaderboard
    rows carry a curated count)."""
    meta = {}
    for r in atlas["records"]:
        if r.get("quant_method") != "none" or r["model_id"] in meta:
            continue
        p, ev = r.get("params_total"), (r.get("evidence") or {}).get("params_total")
        if r.get("hand_resolved"):
            ev = "CURATED"
        if not p:
            p = model_params(r)
            ev = "PREDICTED" if p else None
        meta[r["model_id"]] = dict(p=p, pa=r.get("params_active") or p, ev=ev, area=r.get("area"),
                                   role=r.get("role"))
    return meta


def implausible_size(atlas):
    """Record ids with more than BPW_MAX bits per weight (snapshot defect: duplicated weight files or a wrong
    parameter count)."""
    return {r["id"] for r in atlas["records"] if not r.get("hand_resolved")
            and (r.get("bits_per_weight") or 0) > BPW_MAX}


def precision_variants(atlas):
    """{variant model_id: (original model_id, bits)} for first-party precision variants that the snapshot lists as
    separate models with no link to their original (same organization, name = original + precision suffix, no other
    base model). Matching is case-insensitive on the name."""
    ids = {r["model_id"] for r in atlas["records"] if not r.get("hand_resolved")}
    low = {i.lower(): i for i in ids}
    base = {r["model_id"]: r.get("base_model") for r in atlas["records"] if r.get("quant_method") == "none"}
    out = {}
    for mid in ids:
        m = VARIANT_SUFFIX.search(mid)
        if not m:
            continue
        o = low.get(mid[:m.start()].lower())
        if o is None or o == mid or o.split("/")[0] != mid.split("/")[0] or base.get(mid) not in (None, o):
            continue
        out[mid] = (o, VARIANT_BITS[m.group(1).lower()])
    return out


SCEN_DEFAULT = dict(rule="cap", strict=False, lc=True, mm=True, wan=True, pmult=None, nopred=False,
                    gpqameas=False, arena_in_median=False, dropreffit=False, refbig=False, defects=True, synth=True)


def scen(**kw):
    s = dict(SCEN_DEFAULT)
    s.update(kw)
    return s


class Engine:
    def __init__(self, atlas, subs, snap, gpqa_meas=None, tier=TIER):
        self.cfg = Cfg(tier)
        self.files, self.diffusers = build_files(atlas, tier)
        self.meta = model_meta(atlas)
        self.badsize = implausible_size(atlas)
        self.variants = precision_variants(atlas)
        self.linked = defaultdict(list)       # original model_id -> files of its unlinked precision variants
        for v, (o, bits) in sorted(self.variants.items()):
            for f in self.files.get(v, []):
                b = bits if f["orig"] else min(f["bits"], bits)
                self.linked[o].append(dict(f, orig=False, bits=float(b), qbits=b, variant_of=o))
        self.snap = snap
        self.gpqa_meas = gpqa_meas            # (model short name, measured percent) from acl_cited.tex
        self.metrics = []
        recs = atlas["records"]
        origs = [r for r in recs if r.get("quant_method") == "none"]
        for s in subs:
            if s["scope"] != "v1" or s.get("proxy_of") or s["id"] == "text.small_edge":
                continue
            sid = s["id"]
            pool = [r for r in origs if ((r.get("norm_score") or {}).get(sid) or {}).get("evidence_level")
                    in ("MEASURED", "PUBLISHED")]
            for m in s.get("primary_metrics") or []:
                pts, units = [], set()
                for r in pool:
                    v = (r.get("raw_scores") or {}).get(m["id"]) or {}
                    if v.get("value") is None or v.get("evidence_level") not in ("MEASURED", "PUBLISHED"):
                        continue
                    units.add(v.get("unit"))
                    mid = r["model_id"]
                    pts.append(dict(v=v["value"] * TO_PCT.get(v.get("unit"), 1.0), id=mid,
                                    name=mid.replace("leaderboard:", "").split("/")[-1],
                                    rel=r.get("release_date") or "", asof=str(v.get("as_of") or ""),
                                    ev=v["evidence_level"]))
                if pts:
                    self.metrics.append(dict(sid=sid, area=s["area"], m=m, pts=pts, units=units))

    # ---------------------------------------------------------------- params
    def p_eff(self, mid, sc):
        mt = self.meta.get(mid) or {}
        p = mt.get("p")
        if p and sc["pmult"] and mt.get("ev") == "PREDICTED":
            p = p * sc["pmult"]
        return p

    def predicted(self, mid):
        return (self.meta.get(mid) or {}).get("ev") == "PREDICTED"

    # ---------------------------------------------------------------- files of a model, per scenario
    def model_files(self, mid, sc):
        fl = [dict(f) for f in self.files.get(mid, [])]
        if sc["defects"]:
            fl += [dict(f) for f in self.linked.get(mid, [])]
        if not sc["wan"]:
            for f in fl:
                f["mem"], f["fit"] = f["mem0"], f["fit0"]
        mt = self.meta.get(mid) or {}
        p = self.p_eff(mid, sc)
        if sc["synth"] and p and p > BIG and mt.get("area") in SYNTH_AREAS and fl and all(f["orig"] for f in fl):
            o = next(f for f in fl if f["orig"])
            if o["mem"] is not None and o["disk"] is not None:
                oh = self.cfg.oh.get(o["area"], 0.5)
                kv4k = max(0.0, o["mem"] - o["disk"] - oh)
                for qt, bpw in SYNTH_BPW.items():
                    disk = p * bpw / 8 / 1e9
                    need = disk + oh + kv4k
                    fl.append(dict(id=f"{mid}::{qt.lower()}-extrapolated", qm="gguf", orig=False, bits=bpw,
                                   qbits=bpw, fmt="gguf", disk=disk, mem=need, fit=self.cfg.status(need),
                                   area=o["area"], ctx=o["ctx"], synth=True, mem0=need, fit0=None))
        return fl

    def kv4k(self, fl):
        kvs = [f["mem"] - f["disk"] - self.cfg.oh.get(f["area"], 0.5) for f in fl
               if not f["synth"] and f["mem"] is not None and f["disk"] is not None]
        return max(0.0, statistics.median(kvs)) if kvs else None

    def file_status(self, f, fl, met, sc, mid):
        """'fits' / 'tight' / 'no' / 'undet' for this file on this metric; reason in the second slot. The memory need
        the status rests on is left in f["need"]."""
        area = met["area"]
        f["need"] = f["mem"]
        if f["bits"] < MIN_FIT_BITS and not f["orig"]:
            return "no", "bits"
        if sc["mm"] and f["qm"] == "gguf" and area in NOGGUF_AREAS:
            return "no", "backbone-only GGUF"
        if not self.cfg.runnable(f):
            return "no", "format"
        if sc["defects"] and f["id"] in self.badsize and f["fit"] not in FEASIBLE:
            # > 33 bits per weight: duplicated files or a wrong parameter count. The recorded need is an upper bound
            # (it counts every file on disk), so a file that fits as recorded fits. Otherwise the need is not
            # determinable, unless even the stated parameters at 32 bits (the smallest need consistent with the
            # record) do not fit.
            p = (self.meta.get(mid) or {}).get("p")
            if p and f["mem"] is not None and f["disk"] is not None:
                f["need"] = f["mem"] - f["disk"] + p * 32 / 8 / 1e9
                if self.cfg.status(f["need"]) == "no":
                    return "no", "implausible size, no fit at 32 bits"
            f["need"] = None
            return "undet", "implausible size"
        if f["orig"] and f["qbits"] and f["bits"] < 0.5 * float(f["qbits"]) and not f["synth"]:
            return "undet", "file incomplete"    # file bytes < half the parameters at native precision
        mid_ = met["m"]["id"]
        if sc["lc"] and mid_ in LC_CTX:
            ctx = LC_CTX[mid_]
            if max([g["ctx"] or 0 for g in fl] or [0]) < LC_WINDOW:
                return "no", "window"
            kv = self.kv4k(fl)
            if kv is None or f["disk"] is None:
                return "undet", "architecture unknown"
            need = f["disk"] + self.cfg.oh.get(f["area"], 0.5) + kv * ctx / 4096 + max(0, ctx - 4096) * UBATCH * 2 / 1e9
            f["need"] = need
            return self.cfg.status(need), "ctx"
        if sc["mm"] and f["qm"] == "gguf" and area in ENC_AREAS and not f["synth"] and f["fit"] in FEASIBLE:
            p, qb = (self.meta.get(mid) or {}).get("p"), f["qbits"]
            if p and qb and f["disk"] and f["mem"] is not None:
                miss = p - f["disk"] * 1e9 * 8 / qb
                if miss > 0.05 * p:
                    f["need"] = f["mem"] + miss * 2 / 1e9
                    return self.cfg.status(f["need"]), "encoder added"
        return (f["fit"] if f["fit"] in ("fits", "tight", "no") else "undet"), "record"

    def credit(self, mid, met, sc):
        """(lower file, upper file) that fit and can do the task, or None; 'undet' if the only obstacle is an
        undeterminable memory need."""
        fl = self.model_files(mid, sc)
        ok = FEASIBLE - ({"tight"} if sc["strict"] else set())
        st = [(f, *self.file_status(f, fl, met, sc, mid)) for f in fl]
        orig_ok = any(f["orig"] and s in ok for f, s, _ in st)
        lo = next((f for f, s, _ in st if f["orig"] and s in ok), None)
        ups = [f for f, s, _ in st if s in ok and (f["qm"] != "torch_dynamic" or orig_ok)]
        up = max(ups, key=lambda f: (f["bits"], not f["synth"])) if ups else None
        undet = up is None and any(s == "undet" for _, s, _ in st)
        return lo, up, undet

    # ---------------------------------------------------------------- one scenario
    def run(self, sc):
        rows = []
        for met in self.metrics:
            m = met["m"]
            hib, kind = m.get("higher_is_better", True), m.get("kind")
            sg = 1 if hib else -1
            pts = [dict(x) for x in met["pts"] if not (sc["nopred"] and self.predicted(x["id"]))]
            if not pts:
                continue
            for x in pts:
                x["p"] = self.p_eff(x["id"], sc)
                x["pa"] = (self.meta.get(x["id"]) or {}).get("pa")
                x["vu"] = x["v"]
                if sc["gpqameas"] and m["id"] == GPQA and self.gpqa_meas and x["name"] == self.gpqa_meas[0]:
                    x["vu"] = self.gpqa_meas[1]
                lo, up, undet = self.credit(x["id"], met, sc)
                x["lof"], x["upf"], x["undet"] = lo, up, undet
                cand = sc["rule"] == "fit" or (x["p"] is not None and x["p"] <= EDGE_MAX_PARAMS)
                x["lo"] = cand and lo is not None
                x["up"] = cand and up is not None
            top = max(pts, key=lambda x: (sg * x["v"], -(x["p"] or 1e15)))
            ref_fits = top["upf"] is not None
            ref_undet = not ref_fits and top["undet"]

            def best(flag, key="v"):
                c = [x for x in pts if x[flag]]
                return max(c, key=lambda x: sg * x[key]) if c else None
            bl, bu = best("lo"), best("up", "vu")
            vals = [x["v"] for x in pts]
            mn, mx = min(vals), max(vals)
            chance = CHANCE_EXTRA.get(m["id"])
            if chance is None and m.get("chance_floor") is not None:
                chance = 100.0 * m["chance_floor"]

            def ratio(x, key="v"):
                if x is None:
                    return None
                if kind == "arena_elo":   # expected win rate against the reference, percent (50 = parity)
                    w = 100 / (1 + 10 ** ((top["v"] - x[key]) / 400))
                    return min(100.0, 2 * w) if sc["arena_in_median"] else w   # round 1 pooled Eq. 1 (2x)
                return per_metric_score(x[key], top["v"], kind, hib)

            def cc(x, key="v"):
                if x is None:
                    return None
                if chance is None or kind == "arena_elo" or top["v"] <= chance:
                    return ratio(x, key)
                return max(0.0, min(100.0, 100 * (x[key] - chance) / (top["v"] - chance)))

            def rngs(x, key="v"):
                if x is None:
                    return None
                if mx == mn:
                    return 100.0
                return 100 * ((x[key] - mn) / (mx - mn) if hib else (mx - x[key]) / (mx - mn))
            if sc["rule"] == "cap":
                genuine = bool(top["p"] and top["p"] > BIG and bu is not None)
                if sc["dropreffit"] and ref_fits:
                    genuine = False
            else:
                genuine = bool(not ref_fits and not ref_undet and bu is not None)
                if sc["refbig"]:
                    genuine = genuine and bool(top["p"] and top["p"] > BIG)
            age_rel = months(top["rel"], self.snap) if top["rel"] else None
            age_score = months(top["asof"], self.snap) if top["asof"] else None
            dated = top["asof"] and top["asof"][:10] != self.snap.isoformat()
            age_ref = months(top["asof"], self.snap) if dated else age_rel
            rows.append(dict(
                sid=met["sid"], area=met["area"], metric=m["id"], kind=kind, hib=hib, n=len(pts), units=met["units"],
                top=top, bl=bl, bu=bu, ref_params=top["p"], ref_active=top["pa"], age_rel=age_rel,
                age_score=age_score, age_ref=age_ref, chance=chance,
                lo=ratio(bl), up=ratio(bu, "vu"), lo_cc=cc(bl), up_cc=cc(bu, "vu"), lo_rng=rngs(bl),
                up_rng=rngs(bu, "vu"), genuine=genuine, reflim=not any(x["p"] and x["p"] > BIG for x in pts),
                ref_fits=ref_fits, ref_undet=ref_undet, ref_fit_file=top["upf"]["id"] if top["upf"] else None,
                ref_fit_need=(top["upf"] or {}).get("mem"),
                elo_lo=None if bl is None or kind != "arena_elo" else bl["v"] - top["v"],
                elo_up=None if bu is None or kind != "arena_elo" else bu["vu"] - top["v"],
                lc_undet=sum(1 for x in pts if x["undet"]),
                lc_fit=sum(1 for x in pts if x["up"]) if m["id"] in LC_CTX else None,
                arena=kind == "arena_elo", pts=pts))
        return rows


def in_median(o, sc=None):
    return o["genuine"] and (not o["arena"] or (sc or {}).get("arena_in_median"))


def summary(rows, sc, rng=None):
    """Group medians of the genuine comparisons: language (area text, arena out unless asked) vs every other area."""
    out = {}
    g = [o for o in rows if in_median(o, sc)]
    for field in ("up", "lo"):
        res = {}
        for grp, pred in (("lang", lambda o: o["area"] == "text"), ("nonlang", lambda o: o["area"] != "text")):
            xs = [o[field] for o in g if pred(o) and o[field] is not None]
            if not xs:
                continue
            if rng is not None:
                med, a, b, bs = boot_median(xs, rng)
                res[grp] = bs
                out[f"{grp}.{field}"] = (med, a, b, len(xs))
            else:
                out[f"{grp}.{field}"] = (float(np.median(xs)), None, None, len(xs))
        if f"lang.{field}" in out and f"nonlang.{field}" in out:
            d = out[f"lang.{field}"][0] - out[f"nonlang.{field}"][0]
            if rng is not None and "lang" in res and "nonlang" in res:
                db = res["lang"] - res["nonlang"]
                out[f"diff.{field}"] = (d, float(np.percentile(db, 2.5)), float(np.percentile(db, 97.5)))
            else:
                out[f"diff.{field}"] = (d, None, None)
    return out


def sign(d):
    return "none" if d is None or abs(d) < 0.5 else ("+" if d > 0 else "-")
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
    # with and without our own harness: a scored model counts as externally scored if it has a PUBLISHED score
    # (leaderboard or model card, after self-reported values are dropped); the rest have MEASURED scores only
    ext = {r["model_id"] for r in recs if r["model_id"] in sc and any(
        (v or {}).get("evidence_level") == "PUBLISHED" and (v or {}).get("value") is not None
        for v in (r.get("raw_scores") or {}).values())}
    nums.set("scored.ext.n", len(ext), "{:,}")
    nums.set("scored.ext.pct", 100 * len(ext) / len(edge))
    nums.set("scored.ext.pct1", 100 * len(ext) / len(edge), "{:.1f}")
    nums.set("scored.harnessonly.n", len(sc - ext), "{:,}")
    nums.set("scored.harnessonly.pct", 100 * len(sc - ext) / len(sc))
    report.append(f"scored edge models with a PUBLISHED score: {len(ext)} ({100 * len(ext) / len(edge):.1f}%); "
                  f"MEASURED (our harness) only: {len(sc - ext)}")
    nums.set("scored.raw.n", len(raw), "{:,}")
    nums.set("scored.raw.pct", 100 * len(raw) / len(edge))
    report.append(f"scored edge models (norm_score def): {len(sc)}/{len(edge)} = {100 * len(sc) / len(edge):.1f}%;"
                  f" any raw MEASURED/PUBLISHED score: {len(raw)} ({100 * len(raw) / len(edge):.1f}%)")
    return edge, sc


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



def main_table(cap, fit, path, src):
    """Main-text Table 1: every metric that is a genuine comparison under either rule, with both rules' bounds.
    The arena is listed last, on its own scale (expected win rate against the reference, %)."""
    def f(x):
        return "--" if x is None else f"{x:.0f}"

    def size(o):
        p, pa = o["ref_params"], o["ref_active"]
        if not p:
            return "?"
        s = f"{p / 1e9:.0f}" if p >= 9.5e9 else f"{p / 1e9:.1f}"
        if pa and pa < 0.8 * p:
            s += f"/{pa / 1e9:.0f}"
        return s
    F = {o["metric"]: o for o in fit}
    keep = [o for o in cap if (o["genuine"] or F[o["metric"]]["genuine"]) and not o["arena"]]
    L = [f"% Generated by paper-nmi/reach_bounds.py from {src}. Do not edit.",
         r"\begin{tabular}{@{}llp{2.3cm}rrrrrrrr@{}}", r"\toprule",
         r" & & & & & & \multicolumn{2}{c}{$\leq$10B cap} & \multicolumn{2}{c}{Fit alone} & \\",
         r"\cmidrule(lr){7-8}\cmidrule(lr){9-10}",
         r"Task & Metric & Reference & B & Age & $n$ & Lower & Upper & Lower & Upper & Ref.\ fits \\", r"\midrule"]

    def cell(o, side):
        if not o["genuine"]:
            return "(" + f(o[side]) + ")"
        return f(o[side])
    for i, (lab, grp) in enumerate((("Language", [o for o in keep if o["area"] == "text"]),
                                    ("Other", [o for o in keep if o["area"] != "text"]))):
        if i:
            L.append(r"\midrule")
        L.append(r"\multicolumn{11}{@{}l}{\emph{" + lab + r"}} \\")
        for o in sorted(grp, key=lambda o: (o["sid"], -(o["up"] or 0))):
            g = F[o["metric"]]
            name = SHORT.get(o["metric"], o["metric"]) + (r"$^\dagger$" if o["metric"] == GPQA else "")
            L.append(" & ".join([esc(task_name(o["sid"])), name.replace("_", r"\_"),
                                 esc(short_ref(o["top"]["name"])), size(o),
                                 "--" if o["age_ref"] is None else str(o["age_ref"]), str(o["n"]),
                                 cell(o, "lo"), cell(o, "up"), cell(g, "lo"), cell(g, "up"),
                                 "yes" if o["ref_fits"] else "no"]) + r" \\")
    A = next((o for o in cap if o["arena"]), None)
    if A is not None:
        g = F[A["metric"]]
        L.append(r"\midrule")
        L.append(r"\multicolumn{11}{@{}l}{\emph{Rating (not in medians): expected win rate vs.\ reference, \%}} \\")
        L.append(" & ".join(["chat", "LMArena text", esc(short_ref(A["top"]["name"])), size(A),
                             "--" if A["age_ref"] is None else str(A["age_ref"]), str(A["n"]),
                             f(A["lo"]), f(A["up"]), f(g["lo"]), f(g["up"]), "yes" if A["ref_fits"] else "no"]) + r" \\")
    L += [r"\bottomrule", r"\end{tabular}"]
    path.write_text("\n".join(L) + "\n")


def rules_table(cap, fit, path, src):
    """SI: every metric under both rules, with the crediting file and why a metric is or is not genuine."""
    def f(x):
        return "--" if x is None else f"{x:.0f}"
    F = {o["metric"]: o for o in fit}
    L = [f"% Generated by paper-nmi/reach_bounds.py from {src}. Do not edit.",
         r"\begin{tabular}{@{}llrrrrrrcccl@{}}", r"\toprule",
         r" & & \multicolumn{2}{c}{Ref.\ B} & \multicolumn{2}{c}{$\leq$10B cap} & \multicolumn{2}{c}{Fit alone} & "
         r"\multicolumn{3}{c}{Genuine / ref.\ fits} & \\",
         r"\cmidrule(lr){3-4}\cmidrule(lr){5-6}\cmidrule(lr){7-8}\cmidrule(lr){9-11}",
         r"Task & Metric & Total & Act. & Lower & Upper & Lower & Upper & Cap & Fit & Ref. & Upper pick (fit alone) \\",
         r"\midrule"]
    for o in sorted(cap, key=lambda o: (o["area"] != "text", o["sid"], o["metric"])):
        g = F[o["metric"]]
        pick = "--"
        if g["bu"] is not None:
            fid = g["bu"]["upf"]["id"].split("::")[-1]
            pick = short_ref(g["bu"]["name"], 22) + " " + fid.replace("-extrapolated", "*")
        pa = o["ref_active"]
        L.append(" & ".join([esc(TASK_SHORT.get(o["sid"], o["sid"].split(".", 1)[1].replace("_", " "))),
                             esc(SHORT.get(o["metric"], o["metric"])),
                             "?" if not o["ref_params"] else f"{o['ref_params'] / 1e9:.1f}",
                             "" if not pa or not o["ref_params"] or pa >= 0.8 * o["ref_params"] else f"{pa / 1e9:.1f}",
                             f(o["lo"]), f(o["up"]), f(g["lo"]), f(g["up"]),
                             "yes" if o["genuine"] else "", "yes" if g["genuine"] else "",
                             "yes" if o["ref_fits"] else "", r"\texttt{" + esc(pick) + "}"]) + r" \\")
    L += [r"\bottomrule", r"\end{tabular}"]
    path.write_text("\n".join(L) + "\n")


SENS = [("main", "Main (fits or tight; long context at 128k; task-capable files; arena apart)", {}),
        ("nogpqa", "GPQA Diamond left out", {}),
        ("gpqameas", "GPQA pick re-scored with the companion's measured 4-bit run", dict(gpqameas=True)),
        ("strict", "Strict fit (``fits'' only, 10\\% memory reserve)", dict(strict=True)),
        ("nopred", "Models with a predicted parameter count left out", dict(nopred=True)),
        ("p80", "Predicted parameter counts $\\times$0.8", dict(pmult=0.8)),
        ("p120", "Predicted parameter counts $\\times$1.2", dict(pmult=1.2)),
        ("x", "References that fit 16\\,GB dropped (cap rule only)", dict(dropreffit=True)),
        ("big", "References above 10B only (fit rule only)", dict(refbig=True)),
        ("nosynth", "Extrapolated (\\lev{predicted}) GGUF files left out (fit rule only)", dict(synth=False)),
        ("asis", "Known snapshot defects not corrected (sizes over 33 bits per weight, unlinked fp8/nvfp4 files)",
         dict(defects=False)),
        ("legacy", "Round-1 definitions (4k context, any file, arena pooled as 2$\\times$win rate)",
         dict(lc=False, mm=False, wan=False, arena_in_median=True))]


def sens_table(S, path, src):
    def f(x):
        return "--" if x is None else f"{x:.0f}"

    def d(x):
        return "--" if x is None else f"{x:+.0f}"
    L = [f"% Generated by paper-nmi/reach_bounds.py from {src}. Do not edit.",
         r"\begin{tabular}{@{}p{5.6cm}rrrrrrrr@{}}", r"\toprule",
         r" & \multicolumn{4}{c}{$\leq$10B cap} & \multicolumn{4}{c}{Fit alone} \\",
         r"\cmidrule(lr){2-5}\cmidrule(lr){6-9}",
         r"Variant & $n$ & Lang. & Other & Diff. & $n$ & Lang. & Other & Diff. \\", r"\midrule"]
    for key, lab, _ in SENS:
        cells = []
        for rule in ("cap", "fit"):
            s = S.get((rule, key))
            if s is None:
                cells += ["", "", "", ""]
                continue
            nl = (s.get("lang.up") or (None, None, None, 0))[3]
            no = (s.get("nonlang.up") or (None, None, None, 0))[3]
            cells += [f"{nl}/{no}", f((s.get("lang.up") or [None])[0]), f((s.get("nonlang.up") or [None])[0]),
                      d((s.get("diff.up") or [None])[0])]
        L.append(lab + " & " + " & ".join(cells) + r" \\")
    L += [r"\bottomrule", r"\end{tabular}"]
    path.write_text("\n".join(L) + "\n")


def changes_table(legacy, cap, fit, path, src):
    """SI: per metric, what the round-2 corrections changed against the round-1 definitions (cap rule)."""
    def f(x):
        return "--" if x is None else f"{x:.0f}"
    Lg = {o["metric"]: o for o in legacy}
    F = {o["metric"]: o for o in fit}
    L = [f"% Generated by paper-nmi/reach_bounds.py from {src}. Do not edit.",
         r"\begin{tabular}{@{}lrrrrl@{}}", r"\toprule",
         r" & \multicolumn{2}{c}{Round 1} & \multicolumn{2}{c}{Now ($\leq$10B cap)} & \\",
         r"\cmidrule(lr){2-3}\cmidrule(lr){4-5}",
         r"Metric & Lower & Upper & Lower & Upper & Upper pick now (was) \\", r"\midrule"]
    n = 0
    for o in sorted(cap, key=lambda o: (o["area"] != "text", o["sid"], o["metric"])):
        a = Lg.get(o["metric"])
        if a is None:
            continue
        lo0, up0 = a["lo"], a["up"]
        pick0 = a["bu"]["upf"]["id"].split("/")[-1] if a["bu"] else "--"
        pick1 = o["bu"]["upf"]["id"].split("/")[-1] if o["bu"] else "--"
        same = (f(lo0) == f(o["lo"]) and f(up0) == f(o["up"]) and pick0 == pick1 and o["metric"] != ARENA)
        if same:
            continue
        n += 1
        L.append(" & ".join([esc(SHORT.get(o["metric"], o["metric"])), f(lo0), f(up0), f(o["lo"]), f(o["up"]),
                             r"\texttt{" + esc(pick1) + "} (" + r"\texttt{" + esc(pick0) + "})"]) + r" \\")
    L += [r"\bottomrule", r"\end{tabular}"]
    path.write_text("\n".join(L) + "\n")
    return n


def bounds_json(cap, fit, path):
    F = {o["metric"]: o for o in fit}
    out = []
    for o in cap:
        g = F[o["metric"]]
        out.append(dict(sid=o["sid"], task=task_name(o["sid"]), area=o["area"], metric=o["metric"],
                        metric_label=SHORT.get(o["metric"], o["metric"]), n=o["n"], lower=o["lo"], upper=o["up"],
                        fit_lower=g["lo"], fit_upper=g["up"], scale="win_rate_pct" if o["arena"] else "ratio_pct",
                        elo_gap_upper=o["elo_up"], fit_elo_gap_upper=g["elo_up"],
                        reference=o["top"]["name"], ref_params_b=None if not o["ref_params"] else o["ref_params"] / 1e9,
                        ref_active_b=None if not o["ref_active"] else o["ref_active"] / 1e9,
                        ref_age_months=o["age_ref"], genuine=o["genuine"], fit_genuine=g["genuine"],
                        reference_limited=o["reflim"], larger_scored=not o["reflim"], ref_fits=o["ref_fits"],
                        long_context=o["metric"] in LC_CTX, upper_file=o["bu"]["upf"]["id"] if o["bu"] else None,
                        fit_upper_file=g["bu"]["upf"]["id"] if g["bu"] else None))
    path.write_text(json.dumps(out, indent=1) + "\n")


def acl_values():
    t = (HERE / "acl_cited.tex").read_text()
    return dict(re.findall(r"\\AtlasSet\{([^}]*)\}\{(.*)\}\s*$", t, re.M))


def num(s):
    return float(str(s).replace("$", "").replace("\u2212", "-").replace(",", ""))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--atlas", default=str(ROOT / "snapshots/2026-12.2/atlas-2026-12.2.json"))
    ap.add_argument("--out", default=str(HERE / "generated"))
    a = ap.parse_args(argv)
    atlas, n_unused = load(a.atlas)
    built = str(atlas.get("generated_at", ""))[:10]
    snap = date.fromisoformat(built)
    subs = taxonomy()
    nums, report = Nums(), []
    nums.set("atlas.version", str(atlas.get("atlas_version")))
    nums.set("unused.n", n_unused, "{:,}")
    edge_set, scored_set = scored_share(copy.deepcopy(atlas), nums, report)   # before hand resolution, as in edge_data
    nums.set("handresolved.n", hand_resolution(atlas, subs), "{:d}")
    freshness(atlas, nums, built, report)

    # GPQA: the companion's measured 4-bit run of the 16 GB pick (paper-nmi/acl_cited.tex)
    acl = acl_values()
    gq_model = acl["nmi.acl.proto.model"]
    gq_q8 = num(acl["nmi.acl.proto.q8.forced"])
    gq_q4 = gq_q8 + num(acl["nmi.acl.proto.forced"])
    gq_pub = num(acl["nmi.acl.proto.pub"])
    E = Engine(atlas, subs, snap, gpqa_meas=(gq_model, gq_q4))
    cfg = E.cfg
    S, R = {}, {}
    for rule in ("cap", "fit"):
        for key, _, kw in SENS:
            if (key == "x" and rule == "fit") or (key in ("big", "nosynth") and rule == "cap"):
                continue
            sc = scen(rule=rule, **kw)
            rows = E.run(sc)
            if key == "nogpqa":
                rows = [dict(o, genuine=False) if o["metric"] == GPQA else o for o in rows]
            R[(rule, key)] = rows
            rng = np.random.default_rng(SEED)
            S[(rule, key)] = summary(rows, sc, rng if key == "main" else None)
    cap, fit = R[("cap", "main")], R[("fit", "main")]
    for o in cap:
        if len({u for u in o["units"] if u in TO_PCT}) > 1:
            report.append(f"note: {o['metric']} mixes units {sorted(map(str, o['units']))} (converted to percent)")

    # ---- reproduction check of the round-1 numbers (legacy definitions, arena out, as the old 'noarena' set)
    lg = [o for o in R[("cap", "legacy")] if o["genuine"] and not o["arena"]]
    for grp, pred in (("text", lambda o: o["area"] == "text"), ("nontext", lambda o: o["area"] != "text")):
        xs = [o["up"] for o in lg if pred(o)]
        report.append(f"legacy check (round-1 noarena up {grp}): {np.median(xs):.1f} (n={len(xs)})")

    # ---- the two rules: headline keys
    nums.set("tier.usable", cfg.usable, "{:.0f}")
    nums.set("tier.fitsgb", cfg.frac * cfg.usable, "{:.1f}")
    for rule in ("cap", "fit"):
        s = S[(rule, "main")]
        for grp in ("lang", "nonlang"):
            for field in ("up", "lo"):
                v = s.get(f"{grp}.{field}")
                if v:
                    k = f"g.{rule}.{grp}.{field}"
                    nums.set(k, v[0])
                    nums.set(k + ".cilo", v[1])
                    nums.set(k + ".cihi", v[2])
                    nums.set(k + ".n", v[3], "{:d}")
        for field in ("up", "lo"):
            v = s.get(f"diff.{field}")
            if v:
                nums.set(f"g.{rule}.diff.{field}", v[0], "{:+.0f}")
                nums.set(f"g.{rule}.diff.{field}.abs", abs(v[0]))
                nums.set(f"g.{rule}.diff.{field}.cilo", v[1], "{:+.0f}")
                nums.set(f"g.{rule}.diff.{field}.cihi", v[2], "{:+.0f}")
                nums.set(f"g.{rule}.sign.{field}", sign(v[0]))
        rows = R[(rule, "main")]
        g = [o for o in rows if in_median(o)]
        nums.set(f"g.{rule}.n", len(g), "{:d}")
        nums.set(f"g.{rule}.names.lang", ", ".join(SHORT[o["metric"]] for o in g if o["area"] == "text") or "none")
        nums.set(f"g.{rule}.names.nonlang", ", ".join(SHORT[o["metric"]] for o in g if o["area"] != "text") or "none")
        for key, _, _ in SENS[1:]:
            s2 = S.get((rule, key))
            if not s2:
                continue
            for grp in ("lang", "nonlang"):
                v = s2.get(f"{grp}.up")
                if v:
                    nums.set(f"g.{rule}.{key}.{grp}.up", v[0])
                    nums.set(f"g.{rule}.{key}.{grp}.up.n", v[3], "{:d}")
                v = s2.get(f"{grp}.lo")
                if v:
                    nums.set(f"g.{rule}.{key}.{grp}.lo", v[0])
            v = s2.get("diff.up")
            if v:
                nums.set(f"g.{rule}.{key}.diff.up", v[0], "{:+.0f}")
                nums.set(f"g.{rule}.{key}.sign.up", sign(v[0]))
            else:
                nums.set(f"g.{rule}.{key}.sign.up", "none")
    # sign stability: the editor's rule (both edge rules, upper bound), and across every variant
    sig = {rule: sign((S[(rule, "main")].get("diff.up") or [None])[0]) for rule in ("cap", "fit")}
    stable = sig["cap"] == sig["fit"] and sig["cap"] != "none"
    nums.set("g.signstable", "yes" if stable else "no")
    sig_lo = {rule: sign((S[(rule, "main")].get("diff.lo") or [None])[0]) for rule in ("cap", "fit")}
    nums.set("g.signstable.lo", "yes" if sig_lo["cap"] == sig_lo["fit"] and sig_lo["cap"] != "none" else "no")
    sig_s = {rule: sign((S[(rule, "strict")].get("diff.up") or [None])[0]) for rule in ("cap", "fit")}
    nums.set("g.signstable.strict", "yes" if sig_s["cap"] == sig_s["fit"] and sig_s["cap"] != "none" else "no")
    allsig = {k: sign((v.get("diff.up") or [None])[0]) for k, v in S.items() if k[1] != "legacy"}
    nums.set("g.signstable.all", "yes" if len(set(allsig.values())) == 1 and "none" not in allsig.values() else "no")
    nums.set("g.signs.plus.n", sum(1 for v in allsig.values() if v == "+"), "{:d}")
    nums.set("g.signs.minus.n", sum(1 for v in allsig.values() if v == "-"), "{:d}")
    nums.set("g.signs.n", len(allsig), "{:d}")
    for rule in ("cap", "fit"):
        nums.set(f"g.{rule}.signstable.variants",
                 "yes" if len({v for k, v in allsig.items() if k[0] == rule}) == 1 else "no")
    report.append(f"SIGN (lang - nonlang, upper): cap {sig['cap']}, fit {sig['fit']} -> stable={stable}; "
                  f"lower: {sig_lo}; all variants: {allsig}")

    # ---- arena apart: Elo gap and expected win rate against the reference
    for rule, rows in (("cap", cap), ("fit", fit)):
        A = next((o for o in rows if o["arena"]), None)
        if A is None:
            continue
        nums.set("arena.ref", A["top"]["name"])
        nums.set("arena.ref.elo", A["top"]["v"], "{:.0f}")
        for side, x, gap in (("up", A["bu"], A["elo_up"]), ("lo", A["bl"], A["elo_lo"])):
            if x is None:
                continue
            nums.set(f"arena.{rule}.{side}.elo", gap, "{:+.0f}")
            nums.set(f"arena.{rule}.{side}.elo.abs", abs(gap))
            nums.set(f"arena.{rule}.{side}.win", A[side], "{:.0f}")
            nums.set(f"arena.{rule}.{side}.model", x["name"])
        nums.set(f"arena.{rule}.genuine", "yes" if A["genuine"] else "no")

    # ---- long context at the benchmark's context
    nums.set("lc.ctx", 131072, "{:,}")
    nums.set("lc.window", LC_WINDOW, "{:,}")
    for o in cap:
        if o["metric"] in LC_CTX:
            k = o["metric"].replace("_", "")
            g = next(x for x in fit if x["metric"] == o["metric"])
            nums.set(f"lc.{k}.cap.fit.n", o["lc_fit"], "{:d}")
            nums.set(f"lc.{k}.fit.fit.n", g["lc_fit"], "{:d}")
            nums.set(f"lc.{k}.undet.n", o["lc_undet"], "{:d}")
            nums.set(f"lc.{k}.scored.n", o["n"], "{:d}")
            if o["bu"] is not None:   # the file that sets the upper bound at the benchmark context, and its margin
                fl = E.model_files(o["bu"]["id"], scen())
                f = o["bu"]["upf"]
                need = f["disk"] + cfg.oh.get(f["area"], 0.5) + E.kv4k(fl) * LC_CTX[o["metric"]] / 4096 \
                    + (LC_CTX[o["metric"]] - 4096) * UBATCH * 2 / 1e9
                nums.set(f"lc.{k}.pick", o["bu"]["name"])
                nums.set(f"lc.{k}.pick.file", f["id"].split("::")[-1].upper().replace("GGUF-", ""))
                nums.set(f"lc.{k}.pick.need", need, "{:.2f}")
                nums.set(f"lc.{k}.pick.margin", cfg.usable - need, "{:.2f}")
            leg = next(x for x in R[("cap", "legacy")] if x["metric"] == o["metric"])
            nums.set(f"lc.{k}.at4k.up", leg["up"])
            nums.set(f"lc.{k}.at4k.lo", leg["lo"])
            if leg["bl"] is not None:
                fl = E.model_files(leg["bl"]["id"], scen())
                kv = E.kv4k(fl)
                o0 = next((f for f in fl if f["orig"]), None)
                if kv is not None and o0 is not None and o0["disk"] is not None:
                    need = o0["disk"] + cfg.oh.get(o0["area"], 0.5) + kv * 32 + (131072 - 4096) * UBATCH * 2 / 1e9
                    nums.set(f"lc.{k}.at4k.lo.model", leg["bl"]["name"])
                    nums.set(f"lc.{k}.at4k.lo.need4k", o0["mem"], "{:.2f}")
                    nums.set(f"lc.{k}.at4k.lo.need128k", need, "{:.0f}")
    nums.set("lc.undet.n", sum(o["lc_undet"] for o in cap if o["metric"] in LC_CTX), "{:d}")
    nums.set("lc.nofit.names", ", ".join(SHORT[o["metric"]] for o in cap if o["metric"] in LC_CTX and o["bu"] is None)
             or "none")

    # ---- RULER 128k rests on a tight margin: group medians with RULER left out of the genuine set
    for rule in ("cap", "fit"):
        rows = [dict(o, genuine=False) if o["metric"] == "ruler_128k" else o for o in R[(rule, "main")]]
        s = summary(rows, scen(rule=rule))
        for grp in ("lang", "nonlang"):
            for field in ("up", "lo"):
                v = s.get(f"{grp}.{field}")
                if v:
                    nums.set(f"g.{rule}.noruler.{grp}.{field}", v[0])
                    nums.set(f"g.{rule}.noruler.{grp}.{field}.n", v[3], "{:d}")
        for field in ("up", "lo"):
            v = s.get(f"diff.{field}")
            if v:
                nums.set(f"g.{rule}.noruler.diff.{field}", v[0], "{:+.0f}")
                nums.set(f"g.{rule}.noruler.sign.{field}", sign(v[0]))
        report.append(f"without RULER ({rule}): " + "; ".join(f"{k}={v[0]:.1f}" for k, v in sorted(s.items())))

    # ---- known defects of the snapshot (SI errata): what the corrections change
    recs = [r for r in atlas["records"] if not r.get("hand_resolved")]
    bad = [r for r in recs if r["id"] in E.badsize]
    nums.set("defects.bpw.max", BPW_MAX, "{:.0f}")
    nums.set("defects.bpw.records", len(bad), "{:,}")
    nums.set("defects.bpw.edge", sum(1 for r in bad if r.get("role") == "edge"), "{:,}")
    nums.set("defects.bpw.ref", sum(1 for r in bad if r.get("role") == "reference"), "{:,}")
    nums.set("defects.bpw.models", len({r["model_id"] for r in bad}), "{:,}")
    nums.set("defects.bpw.scored", len({r["model_id"] for r in bad if any(
        (v or {}).get("evidence_level") in ("MEASURED", "PUBLISHED") for v in (r.get("raw_scores") or {}).values())}),
        "{:,}")
    for mid_, key in (("facebook/musicgen-medium", "musicgen"), ("DFloat11/Wan2.2-I2V-A14B-DF11", "df11")):
        r = next((r for r in bad if r["model_id"] == mid_), None)
        if r is not None:
            nums.set(f"defects.{key}.bpw", r["bits_per_weight"], "{:.1f}")
            nums.set(f"defects.{key}.disk", r["disk_gb"], "{:.2f}")
            nums.set(f"defects.{key}.params", (r.get("params_total") or 0) / 1e9, "{:.3g}")
    # the catalog counts keep these models: share scored without the edge models a defect puts in the edge set
    sus = {r["model_id"] for r in bad if r["model_id"] in edge_set} | (set(E.variants) & edge_set)
    nums.set("defects.edge.suspect.n", len(sus), "{:d}")
    nums.set("defects.edge.suspect.scored", len(sus & scored_set), "{:d}")
    nums.set("defects.edge.variants.n", len(set(E.variants) & edge_set), "{:d}")
    nums.set("defects.bpw.edge.models", len({r["model_id"] for r in bad} & edge_set), "{:d}")
    nums.set("defects.scored.pct.without", 100 * len(scored_set - sus) / len(edge_set - sus), "{:.1f}")
    nums.set("defects.scored.pct.with", 100 * len(scored_set) / len(edge_set), "{:.1f}")
    # the report-only rule checks R9 (size plausibility) and R10 (precision-variant lineage) on the released file
    sys.path.insert(0, str(ROOT / "tools"))
    import check_snapshot_rules as CSR
    chk = CSR.check(json.loads(Path(a.atlas).read_text()))
    r9 = chk["R9_bits_per_weight_implausible"]
    nums.set("rule.R9.n", len(r9), "{:,}")
    nums.set("rule.R9.high", sum(1 for x in r9 if float(x.split(": ")[1].split()[0]) > CSR.MAX_BPW), "{:,}")
    nums.set("rule.R9.low", sum(1 for x in r9 if float(x.split(": ")[1].split()[0]) < CSR.MIN_BPW_ORIG), "{:,}")
    nums.set("rule.R10.n", len(chk["R10_precision_variant_unlinked"]), "{:,}")
    nums.set("defects.variants.n", len(E.variants), "{:d}")
    nums.set("defects.variants.names", ", ".join(sorted(v.split("/")[-1] for v in E.variants)))
    nums.set("defects.variants.files", sum(len(v) for v in E.linked.values()), "{:d}")
    for rule in ("cap", "fit"):
        A = {o["metric"]: o for o in R[(rule, "asis")]}
        gch, vch = [], []
        for o in R[(rule, "main")]:
            b = A.get(o["metric"])
            if b is None:
                continue
            if o["genuine"] != b["genuine"]:
                gch.append(SHORT[o["metric"]])
            elif (o["up"] is None) != (b["up"] is None) or (o["up"] is not None and abs(o["up"] - b["up"]) >= 0.5) \
                    or (o["lo"] is None) != (b["lo"] is None) or (o["lo"] is not None and abs(o["lo"] - b["lo"]) >= 0.5):
                vch.append(SHORT[o["metric"]])
        nums.set(f"defects.{rule}.genuine.changed", ", ".join(gch) or "none")
        nums.set(f"defects.{rule}.genuine.changed.n", len(gch), "{:d}")
        nums.set(f"defects.{rule}.values.changed", ", ".join(vch) or "none")
        nums.set(f"defects.{rule}.asis.n", sum(1 for o in R[(rule, "asis")] if in_median(o)), "{:d}")
        report.append(f"defect corrections ({rule}): genuine status changed {gch}; values changed {vch}")
    # cells of the main reading set by an extrapolated (PREDICTED) file under fit alone
    sy = [SHORT[o["metric"]] for o in fit if o["bu"] is not None and o["bu"]["upf"]["synth"]]
    sy_g = [SHORT[o["metric"]] for o in fit if in_median(o) and o["bu"] is not None and o["bu"]["upf"]["synth"]]
    nums.set("synth.sets.names", ", ".join(sy) or "none")
    nums.set("synth.sets.n", len(sy), "{:d}")
    nums.set("synth.sets.genuine.names", ", ".join(sy_g) or "none")
    nums.set("synth.sets.genuine.n", len(sy_g), "{:d}")
    report.append(f"fit-alone upper bounds set by extrapolated files: {sy} (genuine: {sy_g})")

    # ---- references that themselves fit (cap-rule genuine references)
    rf = [o for o in cap if o["genuine"] and o["ref_fits"]]
    nums.set("reffits.cap.n", len(rf), "{:d}")
    nums.set("reffits.cap.names", ", ".join(f"{SHORT[o['metric']]} ({short_ref(o['top']['name'], 30)})" for o in rf)
             or "none")
    for o in rf:
        k = o["metric"].replace("_", "")
        nums.set(f"reffits.{k}.need", o["ref_fit_need"], "{:.1f}")
        nums.set(f"reffits.{k}.file", (o["ref_fit_file"] or "").split("::")[-1].replace("-extrapolated", " (extrapolated)"))
    # cap-rule references that fit only at 4k (e.g. the RULER reference), for the text
    leg_rf = [o for o in R[("cap", "legacy")] if o["genuine"] and o["ref_fits"]]
    nums.set("reffits.at4k.names", ", ".join(short_ref(o["top"]["name"], 30) for o in leg_rf) or "none")
    nums.set("reffits.at4k.n", len(leg_rf), "{:d}")

    # ---- GPQA: measured vs published
    gp = next((o for o in cap if o["metric"] == GPQA), None)
    if gp is not None:
        ref = gp["top"]["v"]
        nums.set("gpqa.ref", ref, "{:.1f}")
        nums.set("gpqa.meas.q4", gq_q4, "{:.1f}")
        nums.set("gpqa.meas.q8", gq_q8, "{:.1f}")
        nums.set("gpqa.pub", gq_pub, "{:.1f}")
        nums.set("gpqa.meas.ratio", 100 * gq_q4 / ref)
        nums.set("gpqa.pub.ratio", 100 * gq_pub / ref)
        for rule in ("cap", "fit"):
            gm = next(o for o in R[(rule, "gpqameas")] if o["metric"] == GPQA)
            g0 = next(o for o in R[(rule, "main")] if o["metric"] == GPQA)
            nums.set(f"gpqa.{rule}.up", g0["up"])
            nums.set(f"gpqa.{rule}.up.model", g0["bu"]["name"] if g0["bu"] else "none")
            nums.set(f"gpqa.{rule}.meas.up", gm["up"])
            nums.set(f"gpqa.{rule}.meas.up.model", gm["bu"]["name"] if gm["bu"] else "none")

    # ---- task-capable files: what changed, and Wan2.1 Diffusers
    nomm = E.run(scen(mm=False))
    M0 = {o["metric"]: o for o in nomm}
    ch = []
    for o in cap:
        b = M0[o["metric"]]
        f0 = b["bu"]["upf"]["id"] if b["bu"] else None
        f1 = o["bu"]["upf"]["id"] if o["bu"] else None
        if f0 != f1 or (b["up"] is not None and o["up"] is not None and abs(b["up"] - o["up"]) >= 0.5) \
                or (b["up"] is None) != (o["up"] is None):
            ch.append((o, b, f0, f1))
            k = o["metric"].replace("_", "")
            nums.set(f"mm.{k}.up.before", b["up"])
            nums.set(f"mm.{k}.up.after", o["up"] if o["up"] is not None else "--")
            nums.set(f"mm.{k}.pick.before", (f0 or "none").split("/")[-1])
            nums.set(f"mm.{k}.pick.after", (f1 or "none").split("/")[-1])
            report.append(f"multimodal file rule: {o['metric']}: {b['up']} ({f0}) -> {o['up']} ({f1}); genuine {o['genuine']}")
    nums.set("mm.changed.n", len(ch), "{:d}")
    nums.set("mm.changed.names", ", ".join(SHORT[o["metric"]] for o, *_ in ch) or "none")
    nogguf = sum(1 for fl in E.files.values() for f in fl if f["qm"] == "gguf" and f["area"] in NOGGUF_AREAS)
    nums.set("mm.gguf.nocredit.files", nogguf, "{:,}")
    for mid, (m0, f0, m1, f1, sib) in E.diffusers.items():
        k = mid.split("/")[-1].replace(".", "").replace("-", "").lower()
        nums.set(f"diffusers.{k}.need.before", m0, "{:.2f}")
        nums.set(f"diffusers.{k}.need.after", m1, "{:.2f}")
        nums.set(f"diffusers.{k}.fit.after", f1)
        report.append(f"Diffusers total: {mid} {m0} ({f0}) -> {m1} ({f1}) from {sib}")
    nums.set("diffusers.n", len(E.diffusers), "{:d}")

    # ---- predicted parameter counts
    edge_pred = {r["model_id"] for r in atlas["records"] if r.get("role") == "edge" and r.get("quant_method") == "none"
                 and E.predicted(r["model_id"])}
    ref_pred = {r["model_id"] for r in atlas["records"] if r.get("role") == "reference"
                and r.get("quant_method") == "none" and E.predicted(r["model_id"])}
    nums.set("pred.edge.n", len(edge_pred), "{:,}")
    nums.set("pred.ref.n", len(ref_pred), "{:,}")
    for rule in ("cap", "fit"):
        base = {o["metric"]: o for o in R[(rule, "main")]}
        flips, pickch = [], []
        for key in ("nopred", "p80", "p120"):
            for o in R[(rule, key)]:
                b = base.get(o["metric"])
                if b is None:
                    continue
                if o["genuine"] != b["genuine"]:
                    flips.append(f"{SHORT[o['metric']]} ({key})")
                if in_median(o) and ((o["up"] is None) != (b["up"] is None) or (
                        o["up"] is not None and abs(o["up"] - b["up"]) >= 0.5)):
                    pickch.append(f"{SHORT[o['metric']]} ({key})")
        for o in R[(rule, "nopred")]:
            b = base.get(o["metric"])
            if b is not None and o["genuine"] != b["genuine"]:
                k = o["metric"].replace("_", "")
                nums.set(f"pred.{rule}.nopred.{k}.ref", o["top"]["name"])
                nums.set(f"pred.{rule}.nopred.{k}.ref.b", (o["ref_params"] or 0) / 1e9, "{:.1f}")
                nums.set(f"pred.{rule}.nopred.{k}.up", o["up"])
                nums.set(f"pred.{rule}.nopred.{k}.was.ref", b["top"]["name"])
        nums.set(f"pred.{rule}.genuine.flips.n", len(flips), "{:d}")
        nums.set(f"pred.{rule}.genuine.flips", ", ".join(flips) or "none")
        nums.set(f"pred.{rule}.value.changes", ", ".join(sorted(set(pickch))) or "none")
        report.append(f"predicted params ({rule}): genuine flips {flips}; value changes {sorted(set(pickch))}")
    # genuine comparisons that rest on a predicted count (reference or upper pick)
    for rule in ("cap", "fit"):
        rp = [SHORT[o["metric"]] for o in R[(rule, "main")] if in_median(o) and (
            E.predicted(o["top"]["id"]) or (o["bu"] and E.predicted(o["bu"]["id"])))]
        nums.set(f"pred.{rule}.genuine.restson", ", ".join(rp) or "none")
        nums.set(f"pred.{rule}.genuine.restson.n", len(rp), "{:d}")

    # ---- per-metric keys under both rules
    for rule, rows in (("cap", cap), ("fit", fit)):
        for o in rows:
            k = o["metric"].replace("_", "")
            nums.set(f"m.{k}.{rule}.lo", o["lo"])
            nums.set(f"m.{k}.{rule}.up", o["up"])
            nums.set(f"m.{k}.{rule}.genuine", "yes" if o["genuine"] else "no")
            if o["bu"] is not None:
                nums.set(f"m.{k}.{rule}.pick", o["bu"]["name"])
                nums.set(f"m.{k}.{rule}.pick.b", (o["bu"]["p"] or 0) / 1e9, "{:.1f}")
            nums.set(f"m.{k}.reffits", "yes" if o["ref_fits"] else "no")

    # ---- round-1 key names, recomputed under the corrected cap rule (arena out of the medians)
    strict = {o["metric"]: o for o in R[("cap", "strict")]}
    compat = []
    for o in cap:
        if o["arena"]:
            continue
        s_ = strict[o["metric"]]
        compat.append(dict(o, up_s=s_["up"], lo_s=s_["lo"]))
    rng = np.random.default_rng(SEED)
    nums.set("metrics.n", len(cap), "{:d}")
    nums.set("metrics.withupper.n", sum(1 for o in cap if o["bu"] is not None), "{:d}")
    nums.set("metrics.genuine.n", sum(1 for o in compat if o["genuine"]), "{:d}")
    nums.set("metrics.genuine.text.n", sum(1 for o in compat if o["genuine"] and o["area"] == "text"), "{:d}")
    nums.set("metrics.genuine.nontext.n", sum(1 for o in compat if o["genuine"] and o["area"] != "text"), "{:d}")
    nums.set("metrics.genuine.nolower.n", sum(1 for o in compat if o["genuine"] and o["bl"] is None), "{:d}")
    nofit = [o for o in cap if o["bu"] is None]
    nums.set("nofit.n", len(nofit), "{:d}")
    nums.set("nofit.names", ", ".join(SHORT.get(o["metric"], o["metric"]) for o in nofit))
    nums.set("genuine.n", sum(1 for o in compat if o["genuine"]), "{:d}")
    nums.set("reflim.nontext.n", sum(1 for o in cap if o["area"] != "text" and o["reflim"] and o["bu"] is not None
                                     and o["ref_fits"]), "{:d}")
    nums.set("reflim.n", sum(1 for o in cap if o["reflim"] and o["bu"] is not None), "{:d}")
    mid = [o for o in cap if not o["genuine"] and not o["reflim"] and o["bu"] is not None and not o["arena"]]
    nums.set("smallref.n", len(mid), "{:d}")
    nums.set("smallref.names", ", ".join(SHORT.get(o["metric"], o["metric"]) for o in mid))
    excl = [o for o in cap if o["bu"] is not None and not in_median(o)]
    nums.set("metrics.excluded.n", len(excl), "{:d}")
    nums.set("metrics.excluded.names", ", ".join(SHORT.get(o["metric"], o["metric"]) for o in excl))
    chs = sorted({(SHORT.get(o["metric"], o["metric"]), o["chance"]) for o in cap
                  if o["chance"] and o["kind"] != "arena_elo"}, key=lambda x: x[0].lower())
    nums.set("boot.B", B, "{:,}")
    nums.set("chance.n", len(chs), "{:d}")
    nums.set("chance.list", "; ".join(f"{n} {c:g}%" for n, c in chs))
    groups(compat, nums, rng, report)
    g = [o for o in compat if o["genuine"]]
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
    gf = [o for o in fit if in_median(o)]
    ar = [o["age_ref"] for o in gf if o["age_ref"] is not None]
    if ar:
        nums.set("g.fit.age.median", statistics.median(ar))
    ar = [o["age_ref"] for o in cap if in_median(o) and o["age_ref"] is not None]
    if ar:
        nums.set("g.cap.age.median", statistics.median(ar))

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    src = Path(a.atlas).name
    nums.write(out / "numbers_rb.tex", src)
    table(cap, out / "si_reach_bounds.tex", src)
    rules_table(cap, fit, out / "si_reach_rules.tex", src)
    sens_table(S, out / "si_reach_sens.tex", src)
    nch = changes_table(R[("cap", "legacy")], cap, fit, out / "si_reach_changes.tex", src)
    main_table(cap, fit, out / "tab_nmi_bounds.tex", src)
    bounds_json(cap, fit, out / "nmi_bounds.json")
    for rule, rows in (("cap", cap), ("fit", fit)):
        for o in sorted(rows, key=lambda o: (o["area"] != "text", o["sid"])):
            report.insert(0, f"[{rule}] {o['sid']:30s} {o['metric']:22s} n={o['n']:3d} ref={o['top']['name'][:26]:26s} "
                             f"{(o['ref_params'] or 0) / 1e9:6.1f}B lo={'--' if o['lo'] is None else round(o['lo'], 1)} "
                             f"up={'--' if o['up'] is None else round(o['up'], 1)} "
                             f"pick={(o['bu']['upf']['id'] if o['bu'] else '-')[:48]} genuine={o['genuine']} "
                             f"reffits={o['ref_fits']}")
    for k, s in sorted(S.items()):
        report.append(f"summary {k}: " + "; ".join(
            f"{kk}={vv[0]:.1f}" + (f"[{vv[1]:.0f},{vv[2]:.0f}]" if vv[1] is not None else "") +
            (f" n={vv[3]}" if len(vv) > 3 else "") for kk, vv in sorted(s.items())))
    print("\n".join(report))
    print(f"-> {out / 'numbers_rb.tex'} ({len(nums.v)} keys); changes table rows {nch}")


if __name__ == "__main__":
    main()
