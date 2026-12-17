"""ACL RQ2: how much language capability is lost when models are quantized? (keys "acl.rq2.*")

Consolidates the quantization evidence the atlas already has for language tasks. Existing data only; nothing
is run again, and the ICML outputs (paper/generated, figures.py, analyses.py) are not touched.

Three evidence blocks, never pooled:

  CONTROLLED (MEASURED, within model: same weights, same harness, same items, only the file's precision changes)
    C1 MC ladders     curated/quant_retention_measured.csv. llama.cpp llama-perplexity, ARC-Challenge, HellaSwag,
                      WinoGrande, every quant of a model on the same items, one llama.cpp commit per model. Reference =
                      the model's own BF16/F16 GGUF (<= 4B) or its Q8_0 (7-8B: unquantized file too big for the
                      runner disk). The two reference strata are reported separately. KLD to the reference on
                      WikiText-2 (32 x 512 tokens) for every file.
    C2 IFEval         docs/reports/ifeval_recheck_run*.csv via quant_pairs.py: Q4_K_M vs Q8_0 of the same repository,
                      541 prompts, greedy, lm-eval checker. Confound: two llama.cpp builds (one per precision).
    C3 GPQA Diamond   docs/reports/gpqa_paired_*.json: one model (Qwen3.5-9B), Q8_0 vs Q4_K_M, 198 items, paired,
                      with thinking (4,096-token budget, answer forced at the budget) and without thinking.
    C4 Embeddings     bench/results/*.csv, SciFact subset nDCG@10: (a) PyTorch dynamic int8 vs FP32 (deployed runtime
                      option); (b) W4 round-to-nearest vs FP32 (SIMULATED 4-bit, not a deployed file); (c) GGUF files
                      converted in-job by llama.cpp (Q8_0, Q4_K_M, Q4_0 vs the converted F16).
    C5 Rerankers      data/measured/quality/rerank_*.csv: PyTorch dynamic int8 vs FP32, BEIR SciFact + NFCorpus.
  DESCRIPTIVE (mixes sources; never used for a quantization claim)
    D1 IFEval         PUBLISHED original-precision score (model card / leaderboard, other harness) vs our MEASURED
                      Q8_0 and Q4_K_M runs. Harness differences dominate; reported only to show why C2 is needed.
  PREDICTED (memory model, no runs)
    P1 Long context   paper/longctx.py memory model: edge text models whose 16-bit, 8-bit or ~4-bit file (and f16 or
                      q8_0 KV cache) fits the 16 GB CPU tier at 4k / 32k / 128k tokens.
    M1 Memory check   docs/reports/memcheck_run*.csv: MEASURED peak RSS of quantized files vs the predicted need.

Statistics: absolute change in points (quant - reference) and relative retention (MC: chance-adjusted,
100 (acc_q - chance) / (acc_ref - chance); IFEval/GPQA/nDCG: ratio). Medians over models with percentile bootstrap
95% CIs over models (10,000 draws, seed 0); per-model intervals from the item counts (binomial, the two files
treated as independent, which is conservative for paired items). Rank stability: Kendall tau-b between model
rankings at the reference and at the quantized precision, bootstrap CI over models; top-k overlap; discordant
pairs whose reference gap exceeds both models' noise ("real swaps").

Generalization: every claim is about the models listed in the provenance table, not the catalog.

  python paper-acl/analyses/rq2_quant.py [--out paper-acl/generated]
"""
from __future__ import annotations

import csv
import glob
import json
import math
import re
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PAPER = ROOT / "paper"
sys.path.insert(0, str(PAPER))   # reuse paper/style.py, quant_pairs.py, longctx.py (read-only)
import quant_pairs as qp  # noqa: E402

BOOT, SEED = 10_000, 0
MC_TASKS = ["arc_challenge", "hellaswag", "winogrande"]
MC_LABEL = {"arc_challenge": "ARC-C", "hellaswag": "HellaSwag", "winogrande": "WinoGrande"}
CHANCE = {"arc_challenge": 0.25, "hellaswag": 0.25, "winogrande": 0.50}
BITCLASS = {"BF16": 16, "F16": 16, "Q8_0": 8, "Q6_K": 6, "Q5_K_M": 5, "Q4_K_M": 4, "Q4_0": 4, "IQ4_XS": 4,
            "Q3_K_M": 3, "IQ3_M": 3, "IQ3_XXS": 3, "Q2_K": 2, "IQ2_M": 2, "IQ2_XXS": 2, "IQ1_M": 1, "IQ1_S": 1}
NOMINAL_BPW = {"BF16": 16.0, "F16": 16.0, "Q8_0": 8.5, "Q6_K": 6.56, "Q5_K_M": 5.69, "Q4_K_M": 4.89, "Q4_0": 4.5,
               "IQ4_XS": 4.25, "Q3_K_M": 3.91, "IQ3_M": 3.66, "IQ3_XXS": 3.06, "Q2_K": 3.0, "IQ2_M": 2.7,
               "IQ2_XXS": 2.06, "IQ1_M": 1.75, "IQ1_S": 1.56}
FAMILY_RE = [("Qwen", r"qwen"), ("Llama", r"llama"), ("Gemma", r"gemma"), ("Mistral", r"mistral|mixtral|ministral"),
             ("Phi", r"phi-"), ("SmolLM", r"smollm"), ("EXAONE", r"exaone"), ("Granite", r"granite"),
             ("BERT-like", r"bert|minilm|mpnet|e5-|bge-|gte-|nomic|arctic|jina|stella|snowflake")]
PIPE_TOL = 2.0   # converted F16 GGUF must reproduce FP32 PyTorch within this many nDCG points (as analyses.real_vs_sim)


# ----------------------------------------------------------------------------------------------- helpers
def f1(x):
    v = round(float(x), 1)
    return f"{0.0 if v == 0 else v:.1f}"


def sg(x):
    v = round(float(x), 1)
    return f"{0.0 if v == 0 else v:+.1f}"


SMALL_N = 10   # medians over at most this many values use the exact order-statistic CI, not the bootstrap


def median_os_ci(x, level=0.95):
    """Distribution-free CI for a median from order statistics: [x_(k), x_(n-k+1)] with the largest k whose
    coverage 1 - 2 P(Binom(n, 1/2) <= k-1) is at least `level`. Below n = 6 no such k exists and the range
    [min, max] is returned (coverage 1 - 2^(1-n): 87.5% at n = 4, 93.8% at n = 5)."""
    x = np.sort(np.asarray(x, float))
    n = len(x)
    cdf = lambda j: sum(math.comb(n, i) for i in range(j + 1)) / 2 ** n  # noqa: E731
    k = 1
    while k + 1 <= n // 2 and 1 - 2 * cdf(k) >= level:
        k += 1
    return float(x[k - 1]), float(x[n - k])


def boot_ci(x, stat=np.median, iters=BOOT, seed=SEED):
    x = np.asarray(x, float)
    if len(x) < 2:
        return (float("nan"), float("nan"))
    if stat is np.median and len(x) <= SMALL_N:
        return median_os_ci(x)
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(x), (iters, len(x)))
    b = stat(x[idx], axis=1)
    return float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5))


def kendall_tau_b(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    n = len(x)
    if n < 3:
        return float("nan")
    dx = np.sign(x[:, None] - x[None, :])
    dy = np.sign(y[:, None] - y[None, :])
    iu = np.triu_indices(n, 1)
    s = (dx * dy)[iu].sum()
    tx = (dx[iu] != 0).sum()
    ty = (dy[iu] != 0).sum()
    return float(s / math.sqrt(tx * ty)) if tx and ty else float("nan")


def tau_ci(x, y, iters=2000, seed=SEED):
    """Bootstrap CI of Kendall tau-b. Not reported below 6 models: resamples of 4-5 models are mostly ties or
    the same ordering, so the interval collapses (e.g. [1.00, 1.00]) instead of reflecting uncertainty."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    if len(x) < 6:
        return float("nan"), float("nan")
    rng = np.random.default_rng(seed)
    vals = []
    for _ in range(iters):
        i = rng.integers(0, len(x), len(x))
        if len(set(i)) < 3:
            continue
        t = kendall_tau_b(x[i], y[i])
        if not math.isnan(t):
            vals.append(t)
    return float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))


def spearman(x, y):
    return qp.spearman(np.asarray(x, float), np.asarray(y, float)) if len(x) >= 3 else float("nan")


def binom_half(p, n):
    return 1.96 * math.sqrt(max(p * (1 - p), 1e-9) / max(n, 1))


def family(mid):
    s = mid.lower()
    for lab, pat in FAMILY_RE:
        if re.search(pat, s):
            return lab
    return "Other"


def short(mid):
    return qp.short(mid)


def rank_stats(name, key, ref, q, half=None, k=(1, 3, 5, 10)):
    """Kendall tau-b, CI, top-k overlap, discordant pairs, 'real' swaps (reference gap beyond both noises)."""
    ids = sorted(set(ref) & set(q))
    x = np.array([ref[i] for i in ids])
    y = np.array([q[i] for i in ids])
    t = kendall_tau_b(x, y)
    lo, hi = tau_ci(x, y)
    disc = real = 0
    for a in range(len(ids)):
        for b in range(a + 1, len(ids)):
            if (x[a] - x[b]) * (y[a] - y[b]) < 0:
                disc += 1
                if half is not None:
                    h = half.get(ids[a], 0) + half.get(ids[b], 0)
                    if abs(x[a] - x[b]) > h and abs(y[a] - y[b]) > h:
                        real += 1
    out = dict(name=name, key=key, n=len(ids), tau=t, lo=lo, hi=hi, pairs=len(ids) * (len(ids) - 1) // 2, disc=disc,
               real=real if half is not None else None)
    order_r = [ids[i] for i in np.argsort(-x, kind="stable")]
    order_q = [ids[i] for i in np.argsort(-y, kind="stable")]
    for kk in k:
        if kk < len(ids):
            out[f"top{kk}"] = len(set(order_r[:kk]) & set(order_q[:kk]))
    out["top1same"] = order_r[0] == order_q[0]
    return out


def boot_ci90(x, stat=np.median, iters=BOOT, seed=SEED):
    x = np.asarray(x, float)
    if len(x) < 2:
        return (float("nan"), float("nan"))
    if stat is np.median and len(x) <= SMALL_N:
        return median_os_ci(x, level=0.90)
    rng = np.random.default_rng(seed)
    b = stat(x[rng.integers(0, len(x), (iters, len(x)))], axis=1)
    return float(np.percentile(b, 5)), float(np.percentile(b, 95))


EQ = {}   # key -> (estimate, lo90, hi90, n), for the equivalence panel


def equivalence(S, key, x, margins=(1.0, 2.0), stat=np.median):
    """Two one-sided tests at alpha = 0.05, done as the 90% bootstrap CI of the statistic lying inside +-margin.
    Also the equivalence bound: the smallest symmetric margin the data support (max |90% CI end|)."""
    lo, hi = boot_ci90(x, stat)
    if math.isnan(lo):
        return None
    EQ[key] = (float(stat(np.asarray(x, float))), lo, hi, len(x))
    S(key + ".lo90", sg(lo)); S(key + ".hi90", sg(hi))
    S(key + ".eqbound", max(abs(lo), abs(hi)), "{:.1f}")
    for m in margins:
        S(key + f".equiv{int(m)}", "yes" if (lo > -m and hi < m) else "no")
    return lo, hi


def mde_rho(n, power_z=0.8416, alpha_z=1.96):
    """Smallest |Spearman rho| detectable with 80% power at alpha = 0.05 (two-sided), Fisher z approximation."""
    return math.tanh((alpha_z + power_z) / math.sqrt(n - 3)) if n > 3 else float("nan")


# ----------------------------------------------------------------------------------------------- loaders
def params_map(atlas):
    out = {}
    for r in (atlas or {}).get("records", []):
        if r.get("quant_method") == "none" and r.get("params_total"):
            out.setdefault(r["model_id"], r["params_total"] / 1e9)
    return out


def size_of(mid, pm):
    return pm.get(mid) or qp._size_b(mid)


def load_mc(root):
    """{model: {quant: {'tasks': {task: (acc_ref, acc_q, n)}, 'ret': mean adj %, 'lo','hi', 'kld', 'bpw', 'ref',
    'row': first csv row}}}"""
    p = root / "curated" / "quant_retention_measured.csv"
    by = defaultdict(lambda: defaultdict(lambda: {"tasks": {}}))
    for r in csv.DictReader(p.open()):
        d = by[r["model_id"]][r["quant_type"]]
        d.setdefault("row", r)
        d["ref"] = r["reference_quant"]
        d["bpw"] = float(r["bits_per_weight"] or r["quant_bits"] or NOMINAL_BPW.get(r["quant_type"], 16))
        if r["task"] == "mean":
            d["ret"] = float(r["retained_adj_pct"]) if r["retained_adj_pct"] else None
            d["lo"] = float(r["ci95_lo"]) if r["ci95_lo"] else None
            d["hi"] = float(r["ci95_hi"]) if r["ci95_hi"] else None
            d["kld"] = float(r["kld_mean"]) if r["kld_mean"] else None
            d["same_top"] = float(r["same_top_p_pct"]) if r["same_top_p_pct"] else None
        elif r.get("acc_quant"):
            d["tasks"][r["task"]] = (float(r["acc_ref"]), float(r["acc_quant"]), int(r["n_tasks"] or 0))
    return by


def mc_points(by, pm):
    """One point per (model, non-reference quant) with tasks: absolute change (pts, mean of the three tasks) and
    its conservative half-width; relative chance-adjusted retention (csv mean row)."""
    pts = []
    for m, qs in by.items():
        for q, d in qs.items():
            if q == d["ref"] or not d["tasks"]:
                continue
            tk = d["tasks"]
            diffs = [100 * (a_q - a_r) for (a_r, a_q, n) in tk.values()]
            half = math.sqrt(sum((100 * binom_half(a_r, n)) ** 2 + (100 * binom_half(a_q, n)) ** 2
                                 for (a_r, a_q, n) in tk.values())) / len(tk)
            ref_acc = 100 * statistics.mean(a_r for (a_r, _, _) in tk.values())
            pts.append(dict(model=m, quant=q, cls=BITCLASS.get(q), bpw=d["bpw"], ref=d["ref"],
                            stratum="bf16" if d["ref"] in ("BF16", "F16") else "q8", abs=statistics.mean(diffs),
                            half=half, ret=d.get("ret"), lo=d.get("lo"), hi=d.get("hi"), kld=d.get("kld"),
                            size=size_of(m, pm), fam=family(m), ref_acc=ref_acc,
                            per_task={t: 100 * (v[1] - v[0]) for t, v in tk.items()},
                            n_items={t: v[2] for t, v in tk.items()}))
    return pts


def load_embed(root):
    """Embedding nDCG@10 on the SciFact subset. {model: {key: [rows]}}, key in FP32, INT8-DYNAMIC, W4-RTN (PyTorch)
    and GGUF:<quant> (converted in-job)."""
    by = defaultdict(lambda: defaultdict(list))
    for f in sorted(glob.glob(str(root / "bench" / "results" / "*.csv"))):
        for r in csv.DictReader(open(f)):
            if r.get("test") != "ndcg10_scifact_subset" or r.get("status") != "ok" or not r.get("value_mean"):
                continue
            conv = (r.get("variant_file") or "").startswith("converted:")
            if conv:
                key = "GGUF:" + r["quant"]
            elif (r.get("backend") or "").startswith("pytorch"):
                key = r["quant"]
            else:
                continue
            by[r["model_id"]][key].append(r)
    return by


def emb_value(rows):
    return statistics.median(float(r["value_mean"]) for r in rows)


def embed_pairs(by, pm):
    out = {"int8": [], "w4": [], "w8": [], "gguf": []}
    for m, d in by.items():
        if "FP32" in d:
            ref = emb_value(d["FP32"])
            if ref < 5:            # nDCG@10 below 5 points: the model does not retrieve; ratios meaningless
                continue
            for key, lab in (("INT8-DYNAMIC", "int8"), ("W4-RTN", "w4"), ("W8-RTN", "w8")):
                if key in d:
                    v = emb_value(d[key])
                    out[lab].append(dict(model=m, ref=ref, q=v, abs=v - ref, ret=100 * v / ref, size=size_of(m, pm),
                                         fam=family(m)))
        if "GGUF:F16" in d:
            f16 = emb_value(d["GGUF:F16"])
            fp32 = emb_value(d["FP32"]) if "FP32" in d else None
            if fp32 is None or abs(f16 - fp32) > PIPE_TOL or f16 < 5:
                continue
            row = dict(model=m, ref=f16, size=size_of(m, pm), fam=family(m))
            for q in ("Q8_0", "Q4_K_M", "Q4_0", "Q6_K", "Q2_K"):
                if "GGUF:" + q in d:
                    row[q] = emb_value(d["GGUF:" + q])
            out["gguf"].append(row)
    return out


def load_rerank(root):
    g = defaultdict(dict)
    for f in sorted((root / "data/measured/quality").glob("rerank_*.csv")):
        for r in csv.DictReader(f.open()):
            if r.get("evidence_level") != "MEASURED":
                continue
            prec = r["settings"].split(";")[-1].strip()
            ex = json.loads(r["extra"]) if r.get("extra") else {}
            g[r["source_model"]][prec] = dict(v=100 * float(r["value"]), ci=[100 * c for c in ex.get("ci95", [])],
                                              n=ex.get("n"), machine=ex.get("machine_id"), url=r["url"],
                                              settings=r["settings"])
    return {m: v for m, v in g.items() if "fp32" in v and "int8dyn" in v}


def load_gpqa(root):
    """The paired Qwen3.5-9B file with the most paired items (the one that fills the 4 forced-mode items lost to a
    failed shard from its documented re-run, tools/gpqa_paired.py --q4-extra)."""
    p = sorted((root / "docs" / "reports").glob("gpqa_paired_run48740315601_vs_48671266704*.json"))
    if not p:
        return None
    cand = [(json.loads(x.read_text()), x) for x in p]
    d, best = max(cand, key=lambda c: c[0]["modes"].get("forced", {}).get("n", 0))
    p = [best]
    rows = {}
    for f in (root / "docs" / "reports").glob("gpqa_run*.csv"):
        for r in csv.DictReader(f.open()):
            if r.get("mode") and r.get("n") == "198" and (d["q4_run"] in r["run_url"] or d["q8_run"] in r["run_url"]):
                rows[(r["quant"], r["mode"])] = r
    return dict(summary=d, rows=rows, file=p[-1].name)


def load_gguf_meta(root):
    """{(repo, file): row} from docs/reports/gguf_meta_run*.csv (tools/gguf_meta.py, GGUF header by range request)."""
    out = {}
    for p in sorted((root / "docs" / "reports").glob("gguf_meta_run*.csv")):
        for r in csv.DictReader(p.open()):
            if r["status"] == "ok":
                out[(r["repo"], r["file"])] = r
    return out


def imatrix_label(row):
    if row is None:
        return "not read"
    if row.get("has_imatrix") != "True":
        return "none"
    d = (row.get("imatrix_dataset") or row.get("imatrix_file") or "yes").split("/")[-1]
    return d


def _if_score(a):
    """IFEval score of one file from its items: mean(prompt-level strict, instruction-level strict)."""
    return 0.5 * (a[:, 1].mean() + a[:, 2].sum() / a[:, 3].sum())


RERUN_QUANT = {49635045884: "Q8_0"}   # single-shard IFEval re-runs whose merge wrote no CSV row (partial model)


def ifeval_same_build(root, pm, iters=2000, seed=SEED):
    """Same-build Q4_K_M vs Q8_0 pairs, paired by prompt from the per-prompt items of the pinned re-runs.
    Item = [prompt index, prompt strict (0/1), instructions followed (strict), instructions, truncated, tokens]."""
    import gzip
    rows = qp.load_ifeval(root, qp.SAME_BUILD_RUNS)
    items = defaultdict(dict)
    for r in qp.SAME_BUILD_RUNS:
        f = root / "docs" / "reports" / f"ifeval_items_run{r}.json.gz"
        c = root / "docs" / "reports" / f"ifeval_recheck_run{r}.csv"
        if f.exists() and c.exists():
            # one precision per run; a model whose shard failed has items but no CSV row in that run, and its
            # re-run of the failed shard (only=) fills the missing prompts: merge items by prompt index
            runq = {x["quant"] for x in csv.DictReader(c.open())} or {RERUN_QUANT.get(r)}
            assert len(runq) == 1 and None not in runq, (r, runq)
            rq = runq.pop()
            for m, it in json.load(gzip.open(f)).items():
                d = items[m].setdefault(rq, {})
                for x in it:
                    d.setdefault(x[0], x)
    # a model whose Q8_0 CSV row is missing (one shard failed, the merge skips incomplete models) but whose items
    # are complete after the shard re-run: same repository, pinned build and revision as its Q4_K_M row by design
    for m, q in rows.items():
        for a_, b_ in (("Q8_0", "Q4_K_M"), ("Q4_K_M", "Q8_0")):
            if a_ not in q and b_ in q and len(items[m].get(a_, {})) == int(q[b_]["n_prompts"]):
                q[a_] = dict(q[b_], quant=a_, measured="", n_prompts=str(len(items[m][a_])))
    out = []
    rng = np.random.default_rng(seed)
    for m, q in sorted(rows.items()):
        if not ("Q8_0" in q and "Q4_K_M" in q and "Q8_0" in items[m] and "Q4_K_M" in items[m]):
            continue
        r8, r4 = q["Q8_0"], q["Q4_K_M"]
        if r8["variant_repo"] != r4["variant_repo"]:
            continue
        i8, i4 = items[m]["Q8_0"], items[m]["Q4_K_M"]
        ids = sorted(set(i8) & set(i4))
        a8 = np.array([i8[i] for i in ids], float)
        a4 = np.array([i4[i] for i in ids], float)
        s8, s4 = 100 * _if_score(a8), 100 * _if_score(a4)
        for sc_, r_ in ((s8, r8), (s4, r4)):   # a row from a single-shard re-run covers only that shard
            if r_["measured"] and int(r_["n_prompts"]) == len(ids):
                assert abs(sc_ - 100 * float(r_["measured"])) < 0.06, m
        idx = rng.integers(0, len(ids), (iters, len(ids)))     # paired bootstrap: same prompts for both files

        def sc(a):
            return 50 * (a[idx, 1].mean(1) + a[idx, 2].sum(1) / a[idx, 3].sum(1))
        bd = sc(a4) - sc(a8)
        out.append(dict(model=m, q8=s8, q4=s4, d=s4 - s8, ratio=100 * s4 / s8, n=len(ids),
                        lo=float(np.percentile(bd, 2.5)), hi=float(np.percentile(bd, 97.5)),
                        pdiff=a4[:, 1] - a8[:, 1], size=size_of(m, pm),
                        trunc8=100 * a8[:, 4].mean(), trunc4=100 * a4[:, 4].mean(),
                        build8=r8["llama_build"], build4=r4["llama_build"],
                        rev8=r8.get("revision", ""), rev4=r4.get("revision", ""), repo=r8["variant_repo"]))
    return out


# ----------------------------------------------------------------------------------------------- analysis
def analyse(root, nums, atlas):
    pm = params_map(atlas)
    res = {}
    S = nums.set

    # ------------------------------------------------------------ C1 MC ladders
    by = load_mc(root)
    pts = mc_points(by, pm)
    res["mc"] = pts
    S("acl.rq2.mc.models", len(by))
    S("acl.rq2.mc.models.acc", len({p["model"] for p in pts}))
    S("acl.rq2.mc.models.bf16", len({p["model"] for p in pts if p["stratum"] == "bf16"}))
    S("acl.rq2.mc.models.qeight", len({p["model"] for p in pts if p["stratum"] == "q8"}))
    S("acl.rq2.mc.files", len(pts))
    # one population for the accuracy ladder (reviewers: "12 vs 13"): models with accuracy rows; the 13th model
    # (SmolLM2) has KLD/reference rows only. Bit range = nominal classes present, plus actual on-disk bpw range.
    S("acl.rq2.mc.ladder.n", len({p["model"] for p in pts}))
    S("acl.rq2.mc.ladder.nbf", len({p["model"] for p in pts if p["stratum"] == "bf16"}))
    S("acl.rq2.mc.ladder.nqe", len({p["model"] for p in pts if p["stratum"] == "q8"}))
    S("acl.rq2.mc.ladder.bitmin", min(p["cls"] for p in pts if p["cls"]))
    S("acl.rq2.mc.ladder.bitmax", max(p["cls"] for p in pts if p["cls"]))
    S("acl.rq2.mc.ladder.bpwmin", min(p["bpw"] for p in pts), "{:.1f}")
    S("acl.rq2.mc.ladder.bpwmax", max(p["bpw"] for p in pts), "{:.1f}")
    S("acl.rq2.mc.ladder.nall", len(by))
    # protocol facts quoted in the text (from ifeval/run.py, ifeval/merge.py, gpqa/run.py)
    S("acl.rq2.proto.template", "the chat template embedded in each GGUF file (llama-server --jinja)")
    S("acl.rq2.ci.smalln", SMALL_N)
    S("acl.rq2.proto.ifeval.agg", "the mean of prompt-level and instruction-level strict accuracy")
    S("acl.rq2.proto.gpqa.extract", "the last ``Answer: X'' letter after the thinking block; no letter counts as wrong")
    S("acl.rq2.mc.quanttypes", len({p["quant"] for p in pts}))
    S("acl.rq2.mc.items.min", min(min(p["n_items"].values()) for p in pts))
    S("acl.rq2.mc.items.max", max(max(p["n_items"].values()) for p in pts))
    S("acl.rq2.mc.half.median", statistics.median(p["half"] for p in pts), "{:.1f}")
    ladder = {}
    for stratum in ("bf16", "q8"):
        for c in (8, 6, 5, 4, 3, 2, 1):
            g = [p for p in pts if p["stratum"] == stratum and p["cls"] == c]
            if stratum == "q8" and c == 8:
                continue
            # one value per model: the median over that model's files in this bit class
            per = defaultdict(list)
            for p in g:
                per[p["model"]].append(p)
            if not per:
                continue
            a = [statistics.median(x["abs"] for x in v) for v in per.values()]
            rr = [statistics.median(x["ret"] for x in v if x["ret"] is not None) for v in per.values()
                  if any(x["ret"] is not None for x in v)]
            kk = [statistics.median(x["kld"] for x in v if x["kld"] is not None) for v in per.values()
                  if any(x["kld"] is not None for x in v)]
            alo, ahi = boot_ci(a)
            rlo, rhi = boot_ci(rr)
            ladder[(stratum, c)] = dict(n=len(per), abs=statistics.median(a), alo=alo, ahi=ahi,
                                        ret=statistics.median(rr) if rr else None, rlo=rlo, rhi=rhi,
                                        kld=statistics.median(kk) if kk else None,
                                        beyond=sum(1 for v in per.values() for x in v if abs(x["abs"]) > x["half"] and x["abs"] < 0),
                                        nfiles=len(g), bpw=statistics.median(x["bpw"] for x in g))
            k = f"acl.rq2.mc.{stratum}.b{c}"
            L = ladder[(stratum, c)]
            S(k + ".n", L["n"])
            S(k + ".nfiles", L["nfiles"])
            S(k + ".abs", sg(L["abs"]))
            if not math.isnan(alo):
                S(k + ".abslo", sg(alo)); S(k + ".abshi", sg(ahi))
            if L["ret"] is not None:
                S(k + ".ret", f"{L['ret']:.0f}")
                if not math.isnan(rlo):
                    S(k + ".retlo", f"{rlo:.0f}"); S(k + ".rethi", f"{rhi:.0f}")
            if L["kld"] is not None:
                S(k + ".kld", L["kld"], "{:.3f}")
            S(k + ".beyond", L["beyond"])
            S(k + ".bpw", L["bpw"], "{:.1f}")
    res["ladder"] = ladder

    # KLD (all 13 models incl. SmolLM2) at Q4_K_M and Q8_0, by size and family
    kld = {}
    mc_bf16 = {p["model"] for p in pts if p["stratum"] == "bf16"}
    for m, qs in by.items():
        if m not in mc_bf16:
            continue
        for q in ("Q8_0", "Q4_K_M", "Q2_K"):
            if q in qs and qs[q].get("kld") is not None and qs[q]["ref"] in ("BF16", "F16"):
                kld.setdefault(q, {})[m] = qs[q]["kld"]
    res["kld"] = kld
    for q, d in kld.items():
        tag = q.replace("_", "").lower()
        S(f"acl.rq2.kld.{tag}.n", len(d))
        S(f"acl.rq2.kld.{tag}.median", statistics.median(d.values()), "{:.3f}")
        S(f"acl.rq2.kld.{tag}.min", min(d.values()), "{:.3f}")
        S(f"acl.rq2.kld.{tag}.max", max(d.values()), "{:.3f}")
        if len(d) >= 4:
            ms = list(d)
            S(f"acl.rq2.kld.{tag}.sizerho", spearman([size_of(m, pm) for m in ms], [d[m] for m in ms]), "{:.2f}")
    # MC size effect within the BF16 stratum (<=4B), at ~4 and ~2 bits
    for c in (4, 2):
        g = defaultdict(list)
        for p in pts:
            if p["stratum"] == "bf16" and p["cls"] == c:
                g[p["model"]].append(p)
        if len(g) >= 4:
            ms = list(g)
            S(f"acl.rq2.mc.b{c}.sizerho.abs", spearman([size_of(m, pm) for m in ms],
                                                   [statistics.median(x["abs"] for x in g[m]) for m in ms]), "{:.2f}")
            S(f"acl.rq2.mc.b{c}.qualrho.abs", spearman([g[m][0]["ref_acc"] for m in ms],
                                                   [statistics.median(x["abs"] for x in g[m]) for m in ms]), "{:.2f}")
            S(f"acl.rq2.mc.b{c}.sizerho.ret", spearman([size_of(m, pm) for m in ms],
                                                   [statistics.median(x["ret"] for x in g[m]) for m in ms]), "{:.2f}")
            S(f"acl.rq2.mc.b{c}.qualrho.ret", spearman([g[m][0]["ref_acc"] for m in ms],
                                                   [statistics.median(x["ret"] for x in g[m]) for m in ms]), "{:.2f}")
            S(f"acl.rq2.mc.b{c}.nmodels", len(ms))
            S(f"acl.rq2.mc.b{c}.bpw.median", statistics.median(x["bpw"] for v in g.values() for x in v), "{:.1f}")
    # per task at Q4_K_M vs the reference (both strata), absolute pts
    for t in MC_TASKS:
        v = [p["per_task"][t] for p in pts if p["quant"] == "Q4_K_M" and t in p["per_task"]]
        if v:
            lo, hi = boot_ci(v)
            S(f"acl.rq2.mc.q4km.{t.replace('_', '')}.n", len(v))
            S(f"acl.rq2.mc.q4km.{t.replace('_', '')}.median", sg(statistics.median(v)))
            S(f"acl.rq2.mc.q4km.{t.replace('_', '')}.lo", sg(lo)); S(f"acl.rq2.mc.q4km.{t.replace('_', '')}.hi", sg(hi))
    # most aggressive class that keeps >= 95% (median) in the BF16 stratum
    keep = [c for c in (8, 6, 5, 4, 3, 2, 1) if ladder.get(("bf16", c), {}).get("ret") is not None
            and ladder[("bf16", c)]["ret"] >= 95]
    if keep:
        S("acl.rq2.mc.bf16.min95bits", min(keep))

    # ------------------------------------------------------------ C2 IFEval Q4_K_M vs Q8_0 (same repo)
    pairs, n_models, n_both = qp.ifeval_pairs(root)
    ifl = qp.load_ifeval(root)
    for p in pairs:
        p["repo"] = ifl[p["model"]]["Q8_0"]["variant_repo"]
        p["file8"] = ifl[p["model"]]["Q8_0"]["variant_file"]
        p["file4"] = ifl[p["model"]]["Q4_K_M"]["variant_file"]
    for p in pairs:
        p["size"] = size_of(p["model"], pm)
        p["fam"] = family(p["model"])
    res["if"] = pairs
    d = [p["d"] for p in pairs]
    lo, hi = boot_ci(d)
    rr = [p["ratio"] for p in pairs]
    rlo, rhi = boot_ci(rr)
    S("acl.rq2.if.n", len(pairs))
    S("acl.rq2.if.abs", sg(statistics.median(d))); S("acl.rq2.if.abslo", sg(lo)); S("acl.rq2.if.abshi", sg(hi))
    S("acl.rq2.if.ret", f1(statistics.median(rr))); S("acl.rq2.if.retlo", f1(rlo)); S("acl.rq2.if.rethi", f1(rhi))
    pval, _ = qp.wilcoxon_exact(d)
    S("acl.rq2.if.p", pval, "{:.3f}")
    S("acl.rq2.if.nneg", sum(x < 0 for x in d))
    S("acl.rq2.if.beyond", sum(1 for p in pairs if abs(p["d"]) > p["half"]))
    S("acl.rq2.if.half.median", statistics.median(p["half"] for p in pairs), "{:.1f}")
    S("acl.rq2.if.sizerho", spearman([p["size"] for p in pairs], d), "{:.2f}")
    EQ["_ifsizerho"] = spearman([p["size"] for p in pairs if p["size"]], [p["d"] for p in pairs if p["size"]])
    S("acl.rq2.if.qualrho", spearman([p["q8"] for p in pairs], d), "{:.2f}")
    S("acl.rq2.if.qualrho.ret", spearman([p["q8"] for p in pairs], rr), "{:.2f}")
    # size bands
    for lab, lo_b, hi_b in (("lt2", 0, 2), ("two4", 2, 4.5), ("gt4", 4.5, 99)):
        g = [p["d"] for p in pairs if p["size"] is not None and lo_b <= p["size"] < hi_b]
        if g:
            S(f"acl.rq2.if.size.{lab}.n", len(g))
            S(f"acl.rq2.if.size.{lab}.abs", sg(statistics.median(g)))
    fam = defaultdict(list)
    for p in pairs:
        fam[p["fam"]].append(p["d"])
    res["if_fam"] = fam
    for f_, v in fam.items():
        if len(v) >= 3:
            S(f"acl.rq2.if.fam.{f_.lower()}.n", len(v))
            S(f"acl.rq2.if.fam.{f_.lower()}.abs", sg(statistics.median(v)))
    S("acl.rq2.if.fam.k", sum(1 for v in fam.values() if len(v) >= 3))
    # quality tertiles at Q8_0
    q8s = sorted(p["q8"] for p in pairs)
    t1, t2 = q8s[len(q8s) // 3], q8s[2 * len(q8s) // 3]
    for lab, cond in (("low", lambda x: x < t1), ("mid", lambda x: t1 <= x < t2), ("high", lambda x: x >= t2)):
        g = [p["d"] for p in pairs if cond(p["q8"])]
        if g:
            S(f"acl.rq2.if.qual.{lab}.n", len(g)); S(f"acl.rq2.if.qual.{lab}.abs", sg(statistics.median(g)))
    S("acl.rq2.if.builds", len({p["build8"] for p in pairs} | {p["build4"] for p in pairs}))
    S("acl.rq2.if.samebuild.n", sum(p["build8"] == p["build4"] for p in pairs))
    S("acl.rq2.if.build.qeight", " / ".join(sorted({p["build8"] for p in pairs})))
    S("acl.rq2.if.build.qfour", " / ".join(sorted({p["build4"] for p in pairs})))
    S("acl.rq2.if.samemachine.n", sum(p["machine8"] == p["machine4"] for p in pairs))
    worst = min(pairs, key=lambda p: p["d"])
    S("acl.rq2.if.worst", sg(worst["d"])); S("acl.rq2.if.worstname", short(worst["model"]))

    # ------------------------------------------------------------ C2s IFEval same-build re-run (main estimate)
    sb = ifeval_same_build(root, pm)
    res["if_same"] = sb
    if sb:
        dsb = [p["d"] for p in sb]
        slo, shi = boot_ci(dsb)
        rsb = [p["ratio"] for p in sb]
        srlo, srhi = boot_ci(rsb)
        k = "acl.rq2.if.same"
        S(k + ".n", len(sb))
        S(k + ".abs", sg(statistics.median(dsb))); S(k + ".abslo", sg(slo)); S(k + ".abshi", sg(shi))
        S(k + ".mean", sg(statistics.mean(dsb)))
        S(k + ".ret", f1(statistics.median(rsb))); S(k + ".retlo", f1(srlo)); S(k + ".rethi", f1(srhi))
        S(k + ".p", qp.wilcoxon_exact(dsb)[0], "{:.3f}")
        S(k + ".nneg", sum(x < 0 for x in dsb))
        S(k + ".beyond", sum(1 for p in sb if p["lo"] > 0 or p["hi"] < 0))
        S(k + ".half.median", statistics.median((p["hi"] - p["lo"]) / 2 for p in sb), "{:.1f}")
        EQ["_ifsizerho"] = spearman([p["size"] for p in sb if p["size"]], [p["d"] for p in sb if p["size"]])
        for p in sb:
            p["half"] = (p["hi"] - p["lo"]) / 2
            p["fam"] = family(p["model"])
        S(k + ".sizerho", spearman([p["size"] for p in sb], dsb), "{:.2f}")
        S(k + ".mde", mde_rho(len(sb)), "{:.2f}")
        S(k + ".build", " / ".join(sorted({p["build8"] for p in sb} | {p["build4"] for p in sb})))
        S(k + ".samebuild.n", sum(p["build8"] == p["build4"] for p in sb))
        S(k + ".pinned.n", sum(bool(p["rev8"]) and p["rev8"] == p["rev4"] for p in sb))
        S(k + ".prompts", sb[0]["n"])
        S(k + ".trunc.qeight", statistics.median(p["trunc8"] for p in sb), "{:.1f}")
        S(k + ".trunc.qfour", statistics.median(p["trunc4"] for p in sb), "{:.1f}")
        # all prompts of all models pooled: change in prompt-level strict accuracy (paired by prompt)
        pooled = np.concatenate([p["pdiff"] for p in sb])
        S(k + ".pooled.prompt", sg(100 * pooled.mean()))
        S(k + ".pooled.flipdown", int((pooled < 0).sum()), "{:,}"); S(k + ".pooled.flipup", int((pooled > 0).sum()), "{:,}")
        S(k + ".pooled.items", len(pooled), "{:,}")
        worst = min(sb, key=lambda p: p["d"])
        S(k + ".worst", sg(worst["d"])); S(k + ".worstname", short(worst["model"]))
        equivalence(S, k, dsb)
        # same-file between-build noise floor: each file's score on the original build (b13035 / b13119) against the
        # same file (same repository; SHA-256 unchanged per the pinning table) on the pinned build
        leg = qp.load_ifeval(root)
        nz, nzq = [], defaultdict(list)
        for p in sb:
            for qn, sk in (("Q8_0", "q8"), ("Q4_K_M", "q4")):
                r_ = leg.get(p["model"], {}).get(qn)
                if r_ and r_["variant_file"] and r_["variant_repo"] == p["repo"]:
                    v = abs(100 * float(r_["measured"]) - p[sk])
                    nz.append(v); nzq[sk].append(v)
        if nz:
            kk = "acl.rq2.if.noise"
            S(kk + ".n", len(nz)); S(kk + ".median", statistics.median(nz), "{:.1f}")
            S(kk + ".pninety", float(np.percentile(nz, 90)), "{:.1f}"); S(kk + ".max", max(nz), "{:.1f}")
            S(kk + ".pninetyfive", float(np.percentile(nz, 95)), "{:.1f}")
            for sk, v in nzq.items():
                S(f"{kk}.{sk}.median", statistics.median(v), "{:.1f}"); S(f"{kk}.{sk}.n", len(v))
            med, p95 = statistics.median(nz), float(np.percentile(nz, 95))
            S(kk + ".beyond.median", sum(abs(p["d"]) > med for p in sb))
            S(kk + ".beyond.pninetyfive", sum(abs(p["d"]) > p95 for p in sb))
            S(kk + ".beyond.max", sum(abs(p["d"]) > max(nz) for p in sb))
            S(kk + ".beyond.both", sum(1 for p in sb if (p["lo"] > 0 or p["hi"] < 0) and abs(p["d"]) > p95))
            res["if_noise"] = nz
        # agreement with the original (different-build) pairs: sensitivity row
        old = {p["model"]: p["d"] for p in pairs}
        both = [(old[p["model"]], p["d"]) for p in sb if p["model"] in old]
        if len(both) >= 4:
            S(k + ".vsold.n", len(both))
            S(k + ".vsold.rho", spearman([a for a, _ in both], [b for _, b in both]), "{:.2f}")
            S(k + ".vsold.mad", statistics.median(abs(a - b) for a, b in both), "{:.1f}")
            S(k + ".vsold.shift", sg(statistics.median(b - a for a, b in both)))

    # ------------------------------------------------------------ C3 GPQA
    gp = load_gpqa(root)
    res["gpqa"] = gp
    if gp:
        for mode, v in gp["summary"]["modes"].items():
            k = f"acl.rq2.gpqa.{mode}"
            S(k + ".n", v["n"])
            S(k + ".qeight", f1(v["acc_q8"])); S(k + ".qfour", f1(v["acc_q4"]))
            S(k + ".abs", sg(-v["diff"])); S(k + ".abslo", sg(-v["diff_hi"])); S(k + ".abshi", sg(-v["diff_lo"]))
            S(k + ".ret", f1(100 * v["acc_q4"] / v["acc_q8"]))
            S(k + ".p", v["mcnemar_p"], "{:.3f}")
            S(k + ".discq8", v["q8_only"]); S(k + ".discq4", v["q4_only"])
        for (q, mode), r in gp["rows"].items():
            k = f"acl.rq2.gpqa.{mode}.{q.replace('_', '').lower()}"
            S(k + ".trunc", r["truncated"])
            S(k + ".truncpct", 100 * int(r["truncated"]) / int(r["n"]))
            S(k + ".medtok", int(float(r["median_tokens"])), "{:,}")
            S(k + ".build", r["llama_build"])
        rc = gp["summary"].get("rerun_check") or {}
        if rc.get("forced"):
            S("acl.rq2.gpqa.forced.filled", len(rc["forced"]["filled"]))
            S("acl.rq2.gpqa.forced.rerun.overlap", rc["forced"]["overlap"])
            S("acl.rq2.gpqa.forced.rerun.identical", rc["forced"]["identical"])
        S("acl.rq2.gpqa.file", gp["file"])
        S("acl.rq2.gpqa.model", gp["rows"][next(iter(gp["rows"]))]["model_id"].split("/")[-1])
        S("acl.rq2.gpqa.budget", gp["rows"][next(iter(gp["rows"]))]["budget_tokens"], "{:,}")

    # ------------------------------------------------------------ C4 embeddings
    eby = load_embed(root)
    ep = embed_pairs(eby, pm)
    res["emb"] = ep
    for lab in ("int8", "w4", "w8"):
        v = ep[lab]
        if not v:
            continue
        a = [x["abs"] for x in v]
        r_ = [x["ret"] for x in v]
        alo, ahi = boot_ci(a)
        rlo, rhi = boot_ci(r_)
        k = f"acl.rq2.emb.{lab}"
        S(k + ".n", len(v))
        S(k + ".abs", sg(statistics.median(a))); S(k + ".abslo", sg(alo)); S(k + ".abshi", sg(ahi))
        S(k + ".ret", f1(statistics.median(r_))); S(k + ".retlo", f1(rlo)); S(k + ".rethi", f1(rhi))
        S(k + ".n95", sum(x >= 95 for x in r_))
        S(k + ".pct95", 100 * sum(x >= 95 for x in r_) / len(r_))
        S(k + ".n80", sum(x < 80 for x in r_))
        S(k + ".qualrho", spearman([x["ref"] for x in v], r_), "{:.2f}")
        sized = [x for x in v if x["size"]]
        S(k + ".sizerho", spearman([x["size"] for x in sized], [x["ret"] for x in sized]), "{:.2f}")
        S(k + ".nsized", len(sized))
        for blab, lo_b, hi_b in (("lt01", 0, 0.15), ("lt1", 0.15, 1.0), ("ge1", 1.0, 99)):
            g = [x["ret"] for x in sized if lo_b <= x["size"] < hi_b]
            if g:
                S(f"{k}.size.{blab}.n", len(g)); S(f"{k}.size.{blab}.ret", f1(statistics.median(g)))
                S(f"{k}.size.{blab}.pct95", 100 * sum(y >= 95 for y in g) / len(g))
        # original quality tertiles
        refs = sorted(x["ref"] for x in v)
        t1, t2 = refs[len(refs) // 3], refs[2 * len(refs) // 3]
        for qlab, cond in (("low", lambda z: z < t1), ("mid", lambda z: t1 <= z < t2), ("high", lambda z: z >= t2)):
            g = [x["ret"] for x in v if cond(x["ref"])]
            S(f"{k}.qual.{qlab}.ret", f1(statistics.median(g)))
            S(f"{k}.qual.{qlab}.pct95", 100 * sum(y >= 95 for y in g) / len(g))
        fam = defaultdict(list)
        for x in v:
            fam[x["fam"]].append(x["ret"])
        for f_, g in fam.items():
            if len(g) >= 8:
                S(f"{k}.fam.{f_.lower().replace('-', '')}.n", len(g))
                S(f"{k}.fam.{f_.lower().replace('-', '')}.ret", f1(statistics.median(g)))
    S("acl.rq2.emb.models", len(eby))
    g = ep["gguf"]
    S("acl.rq2.emb.gguf.n", len(g))
    for q in ("Q8_0", "Q4_K_M", "Q4_0"):
        v = [x for x in g if q in x]
        if v:
            a = [x[q] - x["ref"] for x in v]
            r_ = [100 * x[q] / x["ref"] for x in v]
            alo, ahi = boot_ci(a)
            k = f"acl.rq2.emb.gguf.{q.replace('_', '').lower()}"
            S(k + ".n", len(v)); S(k + ".abs", sg(statistics.median(a))); S(k + ".abslo", sg(alo)); S(k + ".abshi", sg(ahi))
            S(k + ".ret", f1(statistics.median(r_))); S(k + ".n95", sum(x >= 95 for x in r_))
    v = [x for x in g if "Q8_0" in x and "Q4_K_M" in x]
    res["emb_q4q8"] = [x["Q4_K_M"] - x["Q8_0"] for x in v]
    if v:
        S("acl.rq2.emb.gguf.q4vq8.n", len(v))
        S("acl.rq2.emb.gguf.q4vq8.abs", sg(statistics.median(res["emb_q4q8"])))
        lo, hi = boot_ci(res["emb_q4q8"])
        S("acl.rq2.emb.gguf.q4vq8.abslo", sg(lo)); S("acl.rq2.emb.gguf.q4vq8.abshi", sg(hi))

    # ------------------------------------------------------------ C5 rerankers
    rk = load_rerank(root)
    res["rerank"] = rk
    if rk:
        a = [v["int8dyn"]["v"] - v["fp32"]["v"] for v in rk.values()]
        r_ = [100 * v["int8dyn"]["v"] / v["fp32"]["v"] for v in rk.values()]
        lo, hi = boot_ci(a)
        S("acl.rq2.rr.n", len(rk)); S("acl.rq2.rr.abs", sg(statistics.median(a))); S("acl.rq2.rr.abslo", sg(lo)); S("acl.rq2.rr.abshi", sg(hi))
        S("acl.rq2.rr.ret", f1(statistics.median(r_))); S("acl.rq2.rr.n95", sum(x >= 95 for x in r_))
        S("acl.rq2.rr.min", f1(min(r_)))

    # ------------------------------------------------------------ task-type contrast at Q4_K_M vs Q8_0
    tt = []
    for t in MC_TASKS:
        v = []
        for m, qs in by.items():
            if "Q4_K_M" in qs and "Q8_0" in qs and t in qs["Q4_K_M"]["tasks"] and t in qs["Q8_0"]["tasks"]:
                v.append(100 * (qs["Q4_K_M"]["tasks"][t][1] - qs["Q8_0"]["tasks"][t][1]))
            elif "Q4_K_M" in qs and qs["Q4_K_M"]["ref"] == "Q8_0" and t in qs["Q4_K_M"]["tasks"]:
                a_r, a_q, _ = qs["Q4_K_M"]["tasks"][t]
                v.append(100 * (a_q - a_r))
        tt.append(dict(task=MC_LABEL[t], kind="MC (log-likelihood)", v=v))
    if res.get("if_same"):     # main row = same-build pinned re-run; the original pairs stay as a sensitivity row
        tt.append(dict(task="IFEval", kind="generation", v=[p["d"] for p in res["if_same"]]))
        tt.append(dict(task="IFEval diff builds", kind="generation (sensitivity)", v=d, fig=False))
    else:
        tt.append(dict(task="IFEval", kind="generation", v=d))
    if res.get("emb_q4q8"):
        tt.append(dict(task="SciFact nDCG", kind="embedding", v=res["emb_q4q8"]))
    if gp:
        for mode, lab in (("nothink", "GPQA no think"), ("forced", "GPQA think")):
            m_ = gp["summary"]["modes"].get(mode)
            if m_:
                tt.append(dict(task=lab, kind="generation (1 model)", v=[-m_["diff"]], lo=-m_["diff_hi"], hi=-m_["diff_lo"]))
    for x in tt:
        if len(x["v"]) >= 2:
            x["med"] = statistics.median(x["v"])
            x["lo"], x["hi"] = boot_ci(x["v"])
        else:
            x["med"] = x["v"][0]
        key = re.sub(r"[^a-z]", "", x["task"].lower())
        S(f"acl.rq2.tt.{key}.n", len(x["v"])); S(f"acl.rq2.tt.{key}.abs", sg(x["med"]))
        if not math.isnan(x.get("lo", float("nan"))):
            S(f"acl.rq2.tt.{key}.lo", sg(x["lo"])); S(f"acl.rq2.tt.{key}.hi", sg(x["hi"]))
    res["tasktype"] = tt

    # ------------------------------------------------------------ equivalence (TOST) instead of "no difference"
    for x in tt:
        key = "acl.rq2.eq.tt." + re.sub(r"[^a-z]", "", x["task"].lower())
        if len(x["v"]) >= 3:
            equivalence(S, key, x["v"])
    for c in (8, 4):
        per = defaultdict(list)
        for p in pts:
            if p["stratum"] == "bf16" and p["cls"] == c:
                per[p["model"]].append(p["abs"])
        equivalence(S, f"acl.rq2.eq.mc.bf16.b{c}", [statistics.median(v) for v in per.values()])
    equivalence(S, "acl.rq2.eq.emb.w4", [x["abs"] for x in ep["w4"]])
    equivalence(S, "acl.rq2.eq.emb.ggufqfour", [x["Q4_K_M"] - x["ref"] for x in ep["gguf"] if "Q4_K_M" in x])
    if rk:
        equivalence(S, "acl.rq2.eq.rr", [v["int8dyn"]["v"] - v["fp32"]["v"] for v in rk.values()])
    if gp:   # item-level paired bootstrap of the accuracy difference (Q4 - Q8), 90% CI
        for mode in ("nothink", "forced"):
            m_ = gp["summary"]["modes"].get(mode)
            if not m_:
                continue
            ks = sorted(set(m_["items_q8"]) & set(m_["items_q4"]))
            d_ = [100 * (m_["items_q4"][k] - m_["items_q8"][k]) for k in ks]
            equivalence(S, f"acl.rq2.eq.gpqa.{mode}", d_, margins=(2.0, 5.0), stat=np.mean)
    # minimum detectable correlation for the size / quality / family analyses
    S("acl.rq2.mde.if", mde_rho(len(pairs)), "{:.2f}")
    S("acl.rq2.mde.mcbfour", mde_rho(len({p["model"] for p in pts if p["stratum"] == "bf16" and p["cls"] == 4})), "{:.2f}")
    S("acl.rq2.mde.mcbtwo", mde_rho(len({p["model"] for p in pts if p["stratum"] == "bf16" and p["cls"] == 2})), "{:.2f}")
    S("acl.rq2.mde.emb", mde_rho(len(ep["int8"])), "{:.2f}")

    # ------------------------------------------------------------ ranking stability
    ranks = []
    ifr = {p["model"]: p["q8"] for p in pairs}
    ifq = {p["model"]: p["q4"] for p in pairs}
    ifh = {p["model"]: p["half"] / math.sqrt(2) for p in pairs}       # per-file half-width (both files ~equal)
    if res.get("if_same"):      # main = same-build pinned re-run; the original pairs stay as a sensitivity row
        sb = res["if_same"]
        rs = rank_stats("IFEval Q8_0 to Q4_K_M", "ifevalsame", {p["model"]: p["q8"] for p in sb},
                        {p["model"]: p["q4"] for p in sb}, {p["model"]: p["half"] / math.sqrt(2) for p in sb})
        ranks.append(rs)
        S("acl.rq2.if.same.tau", rs["tau"], "{:.2f}")
        S("acl.rq2.if.same.taulo", rs["lo"], "{:.2f}"); S("acl.rq2.if.same.tauhi", rs["hi"], "{:.2f}")
        ro = rank_stats("IFEval Q8_0 to Q4_K_M, different builds", "ifeval", ifr, ifq, ifh)
        ro["fig"] = False
        ranks.append(ro)
    else:
        ranks.append(rank_stats("IFEval Q8_0 to Q4_K_M", "ifeval", ifr, ifq, ifh))
    for stratum, lab in (("bf16", "BF16"), ("q8", "Q8_0")):
        for q in ("Q4_K_M", "Q2_K"):
            refd, qd, hh = {}, {}, {}
            for m, qs in by.items():
                if q in qs and qs[q]["tasks"] and qs[q]["ref"] in ((("BF16", "F16") if stratum == "bf16" else ("Q8_0",))):
                    tk = qs[q]["tasks"]
                    refd[m] = 100 * statistics.mean(v[0] for v in tk.values())
                    qd[m] = 100 * statistics.mean(v[1] for v in tk.values())
                    hh[m] = 100 * math.sqrt(sum(binom_half(v[0], v[2]) ** 2 for v in tk.values())) / len(tk)
            if len(refd) >= 4:
                ranks.append(rank_stats(f"MC {lab} to {q}", f"mc.{stratum}.{q.replace('_', '').lower()}", refd, qd, hh))
    for lab, key in (("int8", "Embeddings FP32 to int8"), ("w4", "Embeddings FP32 to W4 (sim.)")):
        v = ep[lab]
        if v:
            ranks.append(rank_stats(key, "emb." + lab, {x["model"]: x["ref"] for x in v}, {x["model"]: x["q"] for x in v}))
    v = [x for x in ep["gguf"] if "Q4_K_M" in x]
    if len(v) >= 4:
        ranks.append(rank_stats("Embeddings GGUF F16 to Q4_K_M", "emb.gguf", {x["model"]: x["ref"] for x in v},
                                {x["model"]: x["Q4_K_M"] for x in v}))
    if len(rk) >= 4:
        ranks.append(rank_stats("Rerankers FP32 to int8", "rr", {m: v["fp32"]["v"] for m, v in rk.items()},
                                {m: v["int8dyn"]["v"] for m, v in rk.items()},
                                {m: (v["fp32"]["ci"][1] - v["fp32"]["ci"][0]) / 2 if v["fp32"]["ci"] else 0 for m, v in rk.items()}))
    res["ranks"] = ranks
    for r in ranks:
        key = "acl.rq2.rank." + r["key"]
        S(key + ".n", r["n"]); S(key + ".tau", r["tau"], "{:.2f}")
        if math.isnan(r["lo"]):
            S(key + ".lo", "--"); S(key + ".hi", "--")
        else:
            S(key + ".lo", r["lo"], "{:.2f}"); S(key + ".hi", r["hi"], "{:.2f}")
        S(key + ".disc", r["disc"]); S(key + ".pairs", r["pairs"])
        if r["real"] is not None:
            S(key + ".real", r["real"])
        for kk in (1, 3, 5, 10):
            if f"top{kk}" in r:
                S(key + f".top{kk}", r[f"top{kk}"])
        S(key + ".topsame", "yes" if r["top1same"] else "no")
        r["key"] = key

    # ------------------------------------------------------------ D1 descriptive: PUBLISHED original vs MEASURED file
    pub = []
    for p_ in [root / "docs" / "reports" / f"ifeval_recheck_run{r}.csv" for r in qp.LEGACY_RUNS]:
        for r in csv.DictReader(p_.open()):
            if r.get("published") and r.get("measured"):
                pub.append(dict(model=r["model_id"], quant=r["quant"], d=100 * (float(r["measured"]) - float(r["published"]))))
    res["desc"] = pub
    for q in ("Q8_0", "Q4_K_M"):
        v = [x["d"] for x in pub if x["quant"] == q]
        if v:
            lo, hi = boot_ci(v)
            k = f"acl.rq2.desc.if.{q.replace('_', '').lower()}"
            S(k + ".n", len(v)); S(k + ".abs", sg(statistics.median(v))); S(k + ".lo", sg(lo)); S(k + ".hi", sg(hi))
            S(k + ".spread", f1(np.percentile(v, 90) - np.percentile(v, 10)))

    # ------------------------------------------------------------ P1 long-context fit (PREDICTED) and M1 memcheck
    try:
        res["lc"] = longctx_fit(atlas, root, nums)
    except Exception as e:  # noqa: BLE001  (the memory block is optional; report and continue)
        print(f"[acl_quant] long-context block skipped: {e}", file=sys.stderr)
    res["mem"] = memcheck(root, nums)

    # ------------------------------------------------------------ importance-matrix calibration (GGUF headers)
    gm = load_gguf_meta(root)
    res["gguf_meta"] = gm
    if gm:
        mcf = [(qs[q]["row"]["variant_repo_id"], qs[q]["row"]["variant_file"]) for m, qs in by.items() for q in qs
               if q not in ("BF16", "F16", "Q8_0") and m in {p["model"] for p in pts}]
        mcr = [gm.get(k) for k in mcf]
        S("acl.rq2.imx.mc.files", len(mcf))
        S("acl.rq2.imx.mc.read", sum(r is not None for r in mcr))
        S("acl.rq2.imx.mc.with", sum(1 for r in mcr if r and r["has_imatrix"] == "True"))
        ifq4 = [gm.get((p["repo"], p["file4"])) for p in pairs]
        ifq8 = [gm.get((p["repo"], p["file8"])) for p in pairs]
        S("acl.rq2.imx.if.qfour.read", sum(r is not None for r in ifq4))
        S("acl.rq2.imx.if.qfour.with", sum(1 for r in ifq4 if r and r["has_imatrix"] == "True"))
        S("acl.rq2.imx.if.qeight.with", sum(1 for r in ifq8 if r and r["has_imatrix"] == "True"))
        w = [p["d"] for p, r in zip(pairs, ifq4) if r and r["has_imatrix"] == "True"]
        wo = [p["d"] for p, r in zip(pairs, ifq4) if r and r["has_imatrix"] != "True"]
        if w:
            S("acl.rq2.imx.if.with.abs", sg(statistics.median(w))); S("acl.rq2.imx.if.with.n", len(w))
        if wo:
            S("acl.rq2.imx.if.without.abs", sg(statistics.median(wo))); S("acl.rq2.imx.if.without.n", len(wo))
        S("acl.rq2.imx.datasets", len({imatrix_label(r) for r in gm.values() if r["has_imatrix"] == "True"}))
        S("acl.rq2.imx.files.read", len(gm))

    # ------------------------------------------------------------ populations (each n with its reason)
    mc_acc = {p["model"] for p in pts}
    kld_only = set(by) - mc_acc
    if_m = {p["model"] for p in pairs}
    gp_m = {r["model_id"] for r in gp["rows"].values()} if gp else set()
    S("acl.rq2.pop.lm.mc", len(mc_acc))
    S("acl.rq2.pop.lm.mc.bf16", len({p["model"] for p in pts if p["stratum"] == "bf16"}))
    S("acl.rq2.pop.lm.mc.qeight", len({p["model"] for p in pts if p["stratum"] == "q8"}))
    S("acl.rq2.pop.lm.kldonly", len(kld_only))
    S("acl.rq2.pop.lm.kldonly.name", ", ".join(short(m) for m in sorted(kld_only)))
    S("acl.rq2.pop.lm.if", len(if_m))
    S("acl.rq2.pop.lm.if.withq8", n_models)
    S("acl.rq2.pop.lm.if.both", n_both)
    S("acl.rq2.pop.lm.gpqa", len(gp_m))
    S("acl.rq2.pop.lm.mcif", len(mc_acc & if_m))
    S("acl.rq2.pop.lm.union", len(mc_acc | if_m | gp_m))
    S("acl.rq2.pop.lm.unionkld", len(mc_acc | kld_only | if_m | gp_m))
    allemb = set(eby)
    fp = {m for m, d in eby.items() if "FP32" in d}
    lowref = {m for m in fp if emb_value(eby[m]["FP32"]) < 5}
    conv = {m for m, d in eby.items() if "GGUF:F16" in d}
    S("acl.rq2.pop.emb.any", len(allemb))
    S("acl.rq2.pop.emb.fp32", len(fp))
    S("acl.rq2.pop.emb.lowref", len(lowref))
    S("acl.rq2.pop.emb.int8", len(ep["int8"]))
    S("acl.rq2.pop.emb.int8.noint8", len(fp - lowref) - len(ep["int8"]))
    S("acl.rq2.pop.emb.w4", len(ep["w4"]))
    S("acl.rq2.pop.emb.w4.notrun", len(fp - lowref) - len(ep["w4"]))
    S("acl.rq2.pop.emb.gguf.converted", len(conv))
    S("acl.rq2.pop.emb.gguf.used", len(ep["gguf"]))
    S("acl.rq2.pop.emb.gguf.failtol", len(conv) - len(ep["gguf"]))
    S("acl.rq2.pop.emb.gguf.tol", PIPE_TOL, "{:.0f}")
    S("acl.rq2.pop.emb.gguf.q4vq8", len(res.get("emb_q4q8") or []))
    S("acl.rq2.pop.rr", len(rk))

    # ------------------------------------------------------------ int8 collapse (PyTorch dynamic int8 path only)
    dec_re = re.compile(r"qwen|gemma|llama|mistral|phi-|lfm|smollm|nemotron|f2llm|e5-mistral|sfr-embedding|nv-embed|kalm|octen|linq", re.I)
    w4r = {x["model"]: x["ret"] for x in ep["w4"]}
    col = sorted([x for x in ep["int8"] if x["ret"] < 50], key=lambda x: x["ret"])
    res["collapse"] = [dict(model=x["model"], size=x["size"], ref=x["ref"], q=x["q"], ret=x["ret"], w4=w4r.get(x["model"]),
                            arch="decoder" if dec_re.search(x["model"]) else "encoder") for x in col]
    S("acl.rq2.emb.int8.collapse.n", len(col))
    S("acl.rq2.emb.int8.collapse.decoder", sum(1 for c in res["collapse"] if c["arch"] == "decoder"))
    n_dec = sum(1 for x in ep["int8"] if dec_re.search(x["model"]))
    S("acl.rq2.emb.int8.decoder.n", n_dec)
    dec = [x["ret"] for x in ep["int8"] if dec_re.search(x["model"])]
    enc = [x["ret"] for x in ep["int8"] if not dec_re.search(x["model"])]
    if dec:
        S("acl.rq2.emb.int8.decoder.ret", f1(statistics.median(dec)))
    S("acl.rq2.emb.int8.encoder.ret", f1(statistics.median(enc)))
    S("acl.rq2.emb.int8.encoder.n", len(enc))
    cw = [c["w4"] for c in res["collapse"] if c["w4"] is not None]
    if cw:
        S("acl.rq2.emb.int8.collapse.w4.n", len(cw)); S("acl.rq2.emb.int8.collapse.w4.ret", f1(statistics.median(cw)))
    w8r = {x["model"]: x["ret"] for x in ep.get("w8", [])}
    cw8 = [w8r[c["model"]] for c in res["collapse"] if c["model"] in w8r]
    if cw8:   # weight-only int8 control on the models that collapse under dynamic int8
        S("acl.rq2.emb.int8.collapse.w8.n", len(cw8)); S("acl.rq2.emb.int8.collapse.w8.ret", f1(statistics.median(cw8)))
        S("acl.rq2.emb.int8.collapse.w8.min", f1(min(cw8)))
    both = [(x["ret"], w8r[x["model"]]) for x in ep["int8"] if x["model"] in w8r]
    if both:
        S("acl.rq2.emb.w8int8.n", len(both))
        S("acl.rq2.emb.w8int8.w8ret", f1(statistics.median(b for _, b in both)))
        S("acl.rq2.emb.w8int8.int8ret", f1(statistics.median(a for a, _ in both)))

    # ------------------------------------------------------------ totals for the paper
    llm_models = {p["model"] for p in pts} | {m for m in by} | {p["model"] for p in pairs}
    if gp:
        llm_models |= {r["model_id"] for r in gp["rows"].values()}
    S("acl.rq2.llm.models", len(llm_models))
    emb_models = {x["model"] for lab in ("int8", "w4") for x in ep[lab]} | {x["model"] for x in ep["gguf"]}
    S("acl.rq2.emb.models.used", len(emb_models))
    S("acl.rq2.total.models", len(llm_models) + len(emb_models) + len(rk))
    res["llm_models"], res["emb_models"] = llm_models, emb_models
    return res


def longctx_fit(atlas, root, nums):
    import longctx as lc
    import yaml
    pipe = yaml.safe_load((root / "config/pipeline.yaml").read_text())
    models, oh = lc.load(atlas, root)
    tl = [t for t in lc.tiers(root) if t[0] == "cpu_4c_16g"]
    if not tl:
        return None
    _, cls, usable = tl[0]
    fmt_ok = pipe["format_support"].get(cls, [])
    def cls_of(b):
        return "16" if b >= 15 else ("8" if 7.5 <= b < 9 else ("4" if 4.0 <= b < 5.5 else None))
    usable_files = lambda m: [f for f in m["files"] if f["fmt"] in fmt_ok and (f["fmt"] == "gguf" or f["qm"] == "none")]  # noqa: E731
    common = {mid for mid, m in models.items() if {"16", "8", "4"} <= {cls_of(f["bits"]) for f in usable_files(m)}
              and m["kv4k"] is not None}
    nums.set("acl.rq2.lc.common", len(common), "{:,}")
    out = {}
    for ctx in (4096, 32768, 131072):
        for kvb, kvlab in ((2, "kvf16"), (1, "kvq8")):
            cnt = {"16": 0, "8": 0, "4": 0}
            for mid in common:
                m = models[mid]
                if ctx > 4096 and (m["ctx"] or 0) < lc.NATIVE_MIN[ctx]:
                    continue
                best_bits = {}
                for f in usable_files(m):
                    n = lc.need_gb(f, m["kv4k"], oh, ctx, kvb)
                    if n is None or n > usable:
                        continue
                    b = f["bits"]
                    if b >= 15:
                        best_bits["16"] = True
                    if 7.5 <= b < 9:
                        best_bits["8"] = True
                    if 4.0 <= b < 5.5:
                        best_bits["4"] = True
                for k in cnt:
                    cnt[k] += bool(best_bits.get(k))
            cnt["window"] = sum(1 for mid in common if ctx <= 4096 or (models[mid]["ctx"] or 0) >= lc.NATIVE_MIN[ctx])
            out[(ctx, kvlab)] = cnt
            for k, v in cnt.items():
                nums.set(f"acl.rq2.lc.{lc.CTX_LABEL[ctx]}.{kvlab}.b{k}", v, "{:,}")
    nums.set("acl.rq2.lc.models", len(models), "{:,}")
    nums.set("acl.rq2.lc.usable", usable, "{:.1f}")
    return out


def memcheck(root, nums):
    rows = []
    for f in sorted((root / "docs" / "reports").glob("memcheck_run*.csv")):
        for r in csv.DictReader(f.open()):
            if r.get("exit") == "0" and r.get("peak_rss_gb") and r.get("predicted_gb"):
                rows.append(dict(q=r["quant"], ratio=float(r["peak_rss_gb"]) / float(r["predicted_gb"]),
                                 disk=float(r["disk_gb"] or 0)))
    if rows:
        nums.set("acl.rq2.mem.n", len(rows))
        nums.set("acl.rq2.mem.ratio.median", statistics.median(x["ratio"] for x in rows), "{:.2f}")
        nums.set("acl.rq2.mem.ratio.max", max(x["ratio"] for x in rows), "{:.2f}")
        nums.set("acl.rq2.mem.under", sum(x["ratio"] > 1 for x in rows))
    return rows


# ----------------------------------------------------------------------------------------------- provenance
MISSING = "not logged"


def provenance(root, res):
    gm = res.get("gguf_meta") or {}
    """One row per (model, comparison). Fields named in the ACL plan; anything the logs do not hold is "not logged"
    and listed in the `missing` column."""
    rows = []
    by = load_mc(root)
    rcfg = (root / "retention" / "models.yaml")
    import yaml
    ycfg = yaml.safe_load(rcfg.read_text())
    tasks = ycfg["tasks"]
    for m, qs in sorted(by.items()):
        any_row = next(iter(qs.values()))["row"]
        ref = any_row["reference_quant"]
        refrow = qs.get(ref, {}).get("row", {})
        n_items = sorted({v[2] for d in qs.values() for v in d["tasks"].values()})
        rows.append(dict(
            model=m, comparison="MC ladder + KLD (C1)", evidence="MEASURED", repo=any_row["variant_repo_id"],
            revision=MISSING, ref_file=refrow.get("variant_file") or f"{ref} (same repo)",
            files=";".join(sorted(qs)), quant_method="llama.cpp k-/i-quants (publisher's files)",
            calibration="; ".join(sorted({imatrix_label(gm.get((d["row"]["variant_repo_id"], d["row"]["variant_file"])))
                                           for q, d in qs.items() if q not in ("BF16", "F16", "Q8_0")})),
            runtime=f"llama.cpp {any_row['llama_cpp_sha'][:7]}", hardware=any_row["runner"] + " (4 vCPU, 16 GB)",
            benchmark="ARC-C val, HellaSwag val, WinoGrande debiased; WikiText-2 test (KLD)",
            n_items="/".join(map(str, n_items)) if n_items else "KLD only: 32x512 tokens",
            prompt="llama-perplexity built-in MC scoring (no chat template)", decoding="log-likelihood scoring",
            seed="llama.cpp fixed task shuffle (seed value not logged)", repetitions="1 per file",
            run=any_row["run_url"]))
    for p in res["if"]:
        r8 = qp.load_ifeval(root)[p["model"]]
        a, b = r8["Q8_0"], r8["Q4_K_M"]
        rows.append(dict(
            model=p["model"], comparison="IFEval Q4_K_M vs Q8_0 (C2)", evidence="MEASURED", repo=a["variant_repo"],
            revision=MISSING, ref_file=a["variant_file"], files=b["variant_file"], quant_method="GGUF Q8_0 / Q4_K_M (same repo)",
            calibration=imatrix_label(gm.get((b["variant_repo"], b["variant_file"]))),
            runtime=f"llama.cpp {a['llama_build']} / {b['llama_build']}", hardware=f"{a['machine_id']} / {b['machine_id']}",
            benchmark="google/IFEval train (541 prompts)", n_items=a["n_prompts"],
            prompt=f"0-shot, model chat template {a['chat_template']}", decoding=f"greedy, max {a['max_tokens']} tokens",
            seed="0 (server seed; greedy)", repetitions="1 per file; prompt bootstrap CI",
            run=f"{a['run_url']} ; {b['run_url']}"))
    gp = res.get("gpqa")
    if gp:
        r8 = gp["rows"].get(("Q8_0", "forced")); r4 = gp["rows"].get(("Q4_K_M", "forced"))
        if r8 and r4:
            rows.append(dict(
                model=r8["model_id"], comparison="GPQA Q4_K_M vs Q8_0, think/no think (C3)", evidence="MEASURED",
                repo=r8["repo"], revision=MISSING, ref_file=r8["file"], files=r4["file"], quant_method="GGUF Q8_0 / Q4_K_M (same repo)",
                calibration=imatrix_label(gm.get((r4["repo"], r4["file"]))),
                runtime=f"llama.cpp {r8['llama_build']} / {r4['llama_build']}", hardware=r8["machine_id"],
                benchmark="GPQA Diamond (198 items)", n_items=r8["n"],
                prompt="simple-evals zero-shot CoT, options shuffled", decoding=f"greedy, budget {r8['budget_tokens']} tokens",
                seed="option shuffle 1000+k", repetitions="1 per file x mode", run=f"{r8['run_url']} ; {r4['run_url']}"))
    eby = load_embed(root)
    used = res["emb_models"]
    gguf_used = {x["model"] for x in res["emb"]["gguf"]}
    for m in sorted(used):
        d = {k: v for k, v in eby[m].items() if not k.startswith("GGUF:") or m in gguf_used}
        for key_set, lab, method in ((("FP32", "INT8-DYNAMIC", "W4-RTN"), "Embeddings PyTorch (C4a/b)",
                                      "PyTorch dynamic int8 (deployed); W4 round-to-nearest, blocks of 32 (simulated)"),
                                     (tuple(k for k in d if k.startswith("GGUF:")), "Embeddings GGUF converted (C4c)",
                                      "llama.cpp convert + quantize in-job (no imatrix)")):
            ks = [k for k in key_set if k in d]
            if len(ks) < 2:
                continue
            rr = [r for k in ks for r in d[k]]
            mach = sorted({r["machine_id"] for r in rr})
            vers = sorted({r["backend_version"] for r in rr if r.get("backend_version")})
            reps = sorted({r["n_repeats"] for r in rr})
            rows.append(dict(
                model=m, comparison=lab, evidence="MEASURED" if "W4-RTN" not in ks else "MEASURED (W4 simulated)",
                repo=rr[0].get("variant_repo") or m, revision=MISSING, ref_file="FP32 weights" if "FP32" in ks else "converted F16",
                files=";".join(k.replace("GGUF:", "") for k in ks), quant_method=method,
                calibration="none (round-to-nearest / dynamic)" if "W4-RTN" in ks or "INT8-DYNAMIC" in ks else "none (in-job llama-quantize)",
                runtime="; ".join(vers) or MISSING, hardware="; ".join(mach),
                benchmark="SciFact (mteb/scifact) test qrels, fixed corpus subset", n_items="300 queries / 1,000 docs",
                prompt="model's default query/passage formatting (sentence-transformers)", decoding="n/a (embedding)",
                seed="deterministic (no sampling)", repetitions="runs: " + ",".join(sorted({r["run_id"] for r in rr})) + f"; repeats {'/'.join(reps)}",
                run="; ".join(sorted({r["run_id"] for r in rr}))))
    for m, v in sorted(res["rerank"].items()):
        rows.append(dict(
            model=m, comparison="Rerankers int8 vs FP32 (C5)", evidence="MEASURED", repo=m, revision=MISSING,
            ref_file="FP32 weights", files="int8dyn", quant_method="PyTorch dynamic int8", calibration="none (dynamic)",
            runtime=MISSING, hardware=v["fp32"]["machine"] or MISSING, benchmark="BEIR SciFact + NFCorpus test, BM25 top-30",
            n_items=v["fp32"]["n"] or MISSING, prompt="cross-encoder (query, passage), max length 512",
            decoding="n/a (scoring)", seed="deterministic", repetitions="1 per precision",
            run=f"{v['fp32']['url']} ; {v['int8dyn']['url']}"))
    fields = ["repo", "revision", "ref_file", "files", "quant_method", "calibration", "runtime", "hardware", "benchmark", "n_items",
              "prompt", "decoding", "seed", "repetitions"]
    def scrub(x):
        return re.sub(r"https://github\.com/[^/\s]+/[^/\s]+/actions/runs/(\d+)", r"run \1", str(x))
    for r in rows:
        r["run"] = scrub(r.get("run", ""))
        miss = [f for f in fields if str(r.get(f)) in (MISSING, "", "None") or MISSING in str(r.get(f))]
        r["missing"] = ";".join(miss)
    return rows


def write_provenance(rows, out, nums):
    cols = ["model", "comparison", "evidence", "repo", "revision", "ref_file", "files", "quant_method", "calibration", "runtime",
            "hardware", "benchmark", "n_items", "prompt", "decoding", "seed", "repetitions", "run", "missing"]
    with (out / "acl_rq2_provenance.csv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in cols})
    miss = Counter(f for r in rows for f in r["missing"].split(";") if f)
    nums.set("acl.rq2.prov.rows", len(rows))
    nums.set("acl.rq2.prov.complete", sum(1 for r in rows if not r["missing"]))
    for f, c in miss.items():
        nums.set(f"acl.rq2.prov.miss.{f.replace('_', '')}", c)
    # compact LaTeX: one row per comparison block, field status (logged / partly / not logged)
    fields = [("revision", "Rev."), ("files", "Files"), ("quant_method", "Method"), ("calibration", "Calib."), ("runtime", "Runtime"),
              ("hardware", "HW"), ("benchmark", "Split"), ("n_items", "Items"), ("prompt", "Prompt"),
              ("decoding", "Decoding"), ("seed", "Seed"), ("repetitions", "Reps")]
    blocks = defaultdict(list)
    for r in rows:
        blocks[r["comparison"]].append(r)
    esc = lambda s: str(s).replace("_", r"\_").replace("&", r"\&").replace("%", r"\%")  # noqa: E731
    L = [r"% Generated by paper-acl/analyses/rq2_quant.py. Do not edit.",
         r"\begin{tabular}{@{}l r " + "c" * len(fields) + r"@{}}", r"\toprule",
         "Comparison & Models & " + " & ".join(h for _, h in fields) + r" \\", r"\midrule"]
    for comp, rs in blocks.items():
        cells = []
        for f, _ in fields:
            k = sum(1 for r in rs if f in r["missing"].split(";"))
            cells.append(r"\checkmark" if k == 0 else (r"--" if k == len(rs) else r"$\sim$"))
        L.append(f"{esc(comp)} & {len(rs)} & " + " & ".join(cells) + r" \\")
    L += [r"\bottomrule", r"\end{tabular}"]
    (out / "tab_acl_rq2_provenance.tex").write_text("\n".join(L) + "\n")
    # per-model LaTeX for the language models (C1-C3)
    L = [r"% Generated by paper-acl/analyses/rq2_quant.py. Do not edit.", r"\begin{tabular}{@{}l l l l l l@{}}", r"\toprule",
         r"Model & Comparison & Repository & Runtime & Items & Missing \\", r"\midrule"]
    for r in rows:
        if not r["comparison"].startswith(("MC", "IFEval", "GPQA")):
            continue
        L.append(" & ".join(esc(x) for x in (short(r["model"]), r["comparison"].split(" (")[0], r["repo"],
                                               r["runtime"].replace("llama.cpp ", ""), r["n_items"],
                                               r["missing"].replace(";", ", ") or "none")) + r" \\")
    L += [r"\bottomrule", r"\end{tabular}"]
    (out / "tab_acl_rq2_provenance_llm.tex").write_text("\n".join(L) + "\n")


# ----------------------------------------------------------------------------------------------- tables
def write_tables(res, out):
    esc = lambda s: str(s).replace("_", r"\_").replace("%", r"\%")  # noqa: E731
    lad = res["ladder"]
    L = [r"% Generated by paper-acl/analyses/rq2_quant.py. Do not edit.", r"\begin{tabular}{@{}l r r r l r l r@{}}", r"\toprule",
         r"Reference & Bits & On-disk bpw & Models & $\Delta$ acc.\ (pts) [95\% CI] & Retained (\%) & [95\% CI] & KLD \\", r"\midrule"]
    for st_, lab in (("bf16", r"BF16/F16, $\le$4B"), ("q8", "Q8\\_0, 7--8B")):
        first = True
        for c in (8, 6, 5, 4, 3, 2, 1):
            x = lad.get((st_, c))
            if not x:
                continue
            ci = f"[{sg(x['alo'])}, {sg(x['ahi'])}]" if not math.isnan(x["alo"]) else ""
            rci = f"[{x['rlo']:.0f}, {x['rhi']:.0f}]" if x["ret"] is not None and not math.isnan(x["rlo"]) else ""
            L.append(f"{lab if first else ''} & {c} & {x['bpw']:.1f} & {x['n']} & {sg(x['abs'])} {ci} & "
                     f"{x['ret']:.0f} & {rci} & {x['kld']:.3f} \\\\" if x["ret"] is not None and x["kld"] is not None
                     else f"{lab if first else ''} & {c} & {x['bpw']:.1f} & {x['n']} & {sg(x['abs'])} {ci} & -- & & -- \\\\")
            first = False
        L.append(r"\midrule" if st_ == "bf16" else "")
    L += [r"\bottomrule", r"\end{tabular}"]
    (out / "tab_acl_rq2_ladder.tex").write_text("\n".join(l for l in L if l) + "\n")

    L = [r"% Generated by paper-acl/analyses/rq2_quant.py. Do not edit.", r"\begin{tabular}{@{}l r r r r r l@{}}", r"\toprule",
         r"Ranking & $n$ & Kendall $\tau_b$ & 95\% CI & Discordant & Beyond noise & Top-1 kept \\", r"\midrule"]
    for r in res["ranks"]:
        tci = "--" if math.isnan(r["lo"]) else f"[{r['lo']:.2f}, {r['hi']:.2f}]"
        L.append(f"{esc(r['name'])} & {r['n']} & {r['tau']:.2f} & {tci} & "
                 f"{r['disc']}/{r['pairs']} & {'--' if r['real'] is None else r['real']} & {'yes' if r['top1same'] else 'no'} \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    (out / "tab_acl_rq2_ranks.tex").write_text("\n".join(L) + "\n")

    L = [r"% Generated by paper-acl/analyses/rq2_quant.py. Do not edit.", r"\begin{tabular}{@{}l l r r r r r@{}}", r"\toprule",
         r"Embedding model & Arch. & Params (B) & FP32 & int8 & int8 kept (\%) & W4 kept (\%) \\", r"\midrule"]
    for c in res.get("collapse", []):
        size = "--" if not c["size"] else f"{c['size']:.2f}"
        w4 = "--" if c["w4"] is None else f"{c['w4']:.0f}"
        L.append(f"{esc(c['model'])} & {c['arch']} & {size} & {c['ref']:.1f} & {c['q']:.1f} & {c['ret']:.0f} & {w4} \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    (out / "tab_acl_rq2_int8collapse.tex").write_text("\n".join(L) + "\n")

    L = [r"% Generated by paper-acl/analyses/rq2_quant.py. Do not edit.", r"\begin{tabular}{@{}l l r l@{}}", r"\toprule",
         r"Task & Type & $n$ & Q4\_K\_M $-$ Q8\_0, median [95\% CI] \\", r"\midrule"]
    for x in res["tasktype"]:
        ci = f"[{sg(x['lo'])}, {sg(x['hi'])}]" if "lo" in x and not math.isnan(x["lo"]) else ""
        L.append(f"{x['task']} & {x['kind']} & {len(x['v'])} & {sg(x['med'])} {ci} \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    (out / "tab_acl_rq2_tasktype.tex").write_text("\n".join(L) + "\n")


def write_main_table(res, nums, out):
    """Main-paper table: one row per controlled comparison, absolute change beside relative retention, n, and the
    ranking agreement. Every row is MEASURED and within-model; simulated W4 is marked."""
    V = nums.vals
    g = lambda k: "1" if k == "one" else V.get("acl.rq2." + k, "--")  # noqa: E731
    rk = {r["key"].split("rank.", 1)[-1]: r for r in res["ranks"]}
    tau = lambda k: f"{rk[k]['tau']:.2f}" if k in rk else "--"  # noqa: E731
    ci = lambda a, b: f"[{g(a)}, {g(b)}]" if ("acl.rq2." + a) in V else ""  # noqa: E731
    rows = [
        (r"\textit{Text, multiple choice (ARC-C, HellaSwag, WinoGrande); vs.\ BF16/F16, $\le$4B}", None),
        ("~~8 bit (Q8\\_0)", ("mc.bf16.b8.n", "mc.bf16.b8.abs", ci("mc.bf16.b8.abslo", "mc.bf16.b8.abshi"), "mc.bf16.b8.ret", ci("mc.bf16.b8.retlo", "mc.bf16.b8.rethi"), "--")),
        ("~~4 bit (Q4\\_K\\_M, IQ4\\_XS, Q4\\_0)", ("mc.bf16.b4.n", "mc.bf16.b4.abs", ci("mc.bf16.b4.abslo", "mc.bf16.b4.abshi"), "mc.bf16.b4.ret", ci("mc.bf16.b4.retlo", "mc.bf16.b4.rethi"), tau("mc.bf16.q4km"))),
        ("~~3 bit", ("mc.bf16.b3.n", "mc.bf16.b3.abs", ci("mc.bf16.b3.abslo", "mc.bf16.b3.abshi"), "mc.bf16.b3.ret", ci("mc.bf16.b3.retlo", "mc.bf16.b3.rethi"), "--")),
        ("~~2 bit", ("mc.bf16.b2.n", "mc.bf16.b2.abs", ci("mc.bf16.b2.abslo", "mc.bf16.b2.abshi"), "mc.bf16.b2.ret", ci("mc.bf16.b2.retlo", "mc.bf16.b2.rethi"), tau("mc.bf16.q2k"))),
        (r"\textit{Same tasks; vs.\ Q8\_0, 7--8B}", None),
        ("~~4 bit", ("mc.q8.b4.n", "mc.q8.b4.abs", ci("mc.q8.b4.abslo", "mc.q8.b4.abshi"), "mc.q8.b4.ret", ci("mc.q8.b4.retlo", "mc.q8.b4.rethi"), tau("mc.q8.q4km"))),
        ("~~2 bit", ("mc.q8.b2.n", "mc.q8.b2.abs", ci("mc.q8.b2.abslo", "mc.q8.b2.abshi"), "mc.q8.b2.ret", ci("mc.q8.b2.retlo", "mc.q8.b2.rethi"), tau("mc.q8.q2k"))),
        (r"\textit{Text, generation; Q4\_K\_M vs.\ Q8\_0, same repository}", None),
        ("~~IFEval (0.5--8B), one build", ("if.same.n", "if.same.abs", ci("if.same.abslo", "if.same.abshi"), "if.same.ret", ci("if.same.retlo", "if.same.rethi"), tau("ifevalsame"))),
        ("~~~~sensitivity: different builds", ("if.n", "if.abs", ci("if.abslo", "if.abshi"), "if.ret", ci("if.retlo", "if.rethi"), tau("ifeval"))),
        ("~~GPQA, thinking off (1 model)", ("one", "gpqa.nothink.abs", ci("gpqa.nothink.abslo", "gpqa.nothink.abshi"), "gpqa.nothink.ret", "", "--")),
        ("~~GPQA, reasoning forced at 4096 tokens (1 model)", ("one", "gpqa.forced.abs", ci("gpqa.forced.abslo", "gpqa.forced.abshi"), "gpqa.forced.ret", "", "--")),
        (r"\textit{Retrieval, nDCG@10}", None),
        ("~~Embeddings, GGUF Q4\\_K\\_M vs.\\ F16", ("emb.gguf.q4km.n", "emb.gguf.q4km.abs", ci("emb.gguf.q4km.abslo", "emb.gguf.q4km.abshi"), "emb.gguf.q4km.ret", "", tau("emb.gguf"))),
        ("~~Embeddings, W4 simulated vs.\\ FP32", ("emb.w4.n", "emb.w4.abs", ci("emb.w4.abslo", "emb.w4.abshi"), "emb.w4.ret", ci("emb.w4.retlo", "emb.w4.rethi"), tau("emb.w4"))),
        ("~~Embeddings, int8 dynamic vs.\\ FP32", ("emb.int8.n", "emb.int8.abs", ci("emb.int8.abslo", "emb.int8.abshi"), "emb.int8.ret", ci("emb.int8.retlo", "emb.int8.rethi"), tau("emb.int8"))),
        ("~~Rerankers, int8 dynamic vs.\\ FP32", ("rr.n", "rr.abs", ci("rr.abslo", "rr.abshi"), "rr.ret", "", tau("rr"))),
    ]
    L = ["% Generated by paper-acl/analyses/rq2_quant.py. Do not edit.", r"\begin{tabular}{@{}l r l l c@{}}", r"\toprule",
         r"Comparison & $n$ & $\Delta$ (points) [95\% CI] & Retained \% [95\% CI] & $\tau_b$ \\", r"\midrule"]
    for lab, v in rows:
        if v is None:
            L.append(r"\multicolumn{5}{@{}l}{" + lab + r"} \\")
            continue
        n, a, aci, r_, rci, t = v
        mi = lambda x: re.sub(r"(?<![\w-])-(?=\d)", "$-$", x)  # noqa: E731  typographic minus
        L.append(f"{lab} & {g(n)} & {mi(g(a) + ' ' + aci)} & {g(r_)} {rci} & {t} \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    (out / "tab_acl_quant.tex").write_text("\n".join(L) + "\n")


# ----------------------------------------------------------------------------------------------- figure
def draw(res, st, plt):
    """2 x 2, ACL full width (6.3 in). A: MC ladder, relative retention vs bits. B: absolute change at Q4_K_M vs
    Q8_0 by task type. C: embeddings, relative retention vs original quality (int8 deployed, W4 simulated).
    D: ranking stability (Kendall tau_b with CI)."""
    plt.rcParams["axes.unicode_minus"] = False      # PDF core fonts have no U+2212; keep every glyph ASCII
    fig, axs = plt.subplots(2, 2, figsize=(6.3, 5.3), layout="constrained")
    axA, axB, axC, axD = axs.ravel()

    # A ---------------------------------------------------------------
    # x = actual on-disk bits per weight of each file (GGUF size x 8 / parameters), not the nominal class:
    # small models keep embeddings/output at higher precision, so their Q4_K_M sits near 5 bpw.
    pts = [p for p in res["mc"] if p["ret"] is not None]
    by_m = defaultdict(list)
    for p in pts:
        by_m[p["model"]].append(p)
    for m, ps in by_m.items():
        ps.sort(key=lambda p: -p["bpw"])
        bf = ps[0]["stratum"] == "bf16"
        col = st.RED_LIGHT if bf else st.BLUE_LIGHT
        axA.plot([p["bpw"] for p in ps], [max(-5, p["ret"]) for p in ps], lw=0.6, alpha=0.6, color=col,
                 ls="-" if bf else (0, (2, 1.5)), zorder=1)
        axA.scatter([p["bpw"] for p in ps], [max(-5, p["ret"]) for p in ps], s=5, color=col, zorder=2, lw=0,
                    marker="o" if bf else "s")
    for stratum, col, mk, lab in (("bf16", st.RED, "o", "<=4B vs BF16"), ("q8", st.BLUE, "s", "7-8B vs Q8_0")):
        xs, ys = [], []
        for c in (8, 6, 5, 4, 3, 2, 1):
            L = res["ladder"].get((stratum, c))
            if L and L["ret"] is not None:
                xs.append(L["bpw"]); ys.append(L["ret"])
                if not math.isnan(L["rlo"]):
                    axA.plot([L["bpw"]] * 2, [L["rlo"], L["rhi"]], color=col, lw=1.2, zorder=3)
        axA.plot(xs, ys, color=col, lw=1.8, marker=mk, ms=4.5, zorder=4, label=lab,
                 mec="white", mew=0.5)
    axA.axhline(95, color=st.GREY, lw=0.8, ls=(0, (4, 2)), zorder=0)
    axA.text(2.35, 89, "95%", fontsize=7.5, color=st.GRAY_DARK, ha="right", va="bottom")
    axA.set_xlim(9.6, 2.0)
    axA.set_ylim(-8, 122)
    axA.set_xticks([9, 8, 7, 6, 5, 4, 3, 2])
    axA.set_xlabel("Actual bits per weight (file size / parameters)")
    axA.set_ylabel("MC accuracy retained (%)")
    axA.legend(loc="lower left", fontsize=7, handlelength=1.6, borderaxespad=0.2)

    # B ---------------------------------------------------------------
    tt = res["tasktype"]
    rng = np.random.default_rng(1)
    for j, x in enumerate(tt):
        v = np.asarray(x["v"])
        one = len(v) == 1
        gen = x["kind"].startswith("generation")
        col = st.RED if gen else (st.BLUE if x["kind"] == "embedding" else st.GRAY_DARK)
        if one:
            axB.errorbar(j, v[0], yerr=[[v[0] - x["lo"]], [x["hi"] - v[0]]], fmt="D", ms=4.5, color=col, mec="white",
                         mew=0.5, elinewidth=1.2, capsize=2, zorder=4)
        else:
            axB.scatter(j + rng.uniform(-0.2, 0.2, len(v)), v, s=9, color=col, alpha=0.65, edgecolor="none", zorder=3)
            axB.plot([j - 0.3, j + 0.3], [x["med"]] * 2, color=st.RED_DARK if gen else st.INK, lw=1.8, zorder=5)
            if "lo" in x and not math.isnan(x["lo"]):
                axB.add_patch(plt.Rectangle((j - 0.3, x["lo"]), 0.6, x["hi"] - x["lo"], color=st.GRAY_LIGHT, alpha=0.45,
                                            lw=0, zorder=2))
    axB.axhline(0, color=st.GREY, lw=0.8, ls=(0, (4, 2)), zorder=1)
    axB.set_xticks(range(len(tt)))
    short_lab = {"ARC-C": "ARC-C", "HellaSwag": "HSwag", "WinoGrande": "Wino", "IFEval": "IFEval",
                 "SciFact nDCG": "SciFact", "GPQA no think": "GPQA think off", "GPQA think": "GPQA think on"}
    axB.set_xticklabels([short_lab.get(x["task"], x["task"]) for x in tt], fontsize=7.5, rotation=40, ha="right",
                        rotation_mode="anchor")
    axB.set_xlim(-0.6, len(tt) - 0.4)
    axB.set_ylabel("Q4_K_M - Q8_0 (points)")
    lo = min(min(x["v"]) for x in tt) - 1
    axB.set_ylim(max(lo, -22), max(4, max(max(x["v"]) for x in tt) + 1))

    # C ---------------------------------------------------------------
    for lab, col, mk, name in (("int8", st.BLUE, "o", "int8 (deployed)"), ("w4", st.RED, "^", "W4 (simulated)")):
        v = res["emb"][lab]
        axC.scatter([x["ref"] for x in v], [min(110, max(0, x["ret"])) for x in v], s=7, color=col, marker=mk,
                    alpha=0.5, edgecolor="none", label=name, zorder=3)
    axC.axhline(95, color=st.GREY, lw=0.8, ls=(0, (4, 2)), zorder=1)
    axC.set_ylim(0, 112)
    axC.set_xlabel("FP32 nDCG@10 (SciFact subset)")
    axC.set_ylabel("nDCG@10 retained (%)")
    axC.legend(loc="lower left", bbox_to_anchor=(0, 1.0), ncol=2, fontsize=7.5, markerscale=1.8, borderaxespad=0.1,
               handletextpad=0.2, columnspacing=0.8)

    # D ---------------------------------------------------------------
    rk = res["ranks"]
    y = np.arange(len(rk))[::-1]
    for yi, r in zip(y, rk):
        emb = r["name"].startswith(("Emb", "Rer"))
        col = st.BLUE if emb else st.RED
        axD.plot([r["lo"], r["hi"]], [yi, yi], color=col, lw=1.3, zorder=2)
        axD.scatter(r["tau"], yi, s=22, color=col, marker="s" if emb else "o", edgecolor="white", lw=0.5, zorder=3)
        axD.text(1.02, yi, f"n={r['n']}", fontsize=7, va="center", ha="left", color=st.GRAY_DARK,
                 transform=axD.get_yaxis_transform())
    axD.set_yticks(y)
    axD.set_yticklabels([r["name"].replace(" to ", " -> ").replace("Embeddings", "Emb.").replace("Rerankers", "Rerank")
                         for r in rk], fontsize=7)
    axD.tick_params(axis="y", length=0)
    axD.axvline(1, color=st.GREY, lw=0.8, ls=(0, (4, 2)))
    axD.set_xlim(min(0.3, min(r["lo"] for r in rk) - 0.05), 1.0)
    axD.set_xlabel("Kendall tau-b (reference vs quantized)")
    for ax in (axA, axB, axC, axD):
        ax.grid(False)
    st.panel_labels([axA, axB, axC, axD])
    return fig


# ----------------------------------------------------------------------------------------------- main
def embed_fonts(pdf):
    """Embed the core-14 Helvetica (matplotlib writes it unembedded) with ghostscript, as paper/figures.py does.
    Without gs (e.g. a sandbox) the PDF is left as is and a note is printed; CI (paper.yml) installs gs."""
    import shutil
    import subprocess
    gs = shutil.which("gs")
    if not gs:
        print(f"embed_fonts skipped (no ghostscript): {pdf.name}", file=sys.stderr)
        return
    tmp = pdf.with_suffix(".tmp.pdf")
    subprocess.run([gs, "-q", "-dNOPAUSE", "-dBATCH", "-dSAFER", "-sDEVICE=pdfwrite", "-dEmbedAllFonts=true",
                    "-dSubsetFonts=true", "-dCompatibilityLevel=1.5", "-dAutoRotatePages=/None",
                    "-dPDFSETTINGS=/prepress", f"-sOutputFile={tmp}",
                    "-c", "<</NeverEmbed [ ]>> setdistillerparams", "-f", str(pdf)], check=True)
    tmp.replace(pdf)


class Nums:
    def __init__(self):
        self.vals = {}

    RAW = (".budget", ".seed", ".smalln")   # keys that stay raw even at >= 1,000

    def set(self, k, v, f="{:.0f}"):
        if v is None or (isinstance(v, float) and math.isnan(v)):
            return
        # integers of 1,000 or more print with thousands separators (house style), unless the key is a parameter
        if (f == "{:.0f}" and isinstance(v, (int, float, np.integer, np.floating)) and not isinstance(v, bool)
                and abs(v) >= 1000 and not k.endswith(self.RAW)):
            f = "{:,.0f}"
        self.vals[k] = (f.format(v) if not isinstance(v, str) else v).replace("%", r"\%").replace("_", r"\_")


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--atlas", default=str(ROOT / "site/data/atlas.json"))
    ap.add_argument("--out", default=str(ROOT / "paper-acl" / "generated"))
    a = ap.parse_args(argv)
    atlas = json.loads(Path(a.atlas).read_text())
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    import style as st
    st.apply()
    import matplotlib.pyplot as plt
    nums = Nums()
    res = analyse(ROOT, nums, atlas)
    rows = provenance(ROOT, res)
    write_provenance(rows, out, nums)
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import rq2_pin
    import rq2_bp
    rq2_pin.build(ROOT, res, out, nums.set)
    rq2_bp.build(ROOT, out, nums.set)
    import rq2_gpqa_items
    rq2_gpqa_items.build(ROOT, nums.set)
    write_tables(res, out)
    write_main_table(res, nums, out)
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import rq2_figs
    for name, fn in (("fig_acl_quant", lambda: rq2_figs.draw_main(res, st, plt, EQ)),
                     ("fig_acl_rq2_app_rank", lambda: rq2_figs.draw_main(res, st, plt, EQ, which="app")),
                     ("fig_acl_rq2_app_ifeval", lambda: rq2_figs.draw_app_ifeval(res, st, plt)),
                     ("fig_acl_rq2_app_ladder", lambda: rq2_figs.draw_app_ladder(res, st, plt))):
        fig = fn()
        with plt.rc_context({"savefig.bbox": "standard"}):   # keep the exact design size (no tight crop)
            fig.savefig(out / f"{name}.pdf")
            fig.savefig(out / f"{name}.png", dpi=300)
        plt.close(fig)
        embed_fonts(out / f"{name}.pdf")
    # thousands separators in every generated table: 4-6 digit integers (7 digits may be a short commit hash)
    for t in sorted(out.glob("tab_acl_*.tex")):
        if t.name.startswith(("tab_acl_rq2", "tab_acl_quant")):
            t.write_text(re.sub(r"(?<![\w.,@{])(\d{4,6})(?![\w.,}])", lambda m: f"{int(m.group(1)):,}", t.read_text()))
    import hashlib
    nums.set("acl.rq2.atlas.sha", hashlib.sha256(Path(a.atlas).read_bytes()).hexdigest()[:16])
    (out / "acl_rq2_numbers.tex").write_text("% Generated by paper-acl/analyses/rq2_quant.py. Do not edit.\n" +
                                        "\n".join(f"\\AtlasSet{{{k}}}{{{v}}}" for k, v in sorted(nums.vals.items())) + "\n")
    (out / "acl_rq2_summary.json").write_text(json.dumps(
        {"ranks": [{k: v for k, v in r.items()} for r in res["ranks"]],
         "ladder": {f"{k[0]}.b{k[1]}": v for k, v in res["ladder"].items()},
         "tasktype": [{k: v for k, v in x.items()} for x in res["tasktype"]]}, indent=1, default=float))
    for k, v in sorted(nums.vals.items()):
        print(k, v)


if __name__ == "__main__":
    main()
