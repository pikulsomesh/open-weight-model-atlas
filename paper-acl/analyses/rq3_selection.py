"""ACL RQ3: does the largest model that fits give the best deployment choice? Five selection strategies compared on
every language task x device tier x license need cell of the frozen snapshot. Existing data only (no new runs).

Usage:  python paper-acl/analyses/rq3_selection.py [--atlas site/data/atlas.json] [--out paper-acl/generated]
Writes, all under --out (paper/ and its outputs are not touched):
  acl_rq3_numbers.tex    \\AtlasSet{acl.rq3.*}{...} keys (same macro as numbers.tex, so \\AV{acl.rq3.*} works)
  fig_acl_selection.pdf/.png 3-panel figure (atlas-figures style)
  tab_acl_selection.tex  per-strategy outcomes with cluster-bootstrap CIs
  tab_acl_rq3_pertask.tex (appendix) per task x strategy: quality, gap, memory, reserve, license, measured speed
  tab_acl_rq3_task.tex   (appendix) per-task quality gap to the best feasible model
  tab_acl_rq3_examples.tex  (appendix) worked examples (3 cells, every strategy's pick)
  tab_acl_rq3_decomp.tex (appendix or main) why each shortcut fails: success / quality / memory / license / both
  tab_acl_rq3_judges.tex (appendix) judges the picks never saw: our IFEval re-runs (Q8_0, Q4_K_M files), our
                         SciFact nDCG@10 for embedders (FP32, simulated 4-bit), held-out chat metric; model bootstrap
  tab_acl_rq3_tol.tex    (appendix) success at 1 / 2 / 5 points and at the measured harness noise, as used and screened
  tab_acl_rq3_sig.tex    (appendix) metric-level sign and sign-flip permutation tests (7 metric clusters)
  tab_acl_rq3_audit.tex  (headline) constraint audit, no quality judge: breaks reserve / license need / no score
  tab_acl_rq3_evidence.tex (appendix) success and gain with the deployed file judged lossless, by measured or
                         predicted retention, or with 16-bit files only
  tab_acl_rq3_rob.tex    (appendix) sensitivity rows
  rq3_cells.json         one row per cell and strategy (for the rewrite thread and for audits)

Cells (user types). A cell is one device tier (the 7 edge tiers of decision_gain.TIERS) x one language metric x one
license need (any, or commercially usable = license tier A or B). Language tasks: text.chat, text.reasoning,
text.coding, text.long_context, retrieval.embeddings, retrieval.reranking (summarization borrows chat scores and is
left out). The arena metric (lmarena_text) is an Elo rating: its per-metric score is a doubled expected win rate, so
it is reported per metric but never pooled with the ratio metrics (same rule as the paper's ratio aggregates).
A cell counts when at least two scored edge models are feasible for it.

Memory fit, three levels, all from the snapshot's computed memory (PREDICTED, checked against peak RSS in memcheck):
  nominal      compute_fit in {fits, tight}: needed memory <= usable memory (tier RAM minus the OS reserve, or times
               the unified-memory share; config/pipeline.yaml fit_fallback). What a fit calculator reports.
  reserve      compute_fit == fits: needed memory <= 0.9 x usable, i.e. 10% headroom on top of the OS reserve.
               This is the realistic system reserve the atlas selects under.
  strict       reserve, plus 1.5 GB for text files of >= 2 GB (memcheck: measured compute buffers exceed the
               computed need above 2 GB). Sensitivity only.
A model fits under a rule when one of its files of >= 3.5 bits fits (load-time int8 only where the original fits,
figures.apply_load_rule). The file a strategy deploys is the fitting file closest to 4.85 bits (Q4_K_M), larger
bits on ties; its memory and speed are the ones reported.

Quality is the model's score on the cell metric against the best open model of any size (100 = matches it;
figures.per_metric_score), PUBLISHED or MEASURED, self-reported model-card rows excluded. As in the paper's upper
bound, the deployed file is credited with the score of the model's original checkpoint; the lower-bound sensitivity
lets only 16-bit files count as fitting.

Strategies. The four naive strategies check memory the way a fit calculator does (nominal) and do not read the
license; the user then finds out whether the pick leaves the reserve free and whether its license allows the use.
  largest     most parameters among scored models that fit (nominal)
  downloads   most Hugging Face downloads (30 days, bench/catalog.json); models without a count are skipped
  newest      latest release date
  topscore    highest score on the cell metric (a leaderboard filtered by a fit calculator)
  atlas       joint selection: among models that fit with the reserve and whose license meets the need, the best
              score; within TOL points of it, the fastest deployed file on that tier (speed ranked within one
              evidence level: MEASURED when at least two near-best files have it, else PREDICTED), then the smaller
              file.
Outcomes per strategy and cell: quality, gap to the best feasible model (best score among models that fit with the
reserve under the cell's license need; signed, so an infeasible pick can be above it), fit with reserve, license
meets the need, commercially usable, memory of the deployed file (GB and share of usable), decode speed of the
deployed file (gen_tok_s for text, texts/s or pairs/s for retrieval; MEASURED only on the 16 GB CPU tier, PREDICTED
elsewhere, never pooled), success = feasible and within SUCCESS points of the best feasible model.
Win/tie/loss against the atlas pick, per cell: the atlas wins when the other pick is infeasible or scores more than
TIE points lower; a tie is a feasible pick within TIE points; a loss is a feasible pick more than TIE points higher
(possible only through the speed rule).

Statistics: means over cells with a cluster bootstrap over metrics (cells sharing a metric share scores), 95%
percentile intervals, 2,000 resamples. Robustness: pick by one metric of a task and judge on its other metric
(held-out judge); the independent IFEval judge of decision_gain; strict reserve; 16-bit-only fit; license-aware naive
strategies; TOL 0 and 5; the open pool, in which naive strategies pick from every fitting edge model of the task,
scored or not.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent.parent / "paper"          # ICML paper modules, imported read-only
sys.path.insert(0, str(PAPER))

import decision_gain as D  # noqa: E402
import figures as F  # noqa: E402
import longctx as LC  # noqa: E402

LANG_SUBS = ["text.chat", "text.reasoning", "text.coding", "text.long_context", "retrieval.embeddings",
             "retrieval.reranking"]
SUB_LABEL = {"text.chat": "Chat / instr.", "text.reasoning": "Reasoning", "text.coding": "Coding",
             "text.long_context": "Long context", "retrieval.embeddings": "Embeddings", "retrieval.reranking": "Reranking"}
METRIC_LABEL = {"lmarena_text": "LMArena", "ifeval": "IFEval", "gpqa_diamond": "GPQA-D", "aime": "AIME",
                "swebench_verified": "SWE-bench V.", "bigcodebench_complete": "BigCodeBench", "ruler_128k": "RULER 128k",
                "longbench_v2": "LongBench v2", "mteb_mean": "MTEB", "rerank_ndcg10": "Rerank nDCG@10"}
ELO = {"lmarena_text"}            # reported, never pooled with ratio metrics
TIERS = D.TIERS
TIER_LABEL = D.TIER_LABEL
HOST = D.HOST
STRATS = ["largest", "recentofficial", "downloads", "newest", "topscore", "atlas"]
NAIVE = ["largest", "recentofficial", "downloads", "newest", "topscore"]
# "Official" = released by the lab that trained the base model (no community fine-tunes): the repo's organisation is
# in this list and the declared base model, if any, comes from the same organisation. Recent = released in the 12
# months before the snapshot date. Base checkpoints (name ends in -Base/-base or -pt) are skipped.
OFFICIAL_ORGS = {"Qwen", "google", "meta-llama", "microsoft", "mistralai", "ibm-granite", "LGAI-EXAONE",
                 "deepseek-ai", "nvidia", "allenai", "01-ai", "zai-org", "THUDM", "HuggingFaceTB", "openbmb",
                 "internlm", "tiiuae", "CohereLabs", "CohereForAI", "apple", "baidu", "tencent", "moonshotai",
                 "stepfun-ai", "Snowflake", "BAAI", "intfloat", "nomic-ai", "jinaai", "Alibaba-NLP", "mixedbread-ai",
                 "infly", "ServiceNow-AI", "LiquidAI", "swiss-ai", "utter-project", "upstage", "xai-org", "openai",
                 "Salesforce", "answerdotai", "lightonai", "jhu-clsp", "BSC-LT", "sarvamai", "inclusionAI",
                 "XiaomiMiMo", "MiniMaxAI", "ByteDance-Seed", "arcee-ai", "Motif-Technologies", "kakaocorp",
                 "naver-hyperclovax", "PleIAs", "AI21Labs", "rednote-hilab", "facebook", "sentence-transformers"}
RECENT_DAYS = 365
S_LABEL = {"largest": "Largest that fits", "recentofficial": "Largest recent official", "downloads": "Most downloaded", "newest": "Newest",
           "topscore": "Highest score", "atlas": "Screen+score"}
S_SHORT = {"largest": "Largest", "recentofficial": "Recent off.", "downloads": "Most downl.", "newest": "Newest", "topscore": "Top score",
           "atlas": "Screen"}
LICENSES = {"any": None, "commercial": ("A", "B")}
MIN_FIT_BITS = 3.5
Q4 = 4.85
TOL = 2.0                         # atlas speed rule: points below the best feasible score still "as good"
SUCCESS = 2.0                     # success = feasible and within this many points of the best feasible model
TIE = 1.0
BUF_GB = 1.5
BOOT = 2000
LC_METRICS = {"ruler_128k", "longbench_v2"}   # judged at 128k: deployable only if the file fits with a 128k cache
LC_CTX = 131072
LC_RULE = [True]     # apply the 128k fit to long-context metrics (False = 4k fit, as before r7)
LC_OH = [0.5]
MEMERR_GB = 1.43    # worst measured memory error (memory check maximum), for the audit sensitivity
SPEED_UNIT = {"gen_tok_s": "tok/s", "texts_s": "texts/s", "pairs_s": "pairs/s"}


# --------------------------------------------------------------------------- data

def _bits(r):
    return r.get("bits_per_weight") or r.get("quant_bits") or 16


def _fit(r, t, rule, usable):
    cf = (r.get("compute_fit") or {}).get(t)
    if rule == "nominal":
        return cf in ("fits", "tight")
    if rule == "reserve":
        return cf == "fits"
    if rule == "strict":
        if cf != "fits":
            return False
        if r.get("area") == "text" and (r.get("disk_gb") or 0) >= 2.0 and r.get("min_mem_gb") is not None:
            return r["min_mem_gb"] + BUF_GB <= 0.9 * usable[t]
        return True
    raise ValueError(rule)


def usable_mem():
    import yaml
    sys.path.insert(0, str(F.ROOT))
    from pipeline.classify import usable_mem as um
    tiers = {t["id"]: t for t in yaml.safe_load((F.ROOT / "config/compute_tiers.yaml").read_text())["tiers"]}
    fb = yaml.safe_load((F.ROOT / "config/pipeline.yaml").read_text())["fit_fallback"]
    return {t: um(tiers[t], fb) for t in TIERS}


def load(atlas, subs, min_bits=MIN_FIT_BITS):
    """models: id -> facts incl. per (tier, rule) deployed file; metrics: language metrics with per-model quality."""
    usable = usable_mem()
    dl = {}
    cat = F.ROOT / "bench" / "catalog.json"
    if cat.exists():
        dl = {m["model_id"]: m.get("hf_downloads") for m in json.loads(cat.read_text())["models"]}
    by_model = defaultdict(list)
    for r in atlas["records"]:
        by_model[r["model_id"]].append(r)
    models = {}
    for mid, rs in by_model.items():
        o = next((r for r in rs if r.get("quant_method") == "none"), None)
        if not o or o.get("role") != "edge":
            continue
        files = [r for r in rs if _bits(r) >= min_bits]
        dep = {}
        # long-context fit (paper/longctx.py rule, as in RQ1): 128k-token 16-bit KV cache, native window >= 128k
        lc_oh = LC_OH[0]
        kv = [max(0.0, r["min_mem_gb"] - r["disk_gb"] - lc_oh) for r in rs
              if r.get("min_mem_gb") is not None and r.get("disk_gb") is not None]
        kv4k = float(np.median(kv)) if kv else None
        win = max([int(r.get("context_length") or 0) for r in rs] or [0])

        def lc_ok(r, t, rule):
            if o.get("area") != "text" or win < LC.NATIVE_MIN[LC_CTX] or not _fit(r, t, "nominal", usable):
                return False
            n = LC.need_gb({"disk": r.get("disk_gb")}, kv4k, lc_oh, LC_CTX)
            return n is not None and n <= (usable[t] if rule == "nominal_lc" else 0.9 * usable[t])
        for t in TIERS:
            for rule in ("nominal", "reserve", "strict", "nominal_lc", "reserve_lc"):
                if rule.endswith("_lc"):
                    ok = [r for r in files if lc_ok(r, t, rule)]
                else:
                    ok = [r for r in files if _fit(r, t, rule, usable)]
                if ok:
                    f = min(ok, key=lambda r: (abs(_bits(r) - Q4), -_bits(r), r["id"]))
                    s = (f.get("speed") or {}).get(t) or {}
                    sp = None
                    if s.get("metric") in SPEED_UNIT and s.get("value"):
                        sp = (s["metric"], float(s["value"]), s.get("evidence_level"))
                    qr = f.get("quality_retained_pct")
                    if f.get("quant_method") == "none":
                        ret = (100.0, "ORIGINAL")
                    elif isinstance(qr, dict) and qr.get("value") is not None:
                        ret = (float(qr["value"]), qr.get("evidence_level"))
                    else:
                        ret = None
                    dep[(t, rule)] = {"file": f["id"], "bits": _bits(f), "mem": f.get("min_mem_gb"), "speed": sp,
                                      "ret": ret}
        org = mid.split("/")[0]
        bm = o.get("base_model") or ""
        name = mid.split("/")[-1].lower()
        official = (org in OFFICIAL_ORGS and (not bm or bm.split("/")[0] == org)
                    and not (name.endswith("-base") or name.endswith("-pt")))
        models[mid] = {"licdec": o.get("license_decision"), "official": official, "subs": {o.get("sub_area")} | set(o.get("secondary_sub_areas") or []),
                       "model": mid, "sub": o.get("sub_area"), "lic": o.get("license_tier"),
                       "rel": (o.get("release_date") or "")[:10] or None, "params": D._params(o), "dl": dl.get(mid),
                       "dep": dep, "raw": o.get("raw_scores") or {},
                       "mems": [(r.get("min_mem_gb"), r.get("compute_fit") or {}) for r in files]}
    metrics = []
    for s in subs:
        if s["id"] not in LANG_SUBS:
            continue
        for pm in s.get("primary_metrics") or []:
            m, kind, hib = pm["id"], pm.get("kind"), pm.get("higher_is_better", True)
            # reference = best open model of any size (all originals, not only edge)
            allv = {}
            for r in atlas["records"]:
                if r.get("quant_method") != "none":
                    continue
                v = (r.get("raw_scores") or {}).get(m) or {}
                if v.get("value") is None or v.get("evidence_level") not in ("MEASURED", "PUBLISHED"):
                    continue
                if (v.get("settings") or "").lower().startswith("self-reported"):
                    continue
                allv[r["model_id"]] = float(v["value"]) * (100 if v.get("unit") == "fraction" else 1)
            if not allv:
                continue
            ref = (max if hib else min)(allv.values())
            q = {mid: F.per_metric_score(v, ref, kind, hib) for mid, v in allv.items() if mid in models}
            if len(q) >= 2:
                metrics.append({"sub": s["id"], "metric": m, "q": q, "elo": m in ELO})
    return models, metrics, usable


# --------------------------------------------------------------------------- strategies

def rule_for(metric, base="reserve"):
    """Deployment rule for a metric: long-context metrics use the 128k-cache fit (LC_RULE on)."""
    return base + "_lc" if LC_RULE[0] and metric in LC_METRICS and base in ("reserve", "nominal") else base


def _argmax(c, key):
    c = [x for x in c if key(x) is not None]
    return max(c, key=lambda x: (key(x), x["model"])) if c else None


def lic_ok(x, need):
    return need is None or x["lic"] in need


def atlas_pick(feas, q, t, rule, tol=TOL):
    best = max(q[x["model"]] for x in feas)
    near = [x for x in feas if q[x["model"]] >= best - tol]
    sp = [x for x in near if x["dep"][(t, rule)]["speed"]]
    if len(sp) >= 2:
        meas = [x for x in sp if x["dep"][(t, rule)]["speed"][2] == "MEASURED"]
        pool = meas if len(meas) >= 2 else [x for x in sp if x["dep"][(t, rule)]["speed"][2] != "MEASURED"]
        units = Counter(x["dep"][(t, rule)]["speed"][0] for x in pool)
        if pool:
            u = units.most_common(1)[0][0]
            pool = [x for x in pool if x["dep"][(t, rule)]["speed"][0] == u]
            if len(pool) >= 1:
                return max(pool, key=lambda x: (x["dep"][(t, rule)]["speed"][1], q[x["model"]],
                                                -(x["dep"][(t, rule)]["mem"] or 0), x["model"]))
    return max(near, key=lambda x: (q[x["model"]], -(x["dep"][(t, rule)]["mem"] or 0), x["model"]))


SNAP_DATE = [None]   # set in main from atlas generated_at


def naive_pick(s, c, q):
    """Ties (fine-tunes share their parent's size and often a release day) go to the more downloaded model, then
    the model id, so a tie never decides the outcome by name order alone."""
    dl = lambda x: x["dl"] or 0
    if s == "recentofficial":
        import datetime as _dt
        cut = (SNAP_DATE[0] - _dt.timedelta(days=RECENT_DAYS)).isoformat()
        c = [x for x in c if x["official"] and x["rel"] and x["rel"] >= cut]
        s = "largest"
    key = {"largest": lambda x: None if x["params"] is None else (x["params"], dl(x)),
           "downloads": lambda x: x["dl"],
           "newest": lambda x: None if x["rel"] is None else (x["rel"], dl(x)),
           "topscore": lambda x: None if q.get(x["model"]) is None else (q[x["model"]], dl(x))}[s]
    return _argmax(c, key)


def cells(models, metrics, usable, feas_rule="reserve", naive_rule="nominal", naive_lic=False, tol=TOL,
          pool="scored", judge=None, qmode="lossless"):
    """One row per (tier, metric, license need, strategy). judge: optional {metric: other metric dict} for the
    held-out check (pick by f, judge on judge[f]); then the pool is models scored on both.
    qmode: how the deployed file is judged. "lossless" credits it with the original checkpoint's score; "adj"
    multiplies that score by the file's quality_retained_pct (MEASURED or PREDICTED) where the snapshot has one,
    100 for an unquantized file, and keeps the lossless value where neither exists (flagged in ret_ev). The picks
    themselves never change with qmode: only the judge does."""
    out = []
    feas_rule0, naive_rule0 = feas_rule, naive_rule
    for f in metrics:
        lc = LC_RULE[0] and f["metric"] in LC_METRICS and feas_rule0 in ("reserve", "nominal")
        feas_rule = feas_rule0 + "_lc" if lc else feas_rule0
        naive_rule = naive_rule0 + "_lc" if lc and naive_rule0 in ("reserve", "nominal") else naive_rule0
        q = f["q"]
        qj = judge[f["metric"]]["q"] if judge else q
        scored = [models[m] for m in q if m in models and (not judge or m in qj)]
        if pool == "open":
            # every edge model of the task (primary or secondary task, or scored on the metric), scored or not
            all_sub = [x for x in models.values() if f["sub"] in x["subs"] or x["model"] in q]
        for t in TIERS:
            for lname, need in LICENSES.items():
                feas = [x for x in scored if (t, feas_rule) in x["dep"] and lic_ok(x, need)]
                if len(feas) < 2:
                    continue
                def J(x, rule, t=t):
                    v = qj.get(x["model"])
                    if v is None or qmode != "adj":
                        return v
                    r = x["dep"][(t, rule)]["ret"]
                    return v * r[0] / 100.0 if r else v
                best_f = max(J(x, feas_rule) for x in feas)
                base = all_sub if pool == "open" else scored
                cand = [x for x in base if (t, naive_rule) in x["dep"] and (not naive_lic or lic_ok(x, need))]
                picks = {"atlas": (atlas_pick(feas, q, t, feas_rule, tol), feas_rule)}
                for s in NAIVE:
                    if s == "topscore" and pool == "open":
                        picks[s] = (naive_pick(s, [x for x in cand if x["model"] in q], q), naive_rule)
                    else:
                        picks[s] = (naive_pick(s, cand, q), naive_rule)
                a = picks["atlas"][0]
                a_dep = a["dep"][(t, feas_rule)]
                for s, (x, rule) in picks.items():
                    row = {"tier": t, "sub": f["sub"], "metric": f["metric"], "elo": f["elo"], "lic": lname,
                           "n_feas": len(feas), "n_cand": len(cand), "best_feas": best_f, "strat": s,
                           "model": None if x is None else x["model"]}
                    if x is None:
                        out.append(row)
                        continue
                    d = x["dep"][(t, rule)]
                    qq = J(x, rule)
                    row["ret_ev"] = (d["ret"] or (None, "NONE"))[1]
                    res = (t, feas_rule) in x["dep"]
                    lo = lic_ok(x, need)
                    row.update(licdec=x.get("licdec"),
                               q=qq, gap=None if qq is None else best_f - qq, reserve_ok=res, lic_ok=lo,
                               feasible=res and lo, commercial=x["lic"] in ("A", "B"), license_tier=x["lic"],
                               params=x["params"], dl=x["dl"], rel=x["rel"], file=d["file"], bits=d["bits"],
                               mem=d["mem"], mem_frac=None if d["mem"] is None else d["mem"] / usable[t],
                               speed=d["speed"], same=x["model"] == a["model"])
                    row["success"] = None if qq is None else bool(row["feasible"] and best_f - qq <= SUCCESS)
                    if s != "atlas":
                        qa = J(a, feas_rule)
                        if not row["feasible"] or (qq is not None and qa - qq > TIE):
                            row["vs"] = "win"
                        elif qq is None:
                            row["vs"] = None
                        elif qq - qa > TIE:
                            row["vs"] = "loss"
                        else:
                            row["vs"] = "tie"
                        sa, sb = a_dep["speed"], d["speed"]
                        if sa and sb and sa[0] == sb[0]:
                            row["speed_log2"] = math.log2(sb[1] / sa[1])
                            row["speed_ev"] = sa[2] if sa[2] == sb[2] else "mixed"
                    out.append(row)
    return out


# --------------------------------------------------------------------------- statistics

def cboot(rows, val, stat=np.mean, iters=BOOT, seed=0):
    return D.cluster_boot(rows, val, stat=stat, iters=iters, seed=seed, by="metric")


def pooled(rows):
    return [r for r in rows if not r["elo"] and r.get("model") is not None]


def summarize(rows, nums, prefix="acl.rq3", full=True):
    P = pooled(rows)
    S = {}
    f0, f1 = "{:.0f}", "{:.1f}"
    cell_keys = {(r["tier"], r["metric"], r["lic"]) for r in P}
    nums.set(f"{prefix}.cells", len(cell_keys))
    nums.set(f"{prefix}.metrics", len({r["metric"] for r in P}))
    nums.set(f"{prefix}.tasks", len({r["sub"] for r in P}))
    nums.set(f"{prefix}.tiers", len({r["tier"] for r in P}))
    for s in STRATS:
        R = [r for r in P if r["strat"] == s]
        o = {
            "q": cboot(R, lambda r: r.get("q")),
            "gap": cboot(R, lambda r: r.get("gap")),
            "success": cboot(R, lambda r: None if r.get("success") is None else 100.0 * r["success"]),
            "feasible": cboot(R, lambda r: 100.0 * r["feasible"] if "feasible" in r else None),
            "reserve_fail": cboot(R, lambda r: 100.0 * (not r["reserve_ok"]) if "reserve_ok" in r else None),
            "lic_fail": cboot([r for r in R if r["lic"] == "commercial"],
                              lambda r: 100.0 * (not r["lic_ok"]) if "lic_ok" in r else None),
            "commercial": cboot(R, lambda r: 100.0 * r["commercial"] if "commercial" in r else None),
            "mem_frac": cboot(R, lambda r: None if r.get("mem_frac") is None else 100.0 * r["mem_frac"],
                              stat=np.median),
            "same": cboot(R, lambda r: 100.0 * r["same"] if "same" in r else None),
        }
        if s != "atlas":
            o["win"] = sum(r.get("vs") == "win" for r in R)
            o["tie"] = sum(r.get("vs") == "tie" for r in R)
            o["loss"] = sum(r.get("vs") == "loss" for r in R)
            o["gain"] = cboot(R, lambda r: None if r.get("q") is None else
                              [x for x in P if x["strat"] == "atlas" and (x["tier"], x["metric"], x["lic"]) ==
                               (r["tier"], r["metric"], r["lic"])][0]["q"] - r["q"])
            o["speed_meas"] = cboot([r for r in R if r.get("speed_ev") == "MEASURED"], lambda r: r.get("speed_log2"),
                                    stat=np.median)
            o["speed_pred"] = cboot([r for r in R if r.get("speed_ev") == "PREDICTED"], lambda r: r.get("speed_log2"),
                                    stat=np.median)
        S[s] = o
        k = f"{prefix}.{s}"
        nums.set(k + ".n", o["q"][3])
        for name, fmt in (("q", f0), ("gap", f1), ("success", f0), ("feasible", f0), ("reserve_fail", f0),
                          ("lic_fail", f0), ("commercial", f0), ("mem_frac", f0), ("same", f0), ("gain", f1)):
            if name not in o or o[name][0] is None:
                continue
            e, lo, hi, n = o[name]
            kk = k + "." + name.replace("_", "")
            nums.set(kk, e, fmt)
            if lo is not None:
                nums.set(kk + ".lo", lo, fmt)
                nums.set(kk + ".hi", hi, fmt)
        if s != "atlas":
            for w in ("win", "tie", "loss"):
                nums.set(f"{k}.{w}", o[w])
            for ev in ("meas", "pred"):
                e, lo, hi, n = o["speed_" + ev]
                if e is not None:
                    nums.set(f"{k}.speed.{ev}", 2 ** e, "{:.2f}")
                    nums.set(f"{k}.speed.{ev}.n", n)
                    if lo is not None:
                        nums.set(f"{k}.speed.{ev}.lo", 2 ** lo, "{:.2f}")
                        nums.set(f"{k}.speed.{ev}.hi", 2 ** hi, "{:.2f}")
    if not full:
        return S
    # best naive strategy per cell (the oracle among naive strategies) and how often any naive one is feasible+best
    by_cell = defaultdict(dict)
    for r in P:
        by_cell[(r["tier"], r["metric"], r["lic"])][r["strat"]] = r
    succ_any = [any((c.get(s) or {}).get("success") for s in NAIVE) for c in by_cell.values()]
    nums.set(f"{prefix}.anynaive.success", 100.0 * np.mean(succ_any) if succ_any else None, f0)
    # tier and license breakdowns of the success rate
    for t in TIERS:
        for s in STRATS:
            R = [r for r in P if r["strat"] == s and r["tier"] == t and r.get("success") is not None]
            if R:
                nums.set(f"{prefix}.tier.{t.replace('_', '')}.{s}.success", 100.0 * np.mean([r["success"] for r in R]), f0)
    for lname in LICENSES:
        for s in STRATS:
            R = [r for r in P if r["strat"] == s and r["lic"] == lname and r.get("success") is not None]
            if R:
                nums.set(f"{prefix}.lic.{lname}.{s}.success", 100.0 * np.mean([r["success"] for r in R]), f0)
                nums.set(f"{prefix}.lic.{lname}.cells", len(R))
    # per metric (incl. the arena, reported on its own)
    for m in sorted({r["metric"] for r in rows}):
        for s in STRATS:
            R = [r for r in rows if r["strat"] == s and r["metric"] == m and r.get("gap") is not None]
            if R:
                mk = m.replace("_", "")
                nums.set(f"{prefix}.m.{mk}.{s}.gap", float(np.mean([r["gap"] for r in R])), f1)
                nums.set(f"{prefix}.m.{mk}.{s}.success", 100.0 * np.mean([bool(r["success"]) for r in R]), f0)
                nums.set(f"{prefix}.m.{mk}.cells", len(R))
    # decode speed of the deployed file (text generators, tok/s), by strategy and evidence level
    for s in STRATS:
        for ev in ("MEASURED", "PREDICTED"):
            v = [r["speed"][1] for r in P if r["strat"] == s and r.get("speed") and r["speed"][0] == "gen_tok_s"
                 and r["speed"][2] == ev]
            if v:
                nums.set(f"{prefix}.{s}.toks.{ev.lower()}", float(np.median(v)), f1)
                nums.set(f"{prefix}.{s}.toks.{ev.lower()}.n", len(v))
    return S


# --------------------------------------------------------------------------- judges the atlas did not rank by

def own_judge(models, f, qj, usable, renorm=True):
    """Pick with the scores of metric f (as in the main analysis), judge on qj (model -> 0-100) that the picks
    never saw. Only models with both are used. Uncertainty: leave-one-model-out range (cells share models, so
    a bootstrap over cells would overstate the sample)."""
    ids = sorted(m for m in f["q"] if m in qj and m in models)

    def run(sel):
        sel = set(sel)
        ff = {**f, "q": {m: f["q"][m] for m in sel}}
        best = max(qj[m] for m in sel) if renorm else 100.0
        jj = {f["metric"]: {"q": {m: 100.0 * qj[m] / best for m in sel}}}
        return [r for r in cells(models, [ff], usable, judge=jj) if r.get("model")]

    R = run(ids) if len(ids) >= 2 else []
    if not R:
        return None
    out = {"models": len(ids), "cells": len({(r["tier"], r["lic"]) for r in R})}

    def stats(rows):
        a = {(r["tier"], r["lic"]): r["q"] for r in rows if r["strat"] == "atlas"}
        o = {}
        for st_ in STRATS:
            v = [r for r in rows if r["strat"] == st_ and r.get("q") is not None]
            o[st_ + ".success"] = 100.0 * np.mean([bool(r["success"]) for r in v]) if v else None
            if st_ != "atlas":
                g = [a[(r["tier"], r["lic"])] - r["q"] for r in v if (r["tier"], r["lic"]) in a]
                o[st_ + ".gain"] = float(np.mean(g)) if g else None
        return o
    out.update(stats(R))
    # leave-one-model-out range: how far the gain moves when any single model is dropped. (A model bootstrap
    # with replacement drops about a third of the models per draw and gives skewed intervals that can exclude
    # the point estimate, so we report this range instead.)
    lomo = defaultdict(list)
    for m in ids:
        rr = run([x for x in ids if x != m])
        if rr:
            for k, v in stats(rr).items():
                if v is not None and k.endswith(".gain"):
                    lomo[k].append(v)
    for k, v in lomo.items():
        out[k + ".lo"], out[k + ".hi"] = float(min(v)), float(max(v))
    return out


def measured_ifeval(path):
    import csv
    return {r["model_id"]: 100.0 * float(r["measured"]) for r in csv.DictReader(open(path))
            if r.get("measured") and r.get("source") == "leaderboard"}


def measured_ndcg(quant):
    """Our own SciFact-subset nDCG@10 for embedders (bench/results/*.csv, MEASURED on the 16 GB CPU tier),
    mean over repeated rows of one model and quantization."""
    import csv
    v = defaultdict(list)
    for fp in sorted((F.ROOT / "bench" / "results").glob("*.csv")):
        for r in csv.DictReader(open(fp)):
            if (r.get("task") == "embed" and r.get("metric") == "ndcg10" and r.get("quant") == quant
                    and r.get("status") == "ok" and r.get("value_mean")):
                v[r["model_id"]].append(float(r["value_mean"]))
    return {m: 100.0 * float(np.mean(x)) for m, x in v.items()}


def decomposition(rows, nums, path):
    """Why each shortcut fails: every (pooled) cell gets one cause. success = feasible and within SUCCESS points;
    quality = feasible but lower; memory = over the reserve (license fine); license = fits the reserve, license
    fails; both = over the reserve and license fails."""
    P = pooled(rows)
    cats = [("success", "Succeeds"), ("quality", "Feasible, lower quality"), ("memory", "Over the reserve"),
            ("license", "License fails need"), ("both", "Reserve and license")]
    L = [r"\begin{tabular}{@{}l" + "r" * (len(cats) + 1) + r"@{}}", r"\toprule",
         r"Strategy & Succeeds & Feasible, & Over the & License & Reserve and & Gap when \\",
         r" & & lower quality & reserve & fails need & license & lower (pts) \\", r"\midrule"]
    for s in STRATS:
        R = [r for r in P if r["strat"] == s and r.get("q") is not None]
        n = len(R)
        c = {"success": [r for r in R if r["success"]],
             "quality": [r for r in R if r["feasible"] and not r["success"]],
             "memory": [r for r in R if not r["reserve_ok"] and r["lic_ok"]],
             "license": [r for r in R if r["reserve_ok"] and not r["lic_ok"]],
             "both": [r for r in R if not r["reserve_ok"] and not r["lic_ok"]]}
        assert sum(len(v) for v in c.values()) == n
        for k, v in c.items():
            nums.set(f"acl.rq3.dec.{s}.{k}", 100.0 * len(v) / n if n else None, "{:.0f}")
            nums.set(f"acl.rq3.dec.{s}.{k}.n", len(v))
        gl = [r["gap"] for r in c["quality"]]
        nums.set(f"acl.rq3.dec.{s}.qualitygap", float(np.mean(gl)) if gl else None, "{:.1f}")
        lab_ = S_LABEL[s] + (f" (n={n})" if s == "recentofficial" else "")
        L.append(f"{lab_} & " + " & ".join(f"{100.0 * len(c[k]) / n:.0f}" for k, _ in cats)
                 + f" & {np.mean(gl):.1f}" * bool(gl) + (" & --" if not gl else "") + r" \\")
    L += [r"\bottomrule", r"\end{tabular}"]
    path.write_text("\n".join(L) + "\n")


# --------------------------------------------------------------------------- outputs

def degenerate(e, lo, hi, n, fmt="{:.0f}", pct=False):
    """A bootstrap interval with no spread ([0, 0], [100, 100]) says nothing; print the count instead:
    k/n for a share, "all n equal" for a mean gap or quality. None when the interval is not degenerate."""
    if e is None or lo is None or hi is None or abs(hi - lo) > 1e-9 or not n:
        return None
    if pct:
        return f"{int(round(e * n / 100.0))}/{n}"
    return fmt.format(e) + f" (all {n} equal)"


def _ci(t, fmt="{:.0f}", pct=False):
    e, lo, hi, _n = t
    if e is None:
        return "--"
    d = degenerate(e, lo, hi, _n, fmt, pct)
    if d is not None:
        return d.replace("-", "$-$")
    s = fmt.format(e) + (f" [{fmt.format(lo)}, {fmt.format(hi)}]" if lo is not None else "")
    return s.replace("-", "$-$")


def table_main(S, path):
    L = [r"\begin{tabular}{@{}lrrrrrrr@{}}", r"\toprule",
         r"Strategy & Quality & Gap to best & Success & Over & License & W/T/L \\",
         r" & (\% of best) & feasible (pts) & (\%) & reserve (\%) & fails (\%) & (screen+score vs.\ strategy) \\", r"\midrule"]
    for s in STRATS:
        o = S[s]
        wtl = "--" if s == "atlas" else f"{o['win']}/{o['tie']}/{o['loss']}"
        L.append(f"{S_LABEL[s]} & {_ci(o['q'])} & {_ci(o['gap'], '{:.1f}')} & {_ci(o['success'], pct=True)} & "
                 f"{_ci(o['reserve_fail'], pct=True)} & {_ci(o['lic_fail'], pct=True)} & {wtl} \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    path.write_text("\n".join(L) + "\n")


def table_task(rows, path):
    P = [r for r in rows if r.get("gap") is not None]
    ms = []
    for sub in LANG_SUBS:
        for m in sorted({r["metric"] for r in P if r["sub"] == sub}):
            ms.append((sub, m))
    L = [r"\begin{tabular}{@{}llr" + "r" * len(STRATS) + r"@{}}", r"\toprule",
         r"Task & Metric & Cells & " + " & ".join(S_SHORT[s] for s in STRATS) + r" \\", r"\midrule"]
    for sub, m in ms:
        cells_n = len({(r["tier"], r["lic"]) for r in P if r["metric"] == m})
        vals = []
        for s in STRATS:
            R = [r for r in P if r["metric"] == m and r["strat"] == s]
            vals.append(f"{np.mean([r['gap'] for r in R]):.1f}".replace("-", "$-$") if R else "--")
        mark = r"$^\dagger$" if m in ELO else ""
        L.append(f"{SUB_LABEL[sub]} & {METRIC_LABEL.get(m, m)}{mark} & {cells_n} & " + " & ".join(vals) + r" \\")
    L += [r"\bottomrule", r"\end{tabular}"]
    path.write_text("\n".join(L) + "\n")


def table_rob(R, path):
    L = [r"\begin{tabular}{@{}lrrrr@{}}", r"\toprule",
         r"Setting & Cells & Screen+score success (\%) & Best naive success (\%) & Screen+score gain over largest (pts) \\",
         r"\midrule"]
    for lab, (n, a, b, g) in R:
        L.append(f"{lab} & {n} & {a} & {b} & {g} \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    path.write_text("\n".join(L) + "\n")


def short(m):
    return D.esc(m.split("/")[-1])


def table_examples(rows, examples, usable, path):
    L = [r"\begin{tabular}{@{}llrrrrl@{}}", r"\toprule",
         r"Strategy & Pick & Quality & Mem.\ (GB) & Speed & Lic. & Outcome \\", r"\midrule"]
    for (t, m, lic) in examples:
        R = {r["strat"]: r for r in rows if (r["tier"], r["metric"], r["lic"]) == (t, m, lic)}
        if not R:
            continue
        need = "commercial use" if lic == "commercial" else "any license"
        bf = R["atlas"]["best_feas"]
        L.append(r"\multicolumn{7}{@{}l}{\emph{" + f"{TIER_LABEL[t]} ({usable[t]:.1f} GB usable), "
                 f"{METRIC_LABEL.get(m, m)}, {need}; best feasible {bf:.0f}" + r"}} \\")
        for s in STRATS:
            r = R.get(s)
            if not r or r.get("model") is None:
                L.append(f"{S_LABEL[s]} & -- &&&&& \\\\")
                continue
            sp = r.get("speed")
            sps = "--" if not sp else f"{sp[1]:.1f}{'' if sp[2] == 'MEASURED' else '*'}"
            mem = "--" if r["mem"] is None else f"{r['mem']:.1f}"
            out = ("feasible" if r["feasible"] else
                   ", ".join(x for x, bad in (("over reserve", not r["reserve_ok"]), ("license", not r["lic_ok"])) if bad))
            L.append(f"{S_LABEL[s]} & {short(r['model'])} & {r['q']:.0f} & "
                     f"{mem} & {sps} & "
                     f"{r['license_tier']} & {out} \\\\")
        L.append(r"\addlinespace")
    L += [r"\bottomrule", r"\end{tabular}"]
    path.write_text("\n".join(L) + "\n")


def boot_ci(v, stat=np.mean, iters=BOOT, seed=0):
    v = np.asarray([x for x in v if x is not None], float)
    if len(v) == 0:
        return None, None, None
    rng = np.random.default_rng(seed)
    bs = [stat(v[rng.integers(0, len(v), len(v))]) for _ in range(iters)] if len(v) > 1 else [stat(v)]
    return float(stat(v)), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))


def table_pertask(rows, nums, path):
    """Per task and strategy: quality, gap (mean, 95% bootstrap over the task's cells), memory of the deployed file
    (median GB), fits with reserve (%), commercially usable (%), MEASURED decode speed on the 16 GB CPU tier
    (median tok/s, text generators only). The arena (Elo) is left out of chat here, as in the pooled numbers."""
    P = pooled(rows)
    L = [r"\begin{tabular}{@{}llrrrrrr@{}}", r"\toprule",
         r"Task & Strategy & Quality & Gap (pts) & Mem.\ (GB) & Reserve ok (\%) & Commercial (\%) & tok/s (meas., catalog) \\",
         r"\midrule"]
    for sub in LANG_SUBS:
        R0 = [r for r in P if r["sub"] == sub]
        if not R0:
            continue
        for i, s in enumerate(STRATS):
            R = [r for r in R0 if r["strat"] == s and r.get("q") is not None]
            if not R:
                continue
            q = boot_ci([r["q"] for r in R])
            g = boot_ci([r["gap"] for r in R])
            mem = [r["mem"] for r in R if r.get("mem") is not None]
            res = 100.0 * np.mean([r["reserve_ok"] for r in R])
            com = 100.0 * np.mean([r["commercial"] for r in R])
            sp = [r["speed"][1] for r in R if r.get("speed") and r["speed"][2] == "MEASURED" and r["speed"][0] == "gen_tok_s"]
            k = f"acl.rq3.t.{sub.split('.')[-1].replace('_', '')}.{s}"
            nums.set(k + ".q", q[0], "{:.0f}")
            nums.set(k + ".gap", g[0], "{:.1f}")
            nums.set(k + ".gap.lo", g[1], "{:.1f}")
            nums.set(k + ".gap.hi", g[2], "{:.1f}")
            nums.set(k + ".mem", float(np.median(mem)) if mem else None, "{:.1f}")
            nums.set(k + ".reserveok", res, "{:.0f}")
            nums.set(k + ".commercial", com, "{:.0f}")
            nums.set(k + ".toks.meas", float(np.median(sp)) if sp else None, "{:.1f}")
            nums.set(k + ".n", len(R))
            gs = (degenerate(g[0], g[1], g[2], len(R), "{:.1f}") or
                  f"{g[0]:.1f} [{g[1]:.1f}, {g[2]:.1f}]").replace("-", "$-$")
            L.append(f"{SUB_LABEL[sub] if i == 0 else ''} & {S_SHORT[s]} & {q[0]:.0f} & {gs} & "
                     f"{np.median(mem):.1f} & {res:.0f} & {com:.0f} & "
                     f"{f'{np.median(sp):.1f}' if sp else '--'} \\\\")
        L.append(r"\addlinespace")
    L += [r"\bottomrule", r"\end{tabular}"]
    path.write_text("\n".join(L) + "\n")


def draw(plt, st, rows, S):
    """A: outcome mix per strategy; B: gap to best feasible per task; C: deployed-file speed vs the atlas pick."""
    plt.rcParams["axes.unicode_minus"] = False   # core-font Helvetica has no U+2212 glyph
    fig = plt.figure(figsize=(st.FULL, 2.85), layout="constrained")
    ax = fig.subplots(1, 3, gridspec_kw={"width_ratios": [1.25, 1.1, 1.0]})
    P = pooled(rows)
    order = STRATS[::-1]           # atlas on top after invert? keep atlas first from top
    order = ["atlas", "topscore", "recentofficial", "largest", "newest", "downloads"]
    # A: stacked shares: success | feasible but > SUCCESS below | over reserve | license fails (only)
    cats = [("success", st.RED, "", "Feasible, within 2 pts"),
            ("worse", st.GRAY_LIGHT, "", "Feasible, lower quality"),
            ("reserve", st.BLUE, "////", "Over the reserve"),
            ("license", st.BLUE_LIGHT, "....", "License fails need")]
    for i, s in enumerate(order):
        R = [r for r in P if r["strat"] == s and r.get("q") is not None]
        n = len(R)
        c = {"success": sum(r["success"] for r in R),
             "worse": sum(r["feasible"] and not r["success"] for r in R),
             "reserve": sum(not r["reserve_ok"] for r in R),
             "license": sum(r["reserve_ok"] and not r["lic_ok"] for r in R)}
        left = 0.0
        for k, col, hatch, lab in cats:
            w = 100.0 * c[k] / n if n else 0
            ax[0].barh(i, w, left=left, color=col, hatch=hatch, edgecolor="white", lw=0.5, height=0.7,
                       label=lab if i == 0 else None)
            left += w
        ax[0].text(101, i, f"{100.0 * c['success'] / n:.0f}%", va="center", ha="left", fontsize=8, color=st.INK)
    nro = len([r for r in P if r["strat"] == "recentofficial" and r.get("q") is not None])
    ax[0].set_yticks(range(len(order)), [S_SHORT[s] + (f" (n={nro})" if s == "recentofficial" else "")
                                         for s in order], fontsize=8)
    ax[0].invert_yaxis()
    ax[0].set_xlim(0, 112)
    ax[0].set_xticks([0, 50, 100])
    ax[0].set_xlabel("Cells (%)")
    ax[0].set_title("Naive picks fail", fontsize=9, loc="right")
    hA = ax[0].get_legend_handles_labels()
    # B: mean gap to best feasible per metric (ratio metrics), one row per metric, one marker per strategy
    ms = []
    for sub in LANG_SUBS:
        ms += sorted({r["metric"] for r in P if r["sub"] == sub})
    col = {"atlas": st.RED, "recentofficial": st.RED_LIGHT, "topscore": st.GRAY_DARK, "largest": st.BLUE, "newest": st.GRAY, "downloads": st.BLUE_LIGHT}
    mk = {"atlas": "o", "recentofficial": "P", "topscore": "D", "largest": "s", "newest": "^", "downloads": "v"}
    seen_lab = set()
    for j, s in enumerate(order):
        for i, m in enumerate(ms):
            R = [r["gap"] for r in P if r["strat"] == s and r["metric"] == m and r.get("gap") is not None]
            if R:
                ax[1].scatter(np.mean(R), i + (j - 2.5) * 0.11, marker=mk[s], s=16, color=col[s], lw=0.4,
                              edgecolor="white" if s == "atlas" else col[s], zorder=3 if s == "atlas" else 2,
                              label=None if s in seen_lab else seen_lab.add(s) or S_SHORT[s])
    ax[1].axvline(0, color=st.GREY, lw=0.8, ls=(0, (4, 2)))
    ax[1].set_yticks(range(len(ms)), [METRIC_LABEL.get(m, m) for m in ms], fontsize=8)
    ax[1].invert_yaxis()
    ax[1].set_xlabel("Gap to best (pts)")
    ax[1].set_xlim(-10, 85)
    ax[1].set_xticks([0, 25, 50, 75])
    ax[1].set_title("Naive picks lose points", fontsize=9, loc="right")
    ax[1].legend(loc="lower right", fontsize=7, frameon=False, handletextpad=0.2, borderaxespad=0.2,
                 labelspacing=0.25)
    # C: speed of the deployed file relative to the atlas pick, MEASURED (16 GB CPU) filled, PREDICTED hollow
    rng = np.random.default_rng(1)
    naive = ["topscore", "largest", "newest", "downloads"]
    for i, s in enumerate(naive):
        for ev, filled, dy in (("MEASURED", True, -0.17), ("PREDICTED", False, 0.17)):
            v = np.array([r["speed_log2"] for r in P if r["strat"] == s and r.get("speed_ev") == ev])
            if not len(v):
                continue
            ax[2].scatter(v, i + dy + rng.uniform(-0.08, 0.08, len(v)), s=7, marker=mk[s], lw=0.6, alpha=0.7,
                          color=col[s] if filled else "none", edgecolor=col[s], rasterized=True)
            ax[2].plot([np.median(v)] * 2, [i + dy - 0.14, i + dy + 0.14], color=st.INK, lw=1.4)
    ax[2].axvline(0, color=st.GREY, lw=0.8, ls=(0, (4, 2)))
    ax[2].set_yticks(range(len(naive)), [S_SHORT[s] for s in naive], fontsize=8)
    ax[2].invert_yaxis()
    ax[2].set_xlim(-3.6, 2.6)
    ax[2].set_xticks([-3, -1, 0, 1, 2], ["1/8", "1/2", "1", "2", "4"])
    ax[2].set_xlabel("Speed / screen+score pick (log)")
    ax[2].set_title("Similar or slower", fontsize=9, loc="right")
    from matplotlib.lines import Line2D
    hC = ([Line2D([], [], marker="o", ls="", color=st.GRAY_DARK, ms=4),
           Line2D([], [], marker="o", ls="", mfc="none", color=st.GRAY_DARK, ms=4)],
          ["Speed measured (16 GB CPU)", "Speed predicted"])
    fig.legend(hA[0] + hC[0], hA[1] + hC[1], loc="outside lower center", ncol=3, fontsize=7,
               frameon=False, handlelength=1.2, columnspacing=1.0, handletextpad=0.4)
    st.panel_labels(list(ax))
    return fig


# --------------------------------------------------------------------------- main

def pick_examples(rows):
    """Three illustrative cells: the chat/IFEval commercial cell on the 16 GB laptop, then the cells (8 GB tiers,
    reasoning or long context; then embeddings) where the naive strategies disagree most with the atlas."""
    by = defaultdict(dict)
    for r in rows:
        by[(r["tier"], r["metric"], r["lic"])][r["strat"]] = r
    out = []
    want = [("cpu_4c_16g", "ifeval", "commercial")]
    for k in want:
        if k in by:
            out.append(k)

    def score(k):
        c = by[k]
        return (sum(1 for s in NAIVE if c.get(s, {}).get("model") and not c[s].get("success")),
                np.mean([c[s].get("gap") or 0 for s in NAIVE if c.get(s, {}).get("model")]))
    ks = [k for k in by if k[0] in ("phone_8g", "cpu_4c_8g", "sbc_8g", "apple_8g") and k not in out
          and k[1] not in {x[1] for x in out} and k[1] not in ELO]
    if ks:
        out.append(max(ks, key=lambda k: (score(k), k)))
    # a cell where the leaderboard pick (highest score that fits nominally) leaves no reserve
    ks = [k for k in by if k not in out and k[1] not in {x[1] for x in out} and k[1] not in ELO
          and by[k].get("topscore", {}).get("model") and not by[k]["topscore"]["reserve_ok"]]
    if ks:
        out.append(max(ks, key=lambda k: (score(k), k)))
    return out


def main(argv=None):
    global RECENT_DAYS
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--atlas", default=str(F.ROOT / "site/data/atlas.json"))
    ap.add_argument("--out", default=str(HERE.parent / "generated"))
    a = ap.parse_args(argv)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    atlas = json.loads(Path(a.atlas).read_text())
    import datetime as _dt
    SNAP_DATE[0] = _dt.date.fromisoformat(str(atlas["generated_at"])[:10])
    F.apply_load_rule(atlas)
    subs = F.taxonomy()
    F.apply_hand_resolution(atlas, subs)      # same snapshot state the paper's analyses see
    nums = F.Numbers(False)
    nums.set("acl.rq3.atlas.sha", F.sha256(a.atlas)[:12])

    models, metrics, usable = load(atlas, subs)
    rows = cells(models, metrics, usable)
    # long-context metrics are judged at 128k, so a pick must fit a 128k 16-bit KV cache (paper/longctx.py rule,
    # as RQ1); with the 4k fit used before round 7 they had cells, at 128k no tier has two feasible scored models
    LC_RULE[0] = False
    r4k = cells(models, [f for f in metrics if f["metric"] in LC_METRICS], usable)
    LC_RULE[0] = True
    nums.set("acl.rq3.lc.cells.fourk", len({(r["tier"], r["metric"], r["lic"]) for r in r4k}))
    nums.set("acl.rq3.lc.cells", len({(r["tier"], r["metric"], r["lic"]) for r in rows if r["metric"] in LC_METRICS}))
    for m_ in sorted(LC_METRICS):
        nums.set(f"acl.rq3.lc.{m_.replace('_', '')}.cells.fourk", len({(r["tier"], r["lic"]) for r in r4k if r["metric"] == m_}))
        for t in TIERS:
            fit = [x for x in models.values() if x["model"] in next(f["q"] for f in metrics if f["metric"] == m_)
                   and (t, "reserve_lc") in x["dep"]]
            nums.set(f"acl.rq3.lc.{m_.replace('_', '')}.{t.replace('_', '')}.scoredfit", len(fit))
    nums.set("acl.rq3.lc.ctx", "128k")
    nm_ = len({r["metric"] for r in pooled(rows)})
    nums.set("acl.rq3.sig.minp", 2 * 0.5 ** nm_, "{:.3f}")
    S = summarize(rows, nums)
    for s_ in STRATS:     # scored-pool license counts (the audit's open-pool counts are acl.rq3.audit.open.*)
        com_ = [r for r in pooled(rows) if r["strat"] == s_ and r["lic"] == "commercial" and r.get("q") is not None]
        nums.set(f"acl.rq3.{s_}.licfail.count", sum(not r["lic_ok"] for r in com_))
        nums.set(f"acl.rq3.{s_}.licfail.den", len(com_))
    nums.set("acl.rq3.tol", TOL, "{:.0f}")
    nums.set("acl.rq3.success.pts", SUCCESS, "{:.0f}")
    nums.set("acl.rq3.tie.pts", TIE, "{:.0f}")
    nums.set("acl.rq3.buf.gb", BUF_GB, "{:.1f}")
    nums.set("acl.rq3.elo.cells", len({(r["tier"], r["lic"]) for r in rows if r["elo"]}))
    nums.set("acl.rq3.cands.median", float(np.median([r["n_feas"] for r in rows if r["strat"] == "atlas"])), "{:.0f}")
    nums.set("acl.rq3.naivecands.median", float(np.median([r["n_cand"] for r in rows if r["strat"] == "atlas"])), "{:.0f}")
    nums.set("acl.rq3.models", len({r["model"] for r in rows if r.get("model")}))
    # effective sample: distinct models behind the pooled cells
    P0 = pooled(rows)
    nums.set("acl.rq3.cells.all", len({(r["tier"], r["metric"], r["lic"]) for r in rows}))
    nums.set("acl.rq3.models.pooled", len({r["model"] for r in P0}))
    for s_ in STRATS:
        nums.set(f"acl.rq3.{s_}.distinct", len({r["model"] for r in P0 if r["strat"] == s_}))
    best_models = set()
    for f in metrics:
        if f["elo"]:
            continue
        for t in TIERS:
            for lname, need in LICENSES.items():
                feas = [models[m] for m in f["q"] if (t, rule_for(f["metric"])) in models[m]["dep"]
                        and lic_ok(models[m], need)]
                if len(feas) >= 2:
                    best_models.add(max(feas, key=lambda x: (f["q"][x["model"]], x["model"]))["model"])
    nums.set("acl.rq3.bestfeas.distinct", len(best_models))
    nums.set("acl.rq3.metricclusters", len({r["metric"] for r in P0}))
    decomposition(rows, nums, out / "tab_acl_rq3_decomp.tex")
    for t in TIERS:
        nums.set(f"acl.rq3.usable.{t.replace('_', '')}", usable[t], "{:.1f}")

    # ---- robustness
    rob = []

    def rob_row(label, key, rr):
        P = pooled(rr)
        if not P:
            return
        n = len({(r["tier"], r["metric"], r["lic"]) for r in P})
        sa = [r["success"] for r in P if r["strat"] == "atlas" and r.get("success") is not None]
        bests = []
        for s in NAIVE:
            v = [r["success"] for r in P if r["strat"] == s and r.get("success") is not None]
            if v:
                bests.append((100.0 * np.mean(v), s))
        g = cboot([r for r in P if r["strat"] == "largest"], lambda r: None if r.get("q") is None else
                  [x for x in P if x["strat"] == "atlas" and (x["tier"], x["metric"], x["lic"]) ==
                   (r["tier"], r["metric"], r["lic"])][0]["q"] - r["q"])
        A = 100.0 * np.mean(sa) if sa else None
        B = max(bests) if bests else (None, None)
        nums.set(f"acl.rq3.rob.{key}.cells", n)
        nums.set(f"acl.rq3.rob.{key}.atlas", A, "{:.0f}")
        nums.set(f"acl.rq3.rob.{key}.bestnaive", B[0], "{:.0f}")
        nums.set(f"acl.rq3.rob.{key}.bestnaive.name", S_LABEL.get(B[1], "--").lower())
        nums.set(f"acl.rq3.rob.{key}.gain", g[0], "{:.1f}")
        if g[1] is not None:
            nums.set(f"acl.rq3.rob.{key}.gain.lo", g[1], "{:.1f}")
            nums.set(f"acl.rq3.rob.{key}.gain.hi", g[2], "{:.1f}")
        gs = _ci(g, "{:.1f}")
        rob.append((label, (n, "--" if A is None else f"{A:.0f}",
                            "--" if B[0] is None else f"{B[0]:.0f} ({S_SHORT[B[1]].lower()})", gs)))

    rob_row("Main (reserve = fits with 10\\% headroom)", "main", rows)
    rob_row("Strict reserve (+1.5\\,GB for text files $\\geq$2\\,GB)", "strict",
            cells(models, metrics, usable, feas_rule="strict"))
    rob_row("Naive strategies screen the license", "naivelic", cells(models, metrics, usable, naive_lic=True))
    rob_row("Naive strategies also keep the reserve and license", "naiveall",
            cells(models, metrics, usable, naive_rule="reserve", naive_lic=True))
    rob_row("Screen+score ignores speed (TOL = 0)", "tol0", cells(models, metrics, usable, tol=0.0))
    rob_row("Screen+score trades up to 5 pts for speed", "tol5", cells(models, metrics, usable, tol=5.0))
    m16, mt16, _ = load(atlas, subs, min_bits=16)
    rob_row("Only 16-bit files fit (lower bound)", "fit16", cells(m16, mt16, usable))
    # held-out judge: pick by one metric of a task, judge on the other (models scored on both). Each direction is
    # its own row: the arena judge is an Elo-implied score, never pooled with ratio metrics.
    by_sub = defaultdict(list)
    for f in metrics:
        by_sub[f["sub"]].append(f)
    pairs = []
    for sub, fs in by_sub.items():
        for f in fs:
            for g in fs:
                if f is not g:
                    pairs.append((f, g))
    npairs = 0
    for f, g in pairs:
        ho = cells(models, [f], usable, judge={f["metric"]: g})
        if not ho:
            continue
        npairs += 1
        for r in ho:
            r["elo"] = False
        key = f"ho.{f['metric'].replace('_', '')}.{g['metric'].replace('_', '')}"
        rob_row(f"Pick by {METRIC_LABEL[f['metric']]}, judge on {METRIC_LABEL[g['metric']]}"
                + (r"$^\dagger$" if g["metric"] in ELO else ""), key, ho)
        for s in STRATS:
            v = [r["q"] for r in ho if r["strat"] == s and r.get("q") is not None]
            if v:
                nums.set(f"acl.rq3.{key}.{s}.q", float(np.mean(v)), "{:.0f}")
    nums.set("acl.rq3.ho.pairs", npairs)
    # open pool: naive strategies pick from every fitting edge model of the task, scored or not
    op = cells(models, metrics, usable, pool="open")
    for s in ("largest", "downloads", "newest"):
        R = [r for r in pooled(op) if r["strat"] == s]
        if R:
            nums.set(f"acl.rq3.open.{s}.unscored", 100.0 * np.mean([r.get("q") is None for r in R]), "{:.0f}")
            nums.set(f"acl.rq3.open.{s}.n", len(R))
    # independent judge (decision_gain): pick by leaderboard IFEval, judge on our IFEval re-run
    dm, _dmt = D.load(atlas, subs, F.ROOT)
    ij = D.independent_judge(dm, F.ROOT)
    if ij:
        nums.set("acl.rq3.ij.models", ij["models"])
        nums.set("acl.rq3.ij.users", ij["users"])
        nums.set("acl.rq3.ij.oraclegap", ij["oracle_gap"], "{:.1f}")
        for p in ("biggest", "downloads", "newest"):
            nums.set(f"acl.rq3.ij.{p}", ij[p], "{:.1f}")
            if ij.get(p + ".lo") is not None:
                nums.set(f"acl.rq3.ij.{p}.lo", ij[p + ".lo"], "{:.1f}")
                nums.set(f"acl.rq3.ij.{p}.hi", ij[p + ".hi"], "{:.1f}")

    nums.set("acl.rq3.recent.cut", (SNAP_DATE[0] - __import__("datetime").timedelta(days=RECENT_DAYS)).isoformat())
    nums.set("acl.rq3.recentofficial.cells", len([r for r in pooled(rows) if r["strat"] == "recentofficial"]))
    nums.set("acl.rq3.officialorgs.n", len(OFFICIAL_ORGS))

    # success at other tolerances, incl. the measured harness noise: p10-p90 spread of (published - own) IFEval on
    # the Q8_0 re-run (the same files, the same metric), in points
    import csv as _csv
    d = [float(r["delta_pts"]) for r in _csv.DictReader(open(F.ROOT / "docs/reports/ifeval_recheck_run47686575302.csv"))
         if r["source"] == "leaderboard" and r.get("delta_pts")]
    noise = float(np.percentile(d, 90) - np.percentile(d, 10))
    nums.set("acl.rq3.noise.pts", noise, "{:.1f}")
    nums.set("acl.rq3.noise.n", len(d))
    tols = [("1", 1.0), ("2", 2.0), ("5", 5.0), ("noise", noise)]
    tolrows = []
    for tk, tv in tols:
        line = []
        for s_ in STRATS:
            R = [r for r in pooled(rows) if r["strat"] == s_ and r.get("q") is not None]
            v = 100.0 * np.mean([r["feasible"] and r["best_feas"] - r["q"] <= tv for r in R]) if R else None
            nums.set(f"acl.rq3.tol{tk}.{s_}.success", v, "{:.0f}")
            line.append(v)
        tolrows.append((tk, tv, line))

    # shortcuts given the reserve and the license screen: what is left is ranking
    scr = cells(models, metrics, usable, naive_rule="reserve", naive_lic=True)
    PS = pooled(scr)
    for s_ in STRATS:
        R = [r for r in PS if r["strat"] == s_ and r.get("q") is not None]
        if not R:
            continue
        nums.set(f"acl.rq3.screened.{s_}.success", 100.0 * np.mean([bool(r["success"]) for r in R]), "{:.0f}")
        nums.set(f"acl.rq3.screened.{s_}.gap", float(np.mean([r["gap"] for r in R])), "{:.1f}")
        nums.set(f"acl.rq3.screened.{s_}.n", len(R))
        for tk, tv in tols:
            nums.set(f"acl.rq3.screened.tol{tk}.{s_}.success",
                     100.0 * np.mean([r["best_feas"] - r["q"] <= tv for r in R]), "{:.0f}")

    # official instruct models of any age (coverage check for the recent-official baseline)
    _rd = RECENT_DAYS
    RECENT_DAYS = 100000
    try:
        oa = [r for r in pooled(cells(models, metrics, usable)) if r["strat"] == "recentofficial" and r.get("q") is not None]
    finally:
        RECENT_DAYS = _rd
    if oa:
        nums.set("acl.rq3.officialany.cells", len(oa))
        nums.set("acl.rq3.officialany.success", 100.0 * np.mean([bool(r["success"]) for r in oa]), "{:.0f}")
        nums.set("acl.rq3.officialany.gap", float(np.mean([r["gap"] for r in oa])), "{:.1f}")
        nums.set("acl.rq3.officialany.reservefail", 100.0 * np.mean([not r["reserve_ok"] for r in oa]), "{:.0f}")
        nums.set("acl.rq3.officialany.quality", 100.0 * np.mean([r["feasible"] and not r["success"] for r in oa]), "{:.0f}")
        com = [r for r in oa if r["lic"] == "commercial"]
        nums.set("acl.rq3.officialany.licfail", 100.0 * np.mean([not r["lic_ok"] for r in com]) if com else None, "{:.0f}")
        nums.set("acl.rq3.officialany.distinct", len({r["model"] for r in oa}))
        nums.set("acl.rq3.officialany.tolnoise.success",
                 100.0 * np.mean([r["feasible"] and r["best_feas"] - r["q"] <= noise for r in oa]), "{:.0f}")

    # metric-level inference (7 clusters are too few for a cluster bootstrap): per metric, the mean over its cells of
    # (joint - strategy) quality and of the success difference; exact two-sided sign test and exact sign-flip
    # permutation test of the mean over metrics. Main (unscreened) and screened.
    from math import comb
    def sign_p(pos, neg):
        n = pos + neg
        if n == 0:
            return None
        k = min(pos, neg)
        return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)

    def flip_p(v):
        v = np.asarray(v, float)
        if len(v) == 0:
            return None
        obs = abs(v.mean())
        import itertools
        hits = sum(abs((v * np.array(sg)).mean()) >= obs - 1e-12 for sg in itertools.product((1, -1), repeat=len(v)))
        return hits / 2 ** len(v)

    sigrows = []
    for tag, RR in (("main", pooled(rows)), ("screened", PS)):
        for s_ in NAIVE:
            per_q, per_s = [], []
            for m in sorted({r["metric"] for r in RR}):
                A = {(r["tier"], r["lic"]): r for r in RR if r["metric"] == m and r["strat"] == "atlas"}
                B = [r for r in RR if r["metric"] == m and r["strat"] == s_ and r.get("q") is not None
                     and (r["tier"], r["lic"]) in A]
                if not B:
                    continue
                per_q.append(float(np.mean([A[(r["tier"], r["lic"])]["q"] - r["q"] for r in B])))
                per_s.append(100.0 * float(np.mean([bool(A[(r["tier"], r["lic"])]["success"]) - bool(r["success"])
                                                     for r in B])))
            k = f"acl.rq3.sig.{tag}.{s_}"
            for nm, v in (("q", per_q), ("succ", per_s)):
                pos, neg = sum(x > 1e-9 for x in v), sum(x < -1e-9 for x in v)
                nums.set(f"{k}.{nm}.pos", pos)
                nums.set(f"{k}.{nm}.neg", neg)
                nums.set(f"{k}.{nm}.zero", len(v) - pos - neg)
                ps, pf = sign_p(pos, neg), flip_p(v)
                nums.set(f"{k}.{nm}.signp", ps, "{:.3f}")
                nums.set(f"{k}.{nm}.permp", pf, "{:.3f}")
                nums.set(f"{k}.{nm}.mean", float(np.mean(v)) if v else None, "{:.1f}")
                sigrows.append((tag, s_, nm, len(v), pos, neg, float(np.mean(v)) if v else None, ps, pf))

    L = [r"\begin{tabular}{@{}lrrrr@{}}", r"\toprule",
         r"Strategy & 1 pt & 2 pts & 5 pts & " + f"{noise:.1f}" + r" pts (noise) \\", r"\midrule",
         r"\multicolumn{5}{@{}l}{\emph{As used: nominal fit, license not checked}} \\"]
    for i, s_ in enumerate(STRATS):
        L.append(f"{S_LABEL[s_]} & " + " & ".join("--" if t[2][i] is None else f"{t[2][i]:.0f}" for t in tolrows)
                 + r" \\")
    L += [r"\midrule", r"\multicolumn{5}{@{}l}{\emph{Given the reserve and the license screen}} \\"]
    for s_ in NAIVE:
        L.append(f"{S_LABEL[s_]} & " + " & ".join(nums.vals.get(f"acl.rq3.screened.tol{tk}.{s_}.success", "--")
                                                   for tk, _ in tols) + r" \\")
    L += [r"\bottomrule", r"\end{tabular}"]
    (out / "tab_acl_rq3_tol.tex").write_text("\n".join(L) + "\n")

    def fp(x):
        return "--" if x is None else ("$<$0.001" if x < 0.001 else f"{x:.3f}")
    L = [r"\begin{tabular}{@{}llrrrrr@{}}", r"\toprule",
         r"Shortcuts & Joint vs. & Metrics & Joint better / worse & Mean (pts) & Sign test $p$ & Sign-flip $p$ \\",
         r"\midrule"]
    for tag, s_, nm, n, pos, neg, mean, ps, pf in sigrows:
        if nm != "q":
            continue
        L.append(f"{'As used' if tag == 'main' else 'Screened'} & {S_LABEL[s_]} & {n} & {pos} / {neg} & "
                 f"{'--' if mean is None else f'{mean:.1f}'.replace('-', '$-$')} & {fp(ps)} & {fp(pf)} \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    (out / "tab_acl_rq3_sig.tex").write_text("\n".join(L) + "\n")

    op_rows = cells(models, metrics, usable, pool="open")
    # memory-error sensitivity: raise every file's computed need by the worst measured memory error and recount
    # reserve breaks of the open-pool picks (picks unchanged: the shortcuts do not know the error)
    nums.set("acl.rq3.audit.memerr.gb", MEMERR_GB, "{:.2f}")

    def reserve_ok_err(mid, t, metric, err):
        x = models[mid]
        if metric in LC_METRICS and LC_RULE[0]:
            return (t, "reserve_lc") in x["dep"]          # long-context cells are excluded anyway
        return any(m is not None and cf.get(t) in ("fits", "tight") and m + err <= 0.9 * usable[t]
                   for m, cf in x["mems"])
    chk = [r for r in op_rows if r.get("model") and not r["elo"]]
    nums.set("acl.rq3.audit.memerr.check.agree", sum(reserve_ok_err(r["model"], r["tier"], r["metric"], 0.0)
                                                     == r["reserve_ok"] for r in chk))
    nums.set("acl.rq3.audit.memerr.check.n", len(chk))
    for s_ in STRATS:
        R_ = [r for r in chk if r["strat"] == s_]
        if R_:
            nums.set(f"acl.rq3.audit.memerr.{s_}.reserve.count",
                     sum(not reserve_ok_err(r["model"], r["tier"], r["metric"], MEMERR_GB) for r in R_))
            nums.set(f"acl.rq3.audit.memerr.{s_}.reserve.den", len(R_))
            nums.set(f"acl.rq3.audit.memerr.{s_}.reserve", 100.0 * np.mean(
                [not reserve_ok_err(r["model"], r["tier"], r["metric"], MEMERR_GB) for r in R_]))
    # ---- quality evidence of the deployed file: lossless (main) / measured-or-predicted retention / 16-bit only
    def ev_keys(label, RR):
        P_ = pooled(RR)
        A_ = {(r["tier"], r["metric"], r["lic"]): r for r in P_ if r["strat"] == "atlas"}
        nums.set(f"acl.rq3.ev.{label}.cells", len(A_))
        for s_ in STRATS:
            R_ = [r for r in P_ if r["strat"] == s_ and r.get("q") is not None]
            if not R_:
                continue
            k = f"acl.rq3.ev.{label}.{s_}"
            e = cboot(R_, lambda r: 100.0 * bool(r["success"]))
            nums.set(k + ".success", e[0], "{:.0f}")
            if e[1] is not None:
                nums.set(k + ".success.lo", e[1], "{:.0f}")
                nums.set(k + ".success.hi", e[2], "{:.0f}")
            if s_ != "atlas":
                g_ = cboot(R_, lambda r: A_[(r["tier"], r["metric"], r["lic"])]["q"] - r["q"]
                           if (r["tier"], r["metric"], r["lic"]) in A_ else None)
                nums.set(k + ".gain", g_[0], "{:.1f}")
                if g_[1] is not None:
                    nums.set(k + ".gain.lo", g_[1], "{:.1f}")
                    nums.set(k + ".gain.hi", g_[2], "{:.1f}")
            if label == "adj":
                for lv, nm in (("MEASURED", "measured"), ("PREDICTED", "predicted"), ("ORIGINAL", "original"),
                               ("NONE", "none")):
                    nums.set(f"{k}.ret.{nm}", 100.0 * np.mean([r.get("ret_ev") == lv for r in R_]), "{:.0f}")
        return P_
    ev_rows = {"lossless": rows, "adj": cells(models, metrics, usable, qmode="adj"), "original": None}
    m16_, mt16_, _ = load(atlas, subs, min_bits=16)
    ev_rows["original"] = cells(m16_, mt16_, usable)
    for lab, RR in ev_rows.items():
        ev_keys(lab, RR)
    L = [r"\begin{tabular}{@{}lrrrrrr@{}}", r"\toprule",
         r" & \multicolumn{2}{c}{Lossless (main)} & \multicolumn{2}{c}{Measured/predicted retention} & "
         r"\multicolumn{2}{c}{16-bit files only} \\",
         r"Strategy & Success (\%) & Joint gain & Success (\%) & Joint gain & Success (\%) & Joint gain \\", r"\midrule"]
    def cell_(lab, s_, w):
        v = nums.vals.get(f"acl.rq3.ev.{lab}.{s_}.{w}")
        if v is None:
            return "--"
        lo, hi = nums.vals.get(f"acl.rq3.ev.{lab}.{s_}.{w}.lo"), nums.vals.get(f"acl.rq3.ev.{lab}.{s_}.{w}.hi")
        t_ = v + (f" [{lo}, {hi}]" if lo is not None and w == "gain" else "")
        return t_.replace("-", "$-$")
    for s_ in STRATS:
        L.append(f"{S_LABEL[s_]} & " + " & ".join(f"{cell_(lab, s_, 'success')} & {cell_(lab, s_, 'gain')}"
                                                  for lab in ("lossless", "adj", "original")) + r" \\")
    L.append(r"\midrule")
    L.append(r"Cells & \multicolumn{2}{c}{" + nums.vals["acl.rq3.ev.lossless.cells"] + r"} & \multicolumn{2}{c}{"
             + nums.vals["acl.rq3.ev.adj.cells"] + r"} & \multicolumn{2}{c}{" + nums.vals["acl.rq3.ev.original.cells"]
             + r"} \\")
    L += [r"\bottomrule", r"\end{tabular}"]
    (out / "tab_acl_rq3_evidence.tex").write_text("\n".join(L) + "\n")

    # ---- official releases only: every strategy, candidates restricted to official models
    m_off = {k_: v_ for k_, v_ in models.items() if v_["official"]}
    off = pooled(cells(m_off, metrics, usable))
    A_ = {(r["tier"], r["metric"], r["lic"]): r for r in off if r["strat"] == "atlas"}
    nums.set("acl.rq3.off.cells", len(A_))
    nums.set("acl.rq3.off.models", len({r["model"] for r in off}))
    for s_ in STRATS:
        R_ = [r for r in off if r["strat"] == s_ and r.get("q") is not None]
        if not R_:
            continue
        k = f"acl.rq3.off.{s_}"
        nums.set(k + ".success", 100.0 * np.mean([bool(r["success"]) for r in R_]), "{:.0f}")
        nums.set(k + ".reservefail", 100.0 * np.mean([not r["reserve_ok"] for r in R_]), "{:.0f}")
        com = [r for r in R_ if r["lic"] == "commercial"]
        nums.set(k + ".licfail", 100.0 * np.mean([not r["lic_ok"] for r in com]) if com else None, "{:.0f}")
        nums.set(k + ".n", len(R_))
        if s_ != "atlas":
            g_ = cboot(R_, lambda r: A_[(r["tier"], r["metric"], r["lic"])]["q"] - r["q"])
            nums.set(k + ".gain", g_[0], "{:.1f}")
            if g_[1] is not None:
                nums.set(k + ".gain.lo", g_[1], "{:.1f}")
                nums.set(k + ".gain.hi", g_[2], "{:.1f}")

    # ---- constraint audit (no quality judge): reserve broken, license need broken, no score on the task.
    # Open pool = the shortcut chooses from every fitting edge model of the task, scored or not (how it is used);
    # the scored pool is the main analysis. Highest score can only pick scored models by definition.
    def audit(RR, tag):
        res = {}
        for s_ in STRATS:
            R_ = [r for r in RR if r["strat"] == s_ and r.get("model") is not None and not r["elo"]]
            if not R_:
                continue
            k = f"acl.rq3.audit.{tag}.{s_}"
            vals = {
                "reserve": cboot(R_, lambda r: 100.0 * (not r["reserve_ok"])),
                "license": cboot([r for r in R_ if r["lic"] == "commercial"], lambda r: 100.0 * (not r["lic_ok"])),
                "noscore": cboot(R_, lambda r: 100.0 * (r.get("q") is None)),
                "any": cboot(R_, lambda r: 100.0 * ((not r["reserve_ok"]) or (not r["lic_ok"]) or r.get("q") is None)),
            }
            vals["anyconstraint"] = cboot(R_, lambda r: 100.0 * ((not r["reserve_ok"]) or (not r["lic_ok"])))
            com_ = [r for r in R_ if r["lic"] == "commercial"]
            # counts and denominators: reserve and any* over all cells, license over commercial cells
            nums.set(k + ".reserve.count", sum(not r["reserve_ok"] for r in R_))
            nums.set(k + ".reserve.den", len(R_))
            nums.set(k + ".license.count", sum(not r["lic_ok"] for r in com_))
            nums.set(k + ".license.den", len(com_))
            nums.set(k + ".noscore.count", sum(r.get("q") is None for r in R_))
            nums.set(k + ".anyconstraint.count", sum((not r["reserve_ok"]) or (not r["lic_ok"]) for r in R_))
            nums.set(k + ".either.count", sum((not r["reserve_ok"]) or (not r["lic_ok"]) for r in R_))
            nums.set(k + ".either", 100.0 * np.mean([(not r["reserve_ok"]) or (not r["lic_ok"]) for r in R_]))
            nums.set(k + ".any.count", sum((not r["reserve_ok"]) or (not r["lic_ok"]) or r.get("q") is None for r in R_))
            # license breaks by kind: D non-commercial, C copyleft, E split into not yet audited (catch-all or
            # missing tag: decision rule/default_e) and audited but unclear (decision curated)
            kinds = Counter()
            for r in com_:
                if r["lic_ok"]:
                    continue
                t_ = r.get("license_tier")
                kinds["E.audited" if t_ == "E" and r.get("licdec") == "curated" else
                      "E.unaudited" if t_ == "E" else str(t_)] += 1
            for kk in ("C", "D", "E.unaudited", "E.audited"):
                nums.set(f"{k}.license.{kk.replace('.', '')}.count", kinds.get(kk, 0))
            for nm, e in vals.items():
                nums.set(f"{k}.{nm}", e[0], "{:.0f}")
                if e[1] is not None:
                    nums.set(f"{k}.{nm}.lo", e[1], "{:.0f}")
                    nums.set(f"{k}.{nm}.hi", e[2], "{:.0f}")
            nums.set(k + ".n", len(R_))
            res[s_] = vals
        return res
    au_open = audit(op_rows, "open")
    au_sc = audit(pooled(rows), "scored")
    nums.set("acl.rq3.audit.open.cells", len({(r["tier"], r["metric"], r["lic"]) for r in op_rows if not r["elo"]}))
    nums.set("acl.rq3.audit.open.median.cands", float(np.median([r["n_cand"] for r in op_rows
                                                                if r["strat"] == "atlas" and not r["elo"]])), "{:.0f}")

    def ci_(e):
        if e[0] is None:
            return "--"
        d = degenerate(e[0], e[1], e[2], e[3], pct=True)
        if d is not None:
            return d
        return f"{e[0]:.0f}" + (f" [{e[1]:.0f}, {e[2]:.0f}]" if e[1] is not None else "")
    def kv(k):
        v = nums.vals.get(k)
        return int(v) if v is not None and str(v).isdigit() else 0
    L = [r"\begin{tabular}{@{}lrrrrrrr@{}}", r"\toprule",
         r"Strategy & Cells & Breaks reserve & Breaks license need & \multicolumn{2}{c}{of which (count)} & "
         r"Breaks either & No score on task \\",
         r" & with a pick & (\% of cells) & (\% of commercial cells) & forbidden (C/D) & unverified (E) & "
         r"(\% of cells) & (coverage, \% of cells) \\",
         r"\midrule"]
    for s_ in STRATS:
        if s_ in au_open:
            v = au_open[s_]
            b = f"acl.rq3.audit.open.{s_}.license."
            forb = kv(b + "C.count") + kv(b + "D.count")
            unv = kv(b + "Eunaudited.count") + kv(b + "Eaudited.count")
            n = nums.vals.get(f"acl.rq3.audit.open.{s_}.n", "--")
            L.append(f"{S_LABEL[s_]} & {n} & {ci_(v['reserve'])} & {ci_(v['license'])} & {forb} & {unv} & "
                     f"{ci_(v['anyconstraint'])} & {ci_(v['noscore'])} \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    (out / "tab_acl_rq3_audit.tex").write_text("\n".join(L) + "\n")

    # one definition of "candidates": per cell, the models a heuristic chooses from
    nums.set("acl.rq3.cands.open.median", float(np.median([r["n_cand"] for r in op_rows
                                                           if r["strat"] == "atlas" and not r["elo"]])), "{:.0f}")
    nums.set("acl.rq3.models.scoredpool", len({m for f in metrics if not f["elo"] for m in f["q"] if m in models}))

    # reconciliation of the tables that report reserve / license failures: pool, category, denominator, counts
    PR = pooled(rows)

    def cnt(RR, s_, what):
        R_ = [r for r in RR if r["strat"] == s_ and r.get("model") is not None and not r["elo"]]
        if what == "reserve":
            return sum(not r["reserve_ok"] for r in R_), len(R_)
        com_ = [r for r in R_ if r["lic"] == "commercial"]
        return sum(not r["lic_ok"] for r in com_), len(com_)

    def frac(c):
        return f"{c[0]}/{c[1]} ({100.0 * c[0] / c[1]:.0f}\\%)" if c[1] else "--"

    def excl(s_, res_ok, lic_ok_):
        R_ = [r for r in PR if r["strat"] == s_ and r.get("q") is not None]
        return sum((r["reserve_ok"] == res_ok) and (r["lic_ok"] == lic_ok_) for r in R_), len(R_)

    RS = ("largest", "newest", "topscore")
    L = [r"\begin{tabular}{@{}llll" + "@{\\hspace{10pt}}r" * len(RS) + r"@{}}", r"\toprule",
         r"Table & Pool & Category & Denominator & " + " & ".join(S_SHORT[x] for x in RS) + r" \\", r"\midrule"]
    for lab, pool_, RR in (("Constraint audit", "every fitting model", op_rows),
                           ("Outcomes / per task", "scored models", PR)):
        L.append(f"{lab} & {pool_} & breaks reserve & all cells & " +
                 " & ".join(frac(cnt(RR, x, 'reserve')) for x in RS) + r" \\")
        L.append(f"{lab} & {pool_} & breaks license & commercial cells & " +
                 " & ".join(frac(cnt(RR, x, 'license')) for x in RS) + r" \\")
    for cat, a_, b_ in (("reserve only", False, True), ("license only", True, False), ("both", False, False)):
        L.append(f"Failure causes & scored models & {cat} & all cells & " +
                 " & ".join(frac(excl(x, a_, b_)) for x in RS) + r" \\")
        for x in RS:
            c_ = excl(x, a_, b_)
            nums.set(f"acl.rq3.recon.{x}.{cat.replace(' only', 'only').replace(' ', '')}", c_[0])
    L += [r"\bottomrule", r"\end{tabular}"]
    (out / "tab_acl_rq3_recon.tex").write_text("\n".join(L) + "\n")

    # own-harness judges (the picks never saw these scores)
    fmap = {f["metric"]: f for f in metrics}
    judges = []
    rep = F.ROOT / "docs" / "reports"
    if "ifeval" in fmap:
        for key, fn in (("ifevalq8", "ifeval_recheck_run47686575302.csv"), ("ifevalq4", "ifeval_recheck_run48226983155.csv")):
            if (rep / fn).exists():
                judges.append((key, fmap["ifeval"], measured_ifeval(rep / fn)))
    if "mteb_mean" in fmap:
        judges.append(("ndcgfp32", fmap["mteb_mean"], measured_ndcg("FP32")))
        judges.append(("ndcgw4", fmap["mteb_mean"], measured_ndcg("W4-RTN")))
    # held-out chat metric with a model bootstrap too
    if "ifeval" in fmap and "lmarena_text" in fmap:
        # already on the paper's per-metric scale (% of the best open model; arena Elo-implied): no renormalising
        judges.append(("hoarenaifeval", fmap["lmarena_text"], fmap["ifeval"]["q"], False))
        judges.append(("hoifevalarena", fmap["ifeval"], fmap["lmarena_text"]["q"], False))
    jt = []
    for key, f, qj, *rn in judges:
        res = own_judge(models, f, qj, usable, renorm=rn[0] if rn else True)
        if not res:
            continue
        k = f"acl.rq3.oj.{key}"
        nums.set(k + ".models", res["models"])
        nums.set(k + ".cells", res["cells"])
        for kk, v in res.items():
            if kk in ("models", "cells") or v is None:
                continue
            nums.set(f"{k}.{kk}", v, "{:.0f}" if kk.endswith("success") else "{:.1f}")
        jt.append((key, res))
    JLAB = {"ifevalq8": "Published IFEval $\\to$ our IFEval (Q8\\_0 file)",
            "ifevalq4": "Published IFEval $\\to$ our IFEval (Q4\\_K\\_M file)",
            "ndcgfp32": "Published MTEB $\\to$ our SciFact nDCG@10 (FP32)",
            "ndcgw4": "Published MTEB $\\to$ our SciFact nDCG@10 (4-bit sim.)",
            "hoarenaifeval": "LMArena $\\to$ IFEval (held-out metric)",
            "hoifevalarena": "IFEval $\\to$ LMArena$^\\dagger$ (held-out metric)"}

    def g(res, s_):
        e = res.get(s_ + ".gain")
        if e is None:
            return "--"
        lo, hi = res.get(s_ + ".gain.lo"), res.get(s_ + ".gain.hi")
        t_ = f"{e:.1f}" + (f" [{lo:.1f}, {hi:.1f}]" if lo is not None else "")
        return t_.replace("-", "$-$")
    L = [r"\begin{tabular}{@{}lrrrrr@{}}", r"\toprule",
         r"Pick by $\to$ judge on & Models & Cells & S+S vs.\ largest & S+S vs.\ most downl. & S+S vs.\ top score \\",
         r"\midrule"]
    for key, res in jt:
        L.append(f"{JLAB[key]} & {res['models']} & {res['cells']} & {g(res, 'largest')} & {g(res, 'downloads')} & "
                 f"{g(res, 'topscore')} \\\\")
    L += [r"\bottomrule", r"\end{tabular}"]
    (out / "tab_acl_rq3_judges.tex").write_text("\n".join(L) + "\n")

    # ---- outputs
    table_main(S, out / "tab_acl_selection.tex")
    table_task(rows, out / "tab_acl_rq3_task.tex")
    table_pertask(rows, nums, out / "tab_acl_rq3_pertask.tex")
    table_rob(rob, out / "tab_acl_rq3_rob.tex")
    ex = pick_examples(rows)
    table_examples(rows, ex, usable, out / "tab_acl_rq3_examples.tex")
    for i, (t, m, lic) in enumerate(ex, 1):
        R = {r["strat"]: r for r in rows if (r["tier"], r["metric"], r["lic"]) == (t, m, lic)}
        nums.set(f"acl.rq3.ex{i}.tier", TIER_LABEL[t])
        nums.set(f"acl.rq3.ex{i}.metric", METRIC_LABEL.get(m, m))
        nums.set(f"acl.rq3.ex{i}.lic", "commercial use" if lic == "commercial" else "any license")
        nums.set(f"acl.rq3.ex{i}.best", R["atlas"]["best_feas"], "{:.0f}")
        for s, r in R.items():
            if r.get("model"):
                nums.set(f"acl.rq3.ex{i}.{s}.model", r["model"].split("/")[-1])
                nums.set(f"acl.rq3.ex{i}.{s}.q", r["q"], "{:.0f}")
                if r.get("mem") is not None:
                    nums.set(f"acl.rq3.ex{i}.{s}.mem", r["mem"], "{:.1f}")
    plt, st = F.setup_style()
    import rq3_figures as RF
    import rq3_xfer as XF
    this = sys.modules[__name__]
    xpairs, _ = XF.run(this, models, metrics, nums, out)
    figs = [("fig_acl_selection_main", RF.draw_selection_main(plt, st, this, op_rows, S, xpairs, nums)),
            ("fig_acl_selection", RF.draw_main(plt, st, this, rows, op_rows, jt, xpairs)),
            ("fig_acl_rq3_app_audit_tier", RF.draw_audit_tier(plt, st, this, op_rows)),
            ("fig_acl_rq3_app_tolerance", RF.draw_tolerance(plt, st, this, rows, scr, ev_rows, noise)),
            ("fig_acl_rq3_app_speed", draw(plt, st, rows, S)),
            ("fig_acl_rq3_app_xfer", XF.draw(plt, st, this, xpairs))]     # previous 3-panel figure, keeps speed
    for name, fig in figs:
        kw = ({"bbox_inches": fig.bbox_inches, "pad_inches": 0}
              if name in ("fig_acl_selection", "fig_acl_selection_main") else {})   # exact 6.3 x 3.6 in, printed at 100%
        fig.savefig(out / f"{name}.pdf", **kw)
        fig.savefig(out / f"{name}.png", dpi=300, **kw)
        plt.close(fig)
        try:
            F.embed_fonts(out / f"{name}.pdf")
        except BaseException as e:  # ghostscript missing locally: fonts stay TrueType (Type 42)
            print("embed_fonts skipped:", e, file=sys.stderr)
    nums.write(out / "acl_rq3_numbers.tex")
    (out / "acl_rq3_numbers.tex").write_text((out / "acl_rq3_numbers.tex").read_text().replace(
        "Generated by paper/figures.py", "Generated by paper-acl/analyses/rq3_selection.py"))
    ser = [{k: v for k, v in r.items()} for r in rows]
    (out / "rq3_cells.json").write_text(json.dumps({"atlas_sha256": F.sha256(a.atlas), "tol": TOL,
                                                    "success_pts": SUCCESS, "rows": ser}, indent=1, default=str) + "\n")
    print(f"cells={nums.vals.get('acl.rq3.cells')} numbers={len(nums.vals)} -> {out}")
    return nums, rows, S


if __name__ == "__main__":
    main()
