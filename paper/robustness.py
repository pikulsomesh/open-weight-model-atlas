"""Measurement robustness of atlas rankings (paper Appendix "Robustness of rankings").

How much does the order of models in the atlas depend on choices and noise that a user does not see?
Every number here comes from data already in the repository; nothing is run again.

  R1 Benchmark items     paired bootstrap over the items of every MEASURED harness metric with per-item
                         files (data/measured/quality/items); parametric (binomial) bootstrap for
                         PUBLISHED accuracy metrics with a known item count, normal for LMArena from its CI.
  R2 Repeated runs       the three in-job repetitions of every speed row (values_raw); quality rows
                         that were run twice in different jobs.
  R3 Runner hardware     x64 between-host spread (the ubuntu-24.04 x64 label mixes CPU SKUs; each
                         speed row was measured on whichever host the job got), x64 vs arm64 vs
                         macOS arm64 for speed and for the quality metrics measured on several machines.
  R4 Reference model     composite sub-area scores and the order of metrics by edge gap under five
                         reference choices (best open, 2nd best, best commercially usable, mean of top 3,
                         best edge model).
  R5 Metric choice       rank agreement between two metrics of the same sub-area (or of the same models).

For each perturbation we report Kendall's tau-b against the unperturbed ranking, top-1 agreement (the
same model ranks first) and top-3 agreement (overlap of the top-3 sets, out of 3), always with a 95%
interval: percentiles over perturbation draws (R1-R3) or a bootstrap over models / metrics (R3-R5).
Rankings are over edge-role models (the atlas's benchmarked set) unless a section says otherwise.

Called from figures.py like analyses.run (shares Numbers, style and save); keys are prefixed "rob.".
Standalone:  python paper/robustness.py [--atlas site/data/atlas.json] [--out paper/generated]
"""
from __future__ import annotations

import csv
import gzip
import json
import math
import re
from collections import defaultdict
from pathlib import Path

import numpy as np

EDGE_ROLE = "edge"
HOST = "cpu_4c_16g"
FEASIBLE = {"fits", "tight"}
B = 1000            # bootstrap draws
SEED = 20261209
MIN_MODELS = 4      # a ranking needs at least this many models
MIN_PUBLISHED = 5   # leaderboard metrics with fewer edge models are left out (GPQA has 4 after self-reports go)
X64, ARM, MAC = "gh_ubuntu_x64_4c", "gh_ubuntu_arm64_4c", "gh_macos_arm64"
MACHINE_LABEL = {X64: "x64 (Linux)", ARM: "arm64 (Linux)", MAC: "arm64 (macOS)"}

LABEL = {"librispeech_clean_wer": "LibriSpeech WER", "rerank_ndcg10": "Rerank nDCG@10", "ade20k_miou": "ADE20K IoU*",
         "coco_box_miou": "COCO box IoU", "clipscore_parti": "CLIPScore (Parti)", "tts_utmos": "UTMOS",
         "tts_intel_wer": "TTS intellig. WER", "speaker_sim": "Speaker sim.", "clone_wer": "Clone WER",
         "clap_musiccaps": "CLAP (MusicCaps)", "lmarena_text": "LMArena text", "ifeval": "IFEval", "mmmu_val": "MMMU",
         "mathvista": "MathVista", "ocrbench": "OCRBench", "bigcodebench_complete": "BigCodeBench",
         "longbench_v2": "LongBench v2", "videomme": "Video-MME", "gpqa_diamond": "GPQA Diamond",
         "mteb_mean": "MTEB mean", "imagenet_top1": "ImageNet top-1", "vbench_total": "VBench",
         "t2i_arena": "T2I arena", "ruler_128k": "RULER 128k", "mmau": "MMAU", "voicebench": "VoiceBench",
         "omnibench": "OmniBench", "swebench_verified": "SWE-bench Ver.", "vbench_i2v": "VBench I2V"}
# Item counts of PUBLISHED accuracy benchmarks (official test/val sizes), for the binomial bootstrap.
N_ITEMS = {"ifeval": 541, "mmmu_val": 900, "mathvista": 1000, "ocrbench": 1000, "bigcodebench_complete": 1140,
           "longbench_v2": 503, "videomme": 2700, "gpqa_diamond": 198, "imagenet_top1": 50000, "mmau": 1000}
SPEED_GROUPS = [("llm", "tg128", "LLM decode (tg128)"), ("llm", "pp512", "LLM prefill (pp512)"),
                ("llm", "tg128@d4096", "LLM decode @4k ctx"), ("asr", "rtfx_600s_en", "ASR speed (RTFx)"),
                ("embed", "b32_128tok", "Embedding batch"), ("embed", "pp512", "Embedding (GGUF pp512)")]
QUALITY_ON_MACHINES = [("asr", "wer_librispeech_test_clean_200", "ASR WER (200 utt.)", False),
                       ("embed", "ndcg10_scifact_subset", "Embedding nDCG@10", True)]
REFS = [("best", "Best open (atlas)"), ("second", "2nd-best open"), ("commercial", "Best commercial"),
        ("top3", "Mean of top 3"), ("edge", "Best edge model")]


# --------------------------------------------------------------------------- rank statistics

def kendall_tau_b(x, y):
    """Kendall's tau-b (ties handled), O(n^2); no scipy in CI."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    n = len(x)
    if n < 2:
        return float("nan")
    i, j = np.triu_indices(n, 1)
    dx, dy = np.sign(x[i] - x[j]), np.sign(y[i] - y[j])
    s = float((dx * dy).sum())
    n1, n2 = float((dx != 0).sum()), float((dy != 0).sum())
    return s / math.sqrt(n1 * n2) if n1 and n2 else float("nan")


def topk(scores, k):
    """Indices of the k best (higher = better); ties broken by index for determinism."""
    s = np.asarray(scores, float)
    return set(np.lexsort((np.arange(len(s)), -s))[:k].tolist())


def compare(base, other):
    """(tau, top-1 same, top-3 overlap fraction) of two score vectors over the same models (higher = better)."""
    k = min(3, len(base))
    return (kendall_tau_b(base, other), float(topk(base, 1) == topk(other, 1)),
            len(topk(base, k) & topk(other, k)) / k)


def summarize(base, draws):
    """Stability of `base` under perturbation draws: median and 95% interval of tau, top-1 and top-3 rates."""
    res = np.array([compare(base, d) for d in draws])
    tau = res[:, 0][~np.isnan(res[:, 0])]
    return dict(n=len(base), tau=float(np.median(tau)), tau_lo=float(np.percentile(tau, 2.5)),
                tau_hi=float(np.percentile(tau, 97.5)), top1=float(res[:, 1].mean()), top3=float(res[:, 2].mean()))


def boot_pairs(a, b, rng, iters=B):
    """Agreement of two score vectors over the same models, with a bootstrap over models for the interval."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    t0, t1, t3 = compare(a, b)
    taus = []
    for _ in range(iters):
        ix = rng.integers(0, len(a), len(a))
        t = kendall_tau_b(a[ix], b[ix])
        if not math.isnan(t):
            taus.append(t)
    return dict(n=len(a), tau=t0, tau_lo=float(np.percentile(taus, 2.5)), tau_hi=float(np.percentile(taus, 97.5)),
                top1=t1, top3=t3)


# --------------------------------------------------------------------------- R1 benchmark items (MEASURED)

# Item files that are not independent executions: 46673673697 is a collect-only run (merge_runs=...) that
# re-exports earlier runs' items, and 46589346512 folded in 46551228644's finished models (merge_runs).
# Identical items between them are copies, not reproductions, so R2 ignores them.
COPY_RUNS = {"46673673697", "46589346512"}
FULL_PREC = ("original", "f32", "fp32", "bf16", "f16", "fp16")


def _item_stat(metric, field):
    """(value-of-items, higher_is_better, stratum key) for one per-item list."""
    if field in ("errors",):
        return None
    return {"librispeech_clean_wer": ("wer", False), "tts_intel_wer": ("wer", False), "clone_wer": ("wer", False),
            "rerank_ndcg10": ("ndcg10", True), "ade20k_miou": ("agg_iou", True), "coco_box_miou": ("iou", True),
            "clipscore_parti": ("clipscore", True), "tts_utmos": ("utmos", True), "speaker_sim": ("sim", True),
            "clap_musiccaps": ("clap", True)}.get(metric)


def load_items(root):
    """metric -> model_id -> {item id: item}, one full-precision record per model, latest file wins.
    Also returns run-to-run duplicates: metric -> model_id -> [per-file item dicts]."""
    files = sorted((root / "data/measured/quality/items").glob("*.jsonl.gz"))
    out, reps = defaultdict(dict), defaultdict(lambda: defaultdict(list))
    for f in files:
        seen_in_file = set()
        copy = any(c in f.name for c in COPY_RUNS)
        for line in gzip.open(f, "rt"):
            r = json.loads(line)
            mid, prec = r["model_id"], r["record_id"].split("::")[-1]
            if mid.startswith("_") or prec not in FULL_PREC:
                continue  # anchors (human audio, copy-source) and quantized variants
            for k, v in r.items():
                if not isinstance(v, list):
                    continue
                # TTS and clone files keep UTMOS / speaker similarity inside the WER items
                metrics = {"per_item": ("tts_utmos", "tts_intel_wer") if f.name.startswith("tts") else ("speaker_sim", "clone_wer"),
                           "tts_intel_wer": ("tts_utmos", "tts_intel_wer"), "clone_wer": ("speaker_sim", "clone_wer")}.get(k, (k,))
                for m in metrics:
                    items = {str(x.get("ds", "")) + "/" + str(x["id"]): x for x in v if not x.get("missing")}
                    out[m][mid] = items
                    if (m, mid) not in seen_in_file and not copy:
                        reps[m][mid].append((f.name, items))
                        seen_in_file.add((m, mid))
    return out, reps


def item_matrix(models, metric):
    """Common items x models arrays for a metric: (ids, model list, value matrix, word counts or None, strata)."""
    ids = sorted(set.intersection(*[set(v) for v in models.values()]))
    names = sorted(models)
    first = models[names[0]]
    if metric.endswith("wer"):
        err = np.array([[models[m][i]["errors"] for m in names] for i in ids], float)
        words = np.array([[models[m][i]["words"] for m in names] for i in ids], float)
        return ids, names, err, words
    key = _item_stat(metric, None)[0]
    val = np.array([[models[m][i][key] for m in names] for i in ids], float)
    return ids, names, val, None


def item_scores(val, words, ix, hib):
    """Per-model score from resampled item rows ix (higher = better after sign)."""
    if words is not None:
        s = val[ix].sum(0) / np.maximum(words[ix].sum(0), 1)
        return -s
    s = val[ix].mean(0)
    return s if hib else -s


def strata_of(ids):
    st = defaultdict(list)
    for k, i in enumerate(ids):
        st[i.split("/")[0]].append(k)
    return [np.array(v) for v in st.values()]


def item_bootstrap(items, rng):
    out = []
    for metric, models in sorted(items.items()):
        if len(models) < MIN_MODELS or _item_stat(metric, None) is None:
            continue
        key = "errors" if metric.endswith("wer") else _item_stat(metric, None)[0]
        models = {m: {i: x for i, x in v.items() if x.get(key) is not None} for m, v in models.items()}
        models = {m: v for m, v in models.items() if v}
        if len(models) < MIN_MODELS:
            continue
        ids, names, val, words = item_matrix(models, metric)
        hib = _item_stat(metric, None)[1]
        strata = strata_of(ids)
        if metric == "rerank_ndcg10":   # official value = macro mean over the two BEIR sets
            def score(ix_list):
                return np.mean([val[ix].mean(0) for ix in ix_list], 0)
            base = score(strata)
            draws = [score([s[rng.integers(0, len(s), len(s))] for s in strata]) for _ in range(B)]
        else:
            full = np.arange(len(ids))
            base = item_scores(val, words, full, hib)
            draws = [item_scores(val, words, rng.integers(0, len(ids), len(ids)), hib) for _ in range(B)]
        res = summarize(base, draws)
        ranks = np.array([np.argsort(np.argsort(-d)) for d in draws])  # 0 = best
        width = np.percentile(ranks, 97.5, 0) - np.percentile(ranks, 2.5, 0)
        best = names[int(np.argmax(base))]
        lo, med, hi = (np.percentile(ranks, q, 0) for q in (2.5, 50, 97.5))
        order = np.argsort(-base)
        res["ranks"] = [dict(model=names[i], rank=int(np.where(order == i)[0][0]) + 1, lo=float(lo[i]) + 1,
                             hi=float(hi[i]) + 1) for i in order]
        res.update(metric=metric, label=LABEL.get(metric, metric), items=len(ids), kind="items",
                   rank_width_median=float(np.median(width)), best=best,
                   best_share=float(np.mean([names[int(np.argmax(d))] == best for d in draws])))
        out.append(res)
    return out


# --------------------------------------------------------------------------- R1 published scores (parametric)

CI_RE = re.compile(r"95% CI \[([-\d.]+), ([-\d.]+)\]")


def published_rows(atlas):
    """metric -> model_id -> (value on a 0-100 or Elo scale, sd or None). Edge originals, leaderboard rows only."""
    out = defaultdict(dict)
    for r in atlas["records"]:
        if r.get("quant_method") != "none" or r.get("role") != EDGE_ROLE:
            continue
        for m, s in (r.get("raw_scores") or {}).items():
            if s.get("evidence_level") != "PUBLISHED" or s.get("value") is None:
                continue
            if (s.get("settings") or "").lower().startswith("self-reported"):
                continue
            v = float(s["value"]) * (100 if s.get("unit") == "fraction" else 1)
            sd = None
            mm = CI_RE.search(s.get("settings") or "")
            if mm:
                sd = (float(mm.group(2)) - float(mm.group(1))) / (2 * 1.96)
            out[m][r["model_id"]] = (v, sd, s.get("higher_is_better", True))
    return out


def parametric_bootstrap(pub, rng):
    out = []
    for metric, d in sorted(pub.items()):
        if len(d) < MIN_PUBLISHED:
            continue
        names = sorted(d)
        v = np.array([d[m][0] for m in names])
        hib = d[names[0]][2]
        if metric == "lmarena_text":
            sd = np.array([d[m][1] or 0.0 for m in names])
            draws = [v + rng.normal(0, 1, len(v)) * sd for _ in range(B)]
            kind, n_items = "arena CI", None
        elif metric in N_ITEMS and v.max() <= 100:
            n_items = N_ITEMS[metric]
            p = np.clip(v / 100, 0, 1)
            draws = [100 * rng.binomial(n_items, p) / n_items for _ in range(B)]
            kind = "binomial"
        else:
            continue
        sgn = 1 if hib else -1
        res = summarize(sgn * v, [sgn * x for x in draws])
        best = names[int(np.argmax(sgn * v))]
        res.update(metric=metric, label=LABEL.get(metric, metric), items=n_items, kind=kind, best=best,
                   best_share=float(np.mean([names[int(np.argmax(sgn * x))] == best for x in draws])))
        out.append(res)
    return out


# --------------------------------------------------------------------------- speed rows

def load_speed(root):
    rows = []
    for f in sorted((root / "bench/results").glob("*.csv")):
        if f.name == "calibration.csv":
            continue
        for r in csv.DictReader(f.open()):
            if r.get("status") != "ok" or not r.get("value_mean"):
                continue
            try:
                r["v"] = float(r["value_mean"])
                r["raw"] = [float(x) for x in (r.get("values_raw") or "").split(";") if x]
            except ValueError:
                continue
            r["key"] = r["model_id"] + "|" + (r.get("variant_file") or r.get("quant") or "")
            r["file"] = f.name
            rows.append(r)
    return rows


def higher_better(metric):
    return not re.search(r"(^s_|_s$|latency|wall|rtf$|wer)", metric) or metric in ("tok_s", "rtfx", "texts_s", "pairs_s", "images_s")


def speed_sign(metric):
    m = metric.lower()
    if m in ("tok_s", "rtfx", "texts_s", "pairs_s", "images_s", "items_s") or m.endswith("per_s"):
        return 1
    if m.startswith("s_") or m in ("rtf", "wer", "latency_ms", "ms", "s") or "latency" in m or "wall" in m:
        return -1
    return 1


def repeats(rows, rng):
    """R2: draw one of the in-job repetitions per key (x64 host rows; one row per key)."""
    out = []
    for task, test, label in SPEED_GROUPS:
        g = {}
        for r in rows:
            if r["task"] == task and r["test"] == test and r["machine_id"] == X64 and len(r["raw"]) >= 2:
                g.setdefault(r["key"], r)  # first (earliest file) row per key
        if len(g) < MIN_MODELS:
            continue
        keys = sorted(g)
        sgn = speed_sign(g[keys[0]]["metric"])
        base = sgn * np.array([g[k]["v"] for k in keys])
        raws = [np.array(g[k]["raw"]) for k in keys]
        draws = [sgn * np.array([x[rng.integers(0, len(x))] for x in raws]) for _ in range(B)]
        cv = [100 * np.std(x, ddof=1) / np.mean(x) for x in raws if np.mean(x) > 0]
        res = summarize(base, draws)
        res.update(group=label, cv_median=float(np.median(cv)))
        out.append(res)
    return out


def host_lottery(rows, rng):
    """R3a: keys measured on >=2 x64 CPU SKUs; base = median over SKUs, draw = one SKU per key at random
    (what a single atlas run does). Also SKU-vs-SKU rank agreement on shared keys."""
    out, pairs = [], []
    for task, test, label in SPEED_GROUPS:
        by = defaultdict(lambda: defaultdict(list))
        metric = None
        for r in rows:
            if r["task"] == task and r["test"] == test and r["machine_id"] == X64:
                by[r["key"]][r["cpu_model"]].append(r["v"])
                metric = r["metric"]
        multi = {k: {c: float(np.median(v)) for c, v in d.items()} for k, d in by.items() if len(d) >= 2}
        if len(multi) < MIN_MODELS:
            continue
        sgn = speed_sign(metric)
        keys = sorted(multi)
        base = sgn * np.array([np.median(list(multi[k].values())) for k in keys])
        vals = [list(multi[k].values()) for k in keys]
        draws = [sgn * np.array([v[rng.integers(0, len(v))] for v in vals]) for _ in range(B)]
        spread = [100 * (max(v) / min(v) - 1) for v in vals if min(v) > 0]
        res = summarize(base, draws)
        res.update(group=label, skus=len({c for k in keys for c in multi[k]}), spread_median=float(np.median(spread)))
        out.append(res)
        if (task, test) == ("llm", "tg128"):
            skus = sorted({c for k in keys for c in multi[k]})
            for i, a in enumerate(skus):
                for b in skus[i + 1:]:
                    common = [k for k in keys if a in multi[k] and b in multi[k]]
                    if len(common) >= 8:
                        p = boot_pairs([sgn * multi[k][a] for k in common], [sgn * multi[k][b] for k in common], rng)
                        p.update(a=a, b=b)
                        pairs.append(p)
    return out, pairs


def same_sku_reruns(rows, rng):
    """R2c: the same file measured again in a different job on the same x64 CPU SKU."""
    out = []
    for task, test, label in SPEED_GROUPS:
        by = defaultdict(lambda: defaultdict(list))
        metric = None
        for r in rows:
            if r["task"] == task and r["test"] == test and r["machine_id"] == X64:
                by[r["key"]][r["cpu_model"]].append((r["file"], r["v"]))
                metric = r["metric"]
        a, b = [], []
        for k, d in sorted(by.items()):
            for cpu, lst in sorted(d.items()):
                files = sorted({f for f, _ in lst})
                if len(files) >= 2:
                    a.append(np.median([v for f, v in lst if f == files[0]]))
                    b.append(np.median([v for f, v in lst if f == files[-1]]))
                    break
        if len(a) >= 8:
            sgn = speed_sign(metric)
            p = boot_pairs(sgn * np.array(a), sgn * np.array(b), rng)
            p.update(group=label, diff_median=float(np.median([100 * abs(x / y - 1) for x, y in zip(a, b)])))
            out.append(p)
    return out


def per_machine(rows, task, test):
    by = defaultdict(lambda: defaultdict(list))
    metric = None
    for r in rows:
        if r["task"] == task and r["test"] == test:
            by[r["machine_id"]][r["key"]].append(r["v"])
            metric = r["metric"]
    return {m: {k: float(np.median(v)) for k, v in d.items()} for m, d in by.items()}, metric


def cross_arch(rows, rng):
    """R3b: the same files on x64, arm64 Linux and macOS arm64 (speed), and quality measured on several machines."""
    out = []
    groups = [(t, s, lab, None) for t, s, lab in SPEED_GROUPS] + list(QUALITY_ON_MACHINES)
    for task, test, label, hib in groups:
        pm, metric = per_machine(rows, task, test)
        if metric is None:
            continue
        sgn = (1 if hib else -1) if hib is not None else speed_sign(metric)
        for a, b in ((X64, ARM), (X64, MAC), (ARM, MAC)):
            if a not in pm or b not in pm:
                continue
            common = sorted(set(pm[a]) & set(pm[b]))
            if len(common) < 8:
                continue
            p = boot_pairs([sgn * pm[a][k] for k in common], [sgn * pm[b][k] for k in common], rng)
            p.update(group=label, a=a, b=b, quality=hib is not None)
            if hib is not None:
                p["mad"] = float(np.median([abs(pm[a][k] - pm[b][k]) for k in common]))
            out.append(p)
    return out


def quality_reruns(reps, rng):
    """R2b: models whose quality harness ran in two different jobs (different hosts): score difference."""
    out = []
    for metric, d in sorted(reps.items()):
        diffs, a_s, b_s = [], [], []
        hib = (_item_stat(metric, None) or (None, True))[1]
        for mid, lst in d.items():
            if len(lst) < 2:
                continue
            (fa, ia), (fb, ib) = lst[0], lst[-1]
            fld = "errors" if metric.endswith("wer") else (_item_stat(metric, None) or ("",))[0]
            common = sorted(i for i in set(ia) & set(ib) if ia[i].get(fld) is not None and ib[i].get(fld) is not None)
            if not common:
                continue
            if metric.endswith("wer"):
                sa = 100 * sum(ia[i]["errors"] for i in common) / max(1, sum(ia[i]["words"] for i in common))
                sb = 100 * sum(ib[i]["errors"] for i in common) / max(1, sum(ib[i]["words"] for i in common))
            else:
                key = _item_stat(metric, None)[0]
                sa = float(np.mean([ia[i][key] for i in common]))
                sb = float(np.mean([ib[i][key] for i in common]))
            same = sum(ia[i] == ib[i] for i in common) / len(common)
            diffs.append((mid, sa, sb, same))
        if diffs:
            d_abs = [abs(x[1] - x[2]) for x in diffs]
            rec = dict(metric=metric, label=LABEL.get(metric, metric), n=len(diffs), max_abs=float(max(d_abs)),
                       median_abs=float(np.median(d_abs)), identical_items=float(np.mean([x[3] for x in diffs])))
            if len(diffs) >= MIN_MODELS:
                sg = 1 if hib else -1
                rec.update(boot_pairs([sg * x[1] for x in diffs], [sg * x[2] for x in diffs], rng))
            out.append(rec)
    return out


# --------------------------------------------------------------------------- R4 reference model / R5 metric choice

def per_metric_score(m, ref, kind, higher):
    """Same formula as figures.per_metric_score (05_normalization.md, ratio_v1)."""
    if m is None or ref is None:
        return None
    if kind == "arena_elo":
        s = 200 / (1 + 10 ** ((ref - m) / 400))
    elif higher:
        s = 100 * m / ref if ref else None
    else:
        s = 100.0 if m == 0 else 100 * ref / m
    return None if s is None else max(0.0, min(100.0, s))


def fits_host(r):
    return (r.get("compute_fit") or {}).get(HOST) in FEASIBLE


def metric_pool(atlas, subs):
    """Per v1 sub-area primary metric: every original's (MEASURED/PUBLISHED, non-self-reported) value."""
    recs = [r for r in atlas["records"] if r.get("quant_method") == "none"]
    out = []
    for s in subs:
        if s.get("scope") != "v1" or s.get("proxy_of"):
            continue
        for m in s.get("primary_metrics") or []:
            pts = []
            for r in recs:
                v = (r.get("raw_scores") or {}).get(m["id"]) or {}
                if v.get("value") is None or v.get("evidence_level") not in ("MEASURED", "PUBLISHED"):
                    continue
                if (v.get("settings") or "").lower().startswith("self-reported"):
                    continue
                pts.append(dict(model=r["model_id"], y=float(v["value"]) * (100 if v.get("unit") == "fraction" else 1),
                                edge=r.get("role") == EDGE_ROLE, fit=fits_host(r), lic=r.get("license_tier")))
            if len(pts) >= 2:
                out.append(dict(sub=s["id"], metric=m["id"], kind=m.get("kind"), hib=m.get("higher_is_better", True),
                                weight=m.get("weight", 1.0), pts=pts))
    return out


def reference_value(f, how):
    key = (lambda x: x["y"]) if f["hib"] else (lambda x: -x["y"])
    pts = sorted(f["pts"], key=key, reverse=True)
    if how == "best":
        return pts[0]["y"]
    if how == "second":
        return pts[1]["y"] if len(pts) > 1 else None
    if how == "commercial":
        c = [x for x in pts if x["lic"] in ("A", "B")]
        return c[0]["y"] if c else None
    if how == "top3":
        return float(np.mean([x["y"] for x in pts[:3]]))
    if how == "edge":
        e = [x for x in pts if x["edge"] and x["fit"]]
        return e[0]["y"] if e else None
    raise ValueError(how)


def reference_choice(atlas, subs, rng):
    """R4: (a) within-metric ranks are invariant to the reference (checked); (b) composite sub-area ranks of
    fitting edge models; (c) order of metrics by the best fitting edge model's % of reference."""
    fr = metric_pool(atlas, subs)
    # (a) invariance check on every metric
    inv = []
    for f in fr:
        e = [x for x in f["pts"] if x["edge"]]
        if len(e) < MIN_MODELS:
            continue
        base = [per_metric_score(x["y"], reference_value(f, "best"), f["kind"], f["hib"]) for x in e]
        for how, _ in REFS[1:]:
            ref = reference_value(f, how)
            if ref is None:
                continue
            alt = np.array([per_metric_score(x["y"], ref, f["kind"], f["hib"]) for x in e])
            # scores above a lower reference are capped at 100 (ties), so count order reversals, not tau
            b_ = np.array(base)
            i, j = np.triu_indices(len(e), 1)
            inv.append(int(((np.sign(b_[i] - b_[j]) * np.sign(alt[i] - alt[j])) < 0).sum()))
    # (b) composite per sub-area: weighted mean of available component scores, fitting edge models with >=1
    by_sub = defaultdict(list)
    for f in fr:
        by_sub[f["sub"]].append(f)
    comp = []
    for sid, fs in sorted(by_sub.items()):
        if len(fs) < 2:
            continue
        models = sorted({x["model"] for f in fs for x in f["pts"] if x["edge"] and x["fit"]})
        both = [m for m in models if all(any(x["model"] == m for x in f["pts"]) for f in fs)]
        if len(models) < MIN_MODELS:
            continue

        def composite(how):
            out = []
            for m in models:
                num = den = 0.0
                for f in fs:
                    ref = reference_value(f, how)
                    x = next((x for x in f["pts"] if x["model"] == m), None)
                    if x is None or ref is None:
                        continue
                    num += f["weight"] * per_metric_score(x["y"], ref, f["kind"], f["hib"])
                    den += f["weight"]
                out.append(num / den if den else float("nan"))
            return np.array(out)

        base = composite("best")
        for how, lab in REFS[1:]:
            alt = composite(how)
            ok = ~np.isnan(base) & ~np.isnan(alt)
            if ok.sum() < MIN_MODELS:
                continue
            p = boot_pairs(base[ok], alt[ok], rng)
            p.update(sub=sid, ref=how, ref_label=lab, both=len(both))
            comp.append(p)
    # (c) order of metrics by the edge gap
    gaps = {}
    for how, lab in REFS:
        g = {}
        for f in fr:
            ref = reference_value(f, how)
            e = [x for x in f["pts"] if x["edge"] and x["fit"]]
            if ref is None or not e or len(f["pts"]) < 5:
                continue
            g[f["sub"] + ":" + f["metric"]] = max(per_metric_score(x["y"], ref, f["kind"], f["hib"]) for x in e)
        gaps[how] = g
    order = []
    for how, lab in REFS[1:]:
        # metrics where a fitting edge model already is the best open model score 100 under every reference
        common = sorted(k for k in set(gaps["best"]) & set(gaps[how]) if gaps["best"][k] < 99.95)
        if how == "edge" or len(common) < MIN_MODELS:
            continue   # vs. the best edge model every gap is 100 by construction
        p = boot_pairs([gaps["best"][k] for k in common], [gaps[how][k] for k in common], rng)
        p.update(ref=how, ref_label=lab, median_gap=float(np.median([gaps[how][k] for k in common])),
                 median_gap_base=float(np.median([gaps["best"][k] for k in common])))
        p["n_all"] = len(set(gaps["best"]) & set(gaps[how]))
        order.append(p)
    return dict(invariance_reversals=int(sum(inv)), n_inv=len(inv), composite=comp, order=order)


def metric_choice(atlas, subs, rng, min_common=8):
    """R5: two primary metrics of one sub-area (or two metrics measured on the same models of one sub-area)."""
    fr = metric_pool(atlas, subs)
    by_metric = {}
    for f in fr:
        by_metric.setdefault(f["metric"], f)
    out = []
    ms = sorted(by_metric)
    seen = set()
    for i, a in enumerate(ms):
        for b in ms[i + 1:]:
            fa, fb = by_metric[a], by_metric[b]
            va = {x["model"]: x["y"] for x in fa["pts"] if x["edge"]}
            vb = {x["model"]: x["y"] for x in fb["pts"] if x["edge"]}
            common = sorted(set(va) & set(vb))
            same_sub = fa["sub"] == fb["sub"] or fa["sub"].split(".")[0] == fb["sub"].split(".")[0]
            if len(common) < min_common or not same_sub or (a, b) in seen:
                continue
            seen.add((a, b))
            sa, sb = (1 if fa["hib"] else -1), (1 if fb["hib"] else -1)
            p = boot_pairs([sa * va[m] for m in common], [sb * vb[m] for m in common], rng)
            p.update(a=a, b=b, label=f"{LABEL.get(a, a)} vs {LABEL.get(b, b)}", same_sub=fa["sub"] == fb["sub"])
            out.append(p)
    return out


# --------------------------------------------------------------------------- outputs

def esc(s):
    return str(s).replace("_", r"\_").replace("&", r"\&").replace("%", r"\%")


def fmt_tau(r):
    return f"{r['tau']:.2f} [{r['tau_lo']:.2f}, {r['tau_hi']:.2f}]"


def table(rows, path, head, cols):
    lines = [r"\begin{tabular}{" + "l" + "r" * (len(head) - 1) + "}", r"\toprule",
             " & ".join(head) + r" \\", r"\midrule"]
    lines += [" & ".join(esc(c(r)) if i == 0 else c(r) for i, c in enumerate(cols)) + r" \\" for r in rows]
    lines += [r"\bottomrule", r"\end{tabular}"]
    path.write_text("\n".join(lines) + "\n")


def pct(x):
    return f"{100 * x:.0f}"


def _forest(st, a, rows, labels, colors, markers, xlabel="Kendall's tau-b vs. unperturbed", fills=None):
    y = np.arange(len(rows))[::-1]
    for k, (yi, r, c, mk) in enumerate(zip(y, rows, colors, markers)):
        a.plot([r["tau_lo"], r["tau_hi"]], [yi, yi], color=c, lw=1.2, solid_capstyle="butt")
        a.plot(r["tau"], yi, marker=mk, color=c, ms=4.5, mfc=c if (fills is None or fills[k]) else "white", mew=1)
    a.set_yticks(y)
    a.set_yticklabels(labels, fontsize=7.5)
    a.set_ylim(-0.7, len(rows) - 0.3)
    a.axvline(1, color=st.GREY, lw=0.8, ls=(0, (4, 2)))
    a.set_xlabel(xlabel)


SPEED_SHOW = ["LLM decode (tg128)", "LLM prefill (pp512)", "ASR speed (RTFx)", "Embedding batch"]
PERTURB = [("repeats", "In-job repeat", "s"), ("sku_reruns", "Re-run, same CPU", "^"),
           ("hosts", "Random x64 host", "o"), ("arch", "x64 vs arm64", "D")]


def draw(fig, st, R):
    """A items, B speed perturbations, C reference choice, D metric choice."""
    ax = fig.subplot_mosaic([["A", "B"], ["C", "D"]], gridspec_kw={"height_ratios": [1.25, 1]})
    # A: benchmark items (MEASURED harness: filled red; PUBLISHED, simulated from item counts: hollow blue)
    items = R["items"] + R["published"]
    _forest(st, ax["A"], items, [f"{r['label']} ({r['n']})" for r in items],
            [st.RED if r["kind"] == "items" else st.BLUE for r in items],
            ["o" if r["kind"] == "items" else "D" for r in items], fills=[r["kind"] == "items" for r in items])
    lo = min(r["tau_lo"] for r in items)
    ax["A"].set_xlim(min(0.5, lo - 0.05), 1.02)
    # B: speed rankings under four perturbations, grouped by measurement
    a = ax["B"]
    cols = [st.GRAY_DARK, st.BLUE, st.RED, st.RED_DARK]
    for gi, g in enumerate(SPEED_SHOW):
        for pi, (key, lab, mk) in enumerate(PERTURB):
            src = [r for r in R[key] if r["group"] == g and (key != "arch" or (r["a"] == X64 and r["b"] == ARM))]
            if not src:
                continue
            r = src[0]
            yi = len(SPEED_SHOW) - 1 - gi + 0.3 - 0.2 * pi
            a.plot([r["tau_lo"], r["tau_hi"]], [yi, yi], color=cols[pi], lw=1.2)
            a.plot(r["tau"], yi, marker=mk, color=cols[pi], ms=4.5, ls="none", label=lab if gi == 0 or not a.get_legend_handles_labels()[1].count(lab) else None)
    a.set_yticks(range(len(SPEED_SHOW))[::-1])
    a.set_yticklabels([g.replace(" (", "\n(") for g in SPEED_SHOW], fontsize=7.5)
    a.axvline(1, color=st.GREY, lw=0.8, ls=(0, (4, 2)))
    a.set_xlabel("Kendall's tau-b vs. unperturbed")
    a.set_xlim(0.3, 1.02)
    h, l = a.get_legend_handles_labels()
    seen = {}
    for hh, ll in zip(h, l):
        seen.setdefault(ll, hh)
    a.legend(seen.values(), seen.keys(), loc="lower left", fontsize=7, handletextpad=0.2, borderaxespad=0.2)
    # C: reference model, composite score per sub-area (and order of metrics by edge gap)
    a = ax["C"]
    comp = R["reference"]["composite"]
    subs = sorted({r["sub"] for r in comp})
    refs = [h for h, _ in REFS[1:]]
    rcol = dict(zip(refs, [st.BLUE, st.RED, st.GRAY_DARK, st.RED_LIGHT]))
    rmk = dict(zip(refs, ["D", "o", "s", "^"]))
    labs = dict(REFS)
    rows_ = [(f"{s.split('.')[-1].replace('_', ' ')} ({next(r['n'] for r in comp if r['sub'] == s)})", [r for r in comp if r["sub"] == s]) for s in subs]
    order = R["reference"]["order"]
    if order:
        rows_.append((f"metric order ({order[0]['n']})", order))
    for i, (lab, rs) in enumerate(rows_):
        yi = len(rows_) - 1 - i
        for j, r in enumerate(rs):
            off = 0.27 - 0.18 * refs.index(r["ref"])
            a.plot([r["tau_lo"], r["tau_hi"]], [yi + off] * 2, color=rcol[r["ref"]], lw=1.1)
            a.plot(r["tau"], yi + off, marker=rmk[r["ref"]], color=rcol[r["ref"]], ms=4, ls="none",
                   label=labs[r["ref"]] if i == 0 else None)
    a.set_yticks(range(len(rows_))[::-1])
    a.set_yticklabels([l for l, _ in rows_], fontsize=7.5)
    a.axvline(1, color=st.GREY, lw=0.8, ls=(0, (4, 2)))
    a.set_xlabel("Kendall's tau-b vs. best-open reference")
    a.set_xlim(min(0.6, min(r["tau_lo"] for r in comp) - 0.05), 1.02)
    a.legend(loc="upper center", bbox_to_anchor=(0.45, -0.2), ncol=2, fontsize=7, handletextpad=0.2,
             columnspacing=0.8, title="Reference", title_fontsize=7)
    # D: metric choice
    mc = sorted(R["metric"], key=lambda r: -r["tau"])
    _forest(st, ax["D"], mc, [f"{r['label']} ({r['n']})" for r in mc],
            [st.RED if r["same_sub"] else st.GRAY_DARK for r in mc], ["o" if r["same_sub"] else "s" for r in mc],
            xlabel="Kendall's tau-b between metrics")
    ax["D"].set_xlim(-0.1, 1.02)
    return [ax[k] for k in "ABCD"]


RANK_PANELS = ["librispeech_clean_wer", "rerank_ndcg10", "ade20k_miou"]


def draw_ranks(fig, st, R, top=15):
    """Rank intervals under item resampling for the three largest MEASURED harness metrics."""
    axes = fig.subplots(1, len(RANK_PANELS))
    for a, metric in zip(axes, RANK_PANELS):
        r = next(x for x in R["items"] if x["metric"] == metric)
        rk = r["ranks"][:top]
        short = [x["model"].split("/")[-1] for x in rk]
        short = [n if short.count(n) == 1 else f"{n} ({x['model'].split('/')[0][:6]})" for n, x in zip(short, rk)]
        for i, x in enumerate(rk):
            a.plot([x["lo"], x["hi"]], [i, i], color=st.RED, lw=1.3)
            a.plot(x["rank"], i, "o", color=st.RED_DARK, ms=3)
        a.set_yticks(range(len(rk)))
        a.set_yticklabels([n if len(n) <= 25 else n[:14] + ".." + n[-9:] for n in short], fontsize=6.5)
        a.set_ylim(len(rk) - 0.5, -0.5)
        a.plot([1, len(rk)], [0, len(rk) - 1], color=st.GREY, lw=0.6, ls=(0, (4, 2)))
        a.set_xlabel(f"Rank, {r['label']}", fontsize=9)
        a.tick_params(axis="x", labelsize=8)
        a.set_title(f"{r['n']} models, {r['items']} items", fontsize=8, loc="right")
    return list(axes)


def proxy_check(atlas, R):
    """ADE20K: the item files keep per-image IoU only, so R1 resamples the mean per-image IoU, not the
    dataset-level mIoU the atlas reports. Rank agreement of the two on the same models."""
    off = {}
    for rec in atlas["records"]:
        v = (rec.get("raw_scores") or {}).get("ade20k_miou") or {}
        if rec.get("quant_method") == "none" and v.get("evidence_level") == "MEASURED":
            off[rec["model_id"]] = float(v["value"])
    r = next((x for x in R["items"] if x["metric"] == "ade20k_miou"), None)
    if not r:
        return None
    prox = {x["model"]: -x["rank"] for x in r["ranks"]}
    common = sorted(set(off) & set(prox))
    return dict(n=len(common), tau=kendall_tau_b([off[m] for m in common], [prox[m] for m in common])) if common else None


def compute(atlas, subs, root):
    rng = np.random.default_rng(SEED)
    items, reps = load_items(root)
    rows = load_speed(root)
    R = dict(items=item_bootstrap(items, rng), published=parametric_bootstrap(published_rows(atlas), rng),
             repeats=repeats(rows, rng), quality_reruns=quality_reruns(reps, rng))
    R["hosts"], R["sku_pairs"] = host_lottery(rows, rng)
    R["sku_reruns"] = same_sku_reruns(rows, rng)
    R["arch"] = cross_arch(rows, rng)
    R["reference"] = reference_choice(atlas, subs, rng)
    R["metric"] = metric_choice(atlas, subs, rng)
    R["ade_proxy"] = proxy_check(atlas, R)
    return R


def set_numbers(R, nums_):
    class _Keys:   # keys without underscores (metric ids carry them)
        def set(self, k, v, f="{:.0f}"):
            nums_.set(k.replace("_", ""), v, f)
    nums = _Keys()
    def rng_(key, vals, f="{:.2f}"):
        vals = [v for v in vals if v is not None and not (isinstance(v, float) and math.isnan(v))]
        if vals:
            nums.set(key + ".min", min(vals), f)
            nums.set(key + ".max", max(vals), f)
            nums.set(key + ".median", float(np.median(vals)), f)
    it = R["items"]
    nums.set("rob.items.nmetrics", len(it))
    rng_("rob.items.tau", [r["tau"] for r in it])
    rng_("rob.items.tau_lo", [r["tau_lo"] for r in it])
    rng_("rob.items.top1", [100 * r["top1"] for r in it], "{:.0f}")
    rng_("rob.items.top3", [100 * r["top3"] for r in it], "{:.0f}")
    for r in it + R["published"]:
        k = "rob.item." + r["metric"]
        nums.set(k + ".tau", r["tau"], "{:.2f}")
        nums.set(k + ".lo", r["tau_lo"], "{:.2f}")
        nums.set(k + ".top1", 100 * r["top1"], "{:.0f}")
        nums.set(k + ".top3", 100 * r["top3"], "{:.0f}")
        nums.set(k + ".n", r["n"])
    pb = R["published"]
    nums.set("rob.pub.nmetrics", len(pb))
    rng_("rob.pub.tau", [r["tau"] for r in pb])
    rng_("rob.pub.top1", [100 * r["top1"] for r in pb], "{:.0f}")
    for r in R["repeats"]:
        k = "rob.rep." + re.sub(r"[^a-z0-9]+", "", r["group"].lower())
        nums.set(k + ".tau", r["tau"], "{:.3f}")
        nums.set(k + ".cv", r["cv_median"], "{:.1f}")
        nums.set(k + ".n", r["n"])
    rng_("rob.rep.tau", [r["tau"] for r in R["repeats"]], "{:.3f}")
    rng_("rob.rep.cv", [r["cv_median"] for r in R["repeats"]], "{:.1f}")
    for r in R["hosts"]:
        k = "rob.host." + re.sub(r"[^a-z0-9]+", "", r["group"].lower())
        nums.set(k + ".tau", r["tau"], "{:.2f}")
        nums.set(k + ".lo", r["tau_lo"], "{:.2f}")
        nums.set(k + ".top1", 100 * r["top1"], "{:.0f}")
        nums.set(k + ".spread", r["spread_median"], "{:.0f}")
        nums.set(k + ".n", r["n"])
    rng_("rob.host.tau", [r["tau"] for r in R["hosts"]])
    rng_("rob.host.spread", [r["spread_median"] for r in R["hosts"]], "{:.0f}")
    rng_("rob.sku.tau", [r["tau"] for r in R["sku_pairs"]])
    nums.set("rob.sku.npairs", len(R["sku_pairs"]))
    for r in R["arch"]:
        k = "rob.arch." + re.sub(r"[^a-z0-9]+", "", r["group"].lower()) + "." + ("arm" if r["b"] == ARM else "mac") + ("" if r["a"] == X64 else "x")
        nums.set(k + ".tau", r["tau"], "{:.2f}")
        nums.set(k + ".lo", r["tau_lo"], "{:.2f}")
        nums.set(k + ".hi", r["tau_hi"], "{:.2f}")
        nums.set(k + ".n", r["n"])
        if "mad" in r:
            nums.set(k + ".mad", r["mad"], "{:.3f}")
    sp = [r for r in R["arch"] if not r["quality"]]
    rng_("rob.arch.speed.tau", [r["tau"] for r in sp])
    for r in R["quality_reruns"]:
        k = "rob.rerun." + r["metric"]
        nums.set(k + ".n", r["n"])
        nums.set(k + ".maxabs", r["max_abs"], "{:.3f}")
        nums.set(k + ".identical", 100 * r["identical_items"], "{:.0f}")
    if R.get("ade_proxy"):
        nums.set("rob.ade.proxy.tau", R["ade_proxy"]["tau"], "{:.2f}")
        nums.set("rob.ade.proxy.n", R["ade_proxy"]["n"])
    for r in R["sku_reruns"]:
        k = "rob.skurerun." + re.sub(r"[^a-z0-9]+", "", r["group"].lower())
        nums.set(k + ".tau", r["tau"], "{:.2f}")
        nums.set(k + ".lo", r["tau_lo"], "{:.2f}")
        nums.set(k + ".diff", r["diff_median"], "{:.1f}")
        nums.set(k + ".n", r["n"])
    rng_("rob.skurerun.tau", [r["tau"] for r in R["sku_reruns"]])
    rng_("rob.skurerun.diff", [r["diff_median"] for r in R["sku_reruns"]], "{:.1f}")
    ref = R["reference"]
    nums.set("rob.ref.reversals", ref["invariance_reversals"])
    nums.set("rob.ref.ninv", ref["n_inv"])
    rng_("rob.ref.comp.tau", [r["tau"] for r in ref["composite"]])
    rng_("rob.ref.comp.top1", [100 * r["top1"] for r in ref["composite"]], "{:.0f}")
    nums.set("rob.ref.comp.nsub", len({r["sub"] for r in ref["composite"]}))
    for r in ref["order"]:
        k = "rob.ref.order." + r["ref"]
        nums.set(k + ".tau", r["tau"], "{:.2f}")
        nums.set(k + ".lo", r["tau_lo"], "{:.2f}")
        nums.set(k + ".gap", r["median_gap"], "{:.0f}")
        nums.set(k + ".n", r["n"])
        nums.set("rob.ref.order.base.gap", r["median_gap_base"], "{:.0f}")
    mc = R["metric"]
    nums.set("rob.metric.npairs", len(mc))
    rng_("rob.metric.tau", [r["tau"] for r in mc])
    rng_("rob.metric.top1", [100 * r["top1"] for r in mc], "{:.0f}")
    for r in mc:
        k = "rob.metric." + r["a"] + "." + r["b"]
        nums.set(k + ".tau", r["tau"], "{:.2f}")
        nums.set(k + ".lo", r["tau_lo"], "{:.2f}")
        nums.set(k + ".hi", r["tau_hi"], "{:.2f}")
        nums.set(k + ".n", r["n"])


def tables(R, out):
    cols_r = [lambda r: r["label"], lambda r: str(r["n"]), lambda r: str(r.get("items") or "--"), fmt_tau,
              lambda r: pct(r["top1"]), lambda r: pct(r["top3"])]
    table(R["items"] + R["published"], out / "tab_rob_items.tex",
          ["Metric", "Models", "Items", r"$\tau$ [95\%]", r"Top-1 \%", r"Top-3 \%"], cols_r)
    hw = ([dict(r, what="in-job repeat") for r in R["repeats"]] + [dict(r, what="re-run, same CPU") for r in R["sku_reruns"]] +
          [dict(r, what="random x64 host") for r in R["hosts"]] +
          [dict(r, what=f"{MACHINE_LABEL[r['a']]} vs {MACHINE_LABEL[r['b']]}") for r in R["arch"]])
    table(hw, out / "tab_rob_hw.tex", ["Measurement", "Perturbation", "Files", r"$\tau$ [95\%]", r"Top-1 \%", r"Top-3 \%"],
          [lambda r: r["group"], lambda r: r["what"], lambda r: str(r["n"]), fmt_tau, lambda r: pct(r["top1"]),
           lambda r: pct(r["top3"])])
    rc = [dict(r, what=r["sub"]) for r in R["reference"]["composite"]] + [dict(r, what="order of metrics by gap") for r in R["reference"]["order"]]
    table(rc, out / "tab_rob_ref.tex", ["Ranking", "Reference", "n", r"$\tau$ [95\%]", r"Top-1 \%", r"Top-3 \%"],
          [lambda r: r["what"], lambda r: r["ref_label"], lambda r: str(r["n"]), fmt_tau, lambda r: pct(r["top1"]),
           lambda r: pct(r["top3"])])
    table(sorted(R["metric"], key=lambda r: -r["tau"]), out / "tab_rob_metric.tex",
          ["Metric pair", "Models", r"$\tau$ [95\%]", r"Top-1 same", r"Top-3 \%"],
          [lambda r: r["label"], lambda r: str(r["n"]), fmt_tau, lambda r: "yes" if r["top1"] else "no", lambda r: pct(r["top3"])])


def run(atlas, subs, nums, out, plt, st, save, root):
    R = compute(atlas, subs, Path(root))
    set_numbers(R, nums)
    split_half_pick(atlas, root, nums)
    tables(R, Path(out))
    (Path(out) / "robustness.json").write_text(json.dumps(R, indent=1, default=float) + "\n")
    fig = plt.figure(figsize=(st.FULL, 6.6), layout="constrained")
    axes = draw(fig, st, R)
    st.panel_labels(axes)
    save(fig, "fig_rob")
    fig = plt.figure(figsize=(st.FULL, 3.0), layout="constrained")
    st.panel_labels(draw_ranks(fig, st, R))
    save(fig, "fig_rob_ranks")
    return R


def main(argv=None):
    import argparse
    import sys
    import yaml
    here = Path(__file__).resolve().parent
    sys.path.insert(0, str(here))
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--atlas", default=str(here.parent / "site/data/atlas.json"))
    ap.add_argument("--out", default=str(here / "generated"))
    a = ap.parse_args(argv)
    import style as st
    st.apply()
    import matplotlib.pyplot as plt
    atlas = json.loads(Path(a.atlas).read_text())
    tax = yaml.safe_load((here.parent / "config/taxonomy.yaml").read_text())
    subs = [dict(s, area=ar["id"]) for ar in tax["areas"] for s in ar["sub_areas"]]
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)

    class Nums:
        def __init__(self):
            self.vals = {}

        def set(self, k, v, f="{:.0f}"):
            if v is None or (isinstance(v, float) and math.isnan(v)):
                return
            self.vals[k] = (f.format(v) if not isinstance(v, str) else v).replace("%", r"\%").replace("_", r"\_")

    nums = Nums()

    def save(fig, name):
        fig.savefig(out / f"{name}.pdf")
        fig.savefig(out / f"{name}.png", dpi=200)
        plt.close(fig)

    run(atlas, subs, nums, out, plt, st, save, here.parent)
    (out / "numbers_rob.tex").write_text("% Generated by paper/robustness.py. Do not edit.\n" +
                                         "\n".join(f"\\AtlasSet{{{k}}}{{{v}}}" for k, v in sorted(nums.vals.items())) + "\n")
    print(f"{len(nums.vals)} numbers -> {out}")


if __name__ == "__main__":
    main()


# --------------------------------------------------------------------------- split-sample pick test (paper Sec. 5.6)

def split_half_pick(atlas, root, nums, draws=1000, seed=7):
    """Pick on one random half of a harness metric's items, judge on the other half. Candidates: edge models with a
    file of >= 3.5 bits that fits the 16 GB host (load-time int8 only where the original fits) and with item outputs.
    Gain = judged score of the atlas pick minus that of the most downloaded candidate, both as % of the best
    candidate on the judging half (Eq. 1 ratio). Interval: percentiles over draws of the mean gain across metrics."""
    root = Path(root)
    rng = np.random.default_rng(seed)
    items, _ = load_items(root)
    cat = root / "bench" / "catalog.json"
    dl = {m["model_id"]: m.get("hf_downloads") for m in json.loads(cat.read_text())["models"]} if cat.exists() else {}
    host = "cpu_4c_16g"
    by = defaultdict(list)
    for r in atlas["records"]:
        by[r["model_id"]].append(r)

    def bits(r):
        b = r.get("bits_per_weight") or r.get("quant_bits")
        return float(b) if b else 16.0

    fit = set()
    for mid, rs in by.items():
        o = next((r for r in rs if r.get("quant_method") == "none"), None)
        if not o or o.get("role") != "edge":
            continue
        ook = (o.get("compute_fit") or {}).get(host) in ("fits", "tight")
        if any(bits(r) >= 3.5 and (r.get("compute_fit") or {}).get(host) in ("fits", "tight")
               and (r.get("quant_method") != "torch_dynamic" or ook) for r in rs):
            fit.add(mid)
    per_metric, used = [], []
    for metric, models in sorted(items.items()):
        st = _item_stat(metric, None)
        if st is None:
            continue
        key = "errors" if metric.endswith("wer") else st[0]
        models = {m: {i: x for i, x in v.items() if x.get(key) is not None} for m, v in models.items() if m in fit}
        models = {m: v for m, v in models.items() if v}
        if len(models) < MIN_MODELS or not any(dl.get(m) for m in models):
            continue
        ids, names, val, words = item_matrix(models, metric)
        if len(ids) < 20:
            continue
        hib = st[1]
        dpick = max((m for m in names if dl.get(m)), key=lambda m: dl[m])
        di = names.index(dpick)
        gains = []
        for _ in range(draws):
            perm = rng.permutation(len(ids))
            a, b = perm[: len(ids) // 2], perm[len(ids) // 2:]
            sa, sb = item_scores(val, words, a, hib), item_scores(val, words, b, hib)   # higher = better
            pick = int(np.argmax(sa))
            raw = -sb if (words is not None or not hib) else sb   # back to the metric's own scale

            def ratio(i):
                best = raw.min() if (words is not None or not hib) else raw.max()
                v = raw[i]
                if words is not None or not hib:
                    return 100.0 if v == 0 else 100 * best / v
                return 100 * v / best if best else 0.0
            gains.append(ratio(pick) - ratio(di))
        per_metric.append(np.array(gains))
        used.append(metric)
    if not per_metric:
        return
    M = np.vstack(per_metric)            # metrics x draws
    mean_draw = M.mean(0)
    nums.set("x.split.n", len(used))
    nums.set("x.split.gain", float(mean_draw.mean()), "{:.1f}")
    nums.set("x.split.gain.lo", float(np.percentile(mean_draw, 2.5)), "{:.1f}")
    nums.set("x.split.gain.hi", float(np.percentile(mean_draw, 97.5)), "{:.1f}")
    nums.set("x.split.pos", int(sum(1 for g in per_metric if g.mean() > 0)))
