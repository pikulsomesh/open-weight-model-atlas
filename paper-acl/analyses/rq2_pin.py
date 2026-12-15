"""Reproducibility pinning table for every MEASURED quality run the ACL paper's quantization study (RQ2) uses.

One row per measured artifact: (run family, model, file or variant, run). Columns (outside reviewer's list):
model repo + revision (commit sha), exact file + SHA-256, quant format, nominal and on-disk bits per weight,
runtime + build, runner type, harness version, chat template, dataset + split + dataset revision, context and
generation limits, seed, date, run id.

Status of the model revision, per row:
  pinned        the run itself logged the Hugging Face commit (plan filter revision=pin, from 2026-12-14 on)
  recovered     not logged by the run; inferred on a CI runner from the repository's commit history as the last
                commit at or before the run date (tools/hf_pin_recover.py). The file's SHA-256 is the Hub LFS hash
                of that file at that commit, not a hash computed during the run. "file unchanged since" says whether
                the file's bytes are identical at every later commit up to the recovery date, which makes the
                inference independent of the exact run time.
  not recorded  neither logged nor recoverable (e.g. no Hub repository, or the lookup failed)

Inputs: the same files rq2_quant.py reads, plus docs/reports/hf_pin_run*.csv (recovery output) and
docs/reports/run_heads.json (GitHub run id -> harness commit, filled by tools/hf_pin_recover.py --heads).
Run URLs are scrubbed to "run <id>" in everything written to paper-acl/generated/.
"""
from __future__ import annotations

import csv
import glob
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

RUN_RE = re.compile(r"https://github\.com/[^/]+/[^/]+/actions/runs/(\d+)")

# datasets per family: (dataset description, Hub repo for date-based revision recovery or None, kind)
DATASETS = {
    "MC": ("ARC-C val (ikawrakow/validation-datasets-for-llama.cpp), HellaSwag val (klosax/hellaswag_text_data, GitHub), "
           "WinoGrande debiased (ikawrakow/winogrande-eval-for-llama.cpp), WikiText-2 test (ggml-org/ci)",
           [("ikawrakow/validation-datasets-for-llama.cpp", "dataset"), ("ikawrakow/winogrande-eval-for-llama.cpp", "dataset"),
            ("ggml-org/ci", "dataset"), ("klosax/hellaswag_text_data", "github")]),
    "IFEval": ("google/IFEval train (541 prompts)", [("google/IFEval", "dataset")]),
    "GPQA": ("Idavidrein/gpqa gpqa_diamond train (198 items)", [("Idavidrein/gpqa", "dataset")]),
    "Embeddings": ("mteb/scifact test, 300 queries / 1,000-document subset", [("mteb/scifact", "dataset")]),
    "Rerankers": ("BEIR SciFact + NFCorpus test (static UKP archive URL, no version), BM25 top-30", []),
}


GPQA_PAIR_RUNS = {"48740315601", "48671266704", "48699493084"}   # Q8_0 / Q4_K_M / Q4_K_M shard re-run (rq2_quant.load_gpqa)


def _ref_fallback():
    try:
        import yaml
        m = yaml.safe_load((Path(__file__).resolve().parents[2] / "retention/models.yaml").read_text())
        return {x["model_id"]: x["ref_repos"] for x in m.get("llm", []) if x.get("ref_repos")}
    except Exception:  # noqa: BLE001
        return {}


REF_FALLBACK = _ref_fallback()


def run_heads(root):
    p = root / "docs/reports/run_heads.json"
    return json.loads(p.read_text()) if p.exists() else {}


def run_id(url_or_id):
    m = RUN_RE.search(str(url_or_id or ""))
    return m.group(1) if m else (str(url_or_id) if str(url_or_id or "").isdigit() else "")


def day(s):
    return (s or "")[:10]


# --------------------------------------------------------------------------------------------- artifact rows
def artifacts(root: Path, res: dict | None = None) -> list[dict]:
    """Every measured artifact the RQ2 analysis uses. `res` (from rq2_quant.analyse) restricts the model sets to
    the populations actually analysed; without it, every row of the source files is listed."""
    rows = []
    mc_models = {p["model"] for p in res["mc"]} if res else None
    # ---- MC ladders + KLD (llama-perplexity), one row per quantized file, plus the reference file per model
    refs = {}
    for r in csv.DictReader((root / "curated/quant_retention_measured.csv").open()):
        if mc_models is not None and r["model_id"] not in mc_models and r["model_id"] != "HuggingFaceTB/SmolLM2-1.7B-Instruct":
            continue
        base = dict(family="MC", model=r["model_id"], repo=r["variant_repo_id"], runtime="llama.cpp llama-perplexity",
                    build=r["llama_cpp_sha"][:9], runner=r["runner"], date=r["date"], run=run_id(r["run_url"]),
                    template="none (log-likelihood scoring)", ctx="n_ctx 1024 (HellaSwag 2048); KLD 32 chunks x 512", gen="none (scoring)",
                    seed="task shuffle seed not logged", logged_revision="")
        rows.append(base | dict(file=r["variant_file"], quant=r["quant_type"], nominal=r["quant_bits"],
                                bpw=r["bits_per_weight"]))
        refs[(r["model_id"], r["variant_repo_id"], r["reference_quant"])] = base
    for (m, repo, q), base in refs.items():
        rows.append(base | dict(file=f"<{q} file in repo>", quant=q, nominal={"BF16": "16", "F16": "16", "Q8_0": "8.5"}.get(q, ""),
                                bpw="", reference=True))
    # ---- IFEval pairs (llama-server), one row per file
    if_models = {p["model"] for p in res["if"]} if res else None
    for f in sorted(glob.glob(str(root / "docs/reports/ifeval_recheck_run*.csv"))):
        for r in csv.DictReader(open(f)):
            if not r.get("variant_file", "").endswith(".gguf"):
                continue
            if if_models is not None and r["model_id"] not in if_models:
                continue
            rows.append(dict(family="IFEval", model=r["model_id"], repo=r["variant_repo"], file=r["variant_file"],
                             quant=r["quant"], nominal={"Q8_0": "8.5", "Q4_K_M": "4"}.get(r["quant"], ""), bpw="",
                             runtime="llama.cpp llama-server", build=r["llama_build"], runner=r["machine_id"],
                             date=day(r["date_utc"]), run=run_id(r["run_url"]),
                             template="GGUF-embedded chat template (--jinja)" if r.get("chat_template") in ("True", "1", "true") else "raw prompt",
                             ctx=f"n_ctx per slot max_tokens+1024", gen=f"max_tokens {r['max_tokens']}",
                             seed="greedy (temperature 0, top_k 1, seed 0)", logged_revision=r.get("revision", "")))
    # ---- GPQA (llama-server), one row per file x mode x run: the Qwen3.5-9B pair runs and every pinned run
    heads = run_heads(root)
    for f in sorted(glob.glob(str(root / "docs/reports/gpqa_run*.csv"))):
        rid = re.search(r"run(\d+)", f).group(1)
        for r in csv.DictReader(open(f)):
            if not (rid in GPQA_PAIR_RUNS and r["model_id"] == "Qwen/Qwen3.5-9B") and not r.get("revision"):
                continue
            r.setdefault("mode", "think")
            r["date_utc"] = r.get("date_utc") or heads.get(rid, {}).get("date", "")
            rows.append(dict(family="GPQA", model=r["model_id"], repo=r["repo"], file=r["file"], quant=r["quant"],
                             nominal={"Q8_0": "8.5", "Q4_K_M": "4"}.get(r["quant"], ""), bpw="",
                             runtime="llama.cpp llama-server", build=r["llama_build"], runner=r["machine_id"],
                             date=day(r.get("date_utc", "")) or "", run=run_id(r["run_url"]),
                             template=f"GGUF-embedded chat template (--jinja), mode {r['mode']}",
                             ctx=f"n_ctx per slot budget+2048", gen=f"budget {r['budget_tokens']} tokens (thinking incl.)",
                             seed="greedy (temperature 0, top_k 1, seed 0); option shuffle seed 1000+k",
                             logged_revision=r.get("revision", "")))
    # ---- Embeddings (PyTorch FP32 / int8 dynamic / W4 / W8; GGUF converted in-job)
    emb_models = None
    if res:
        emb_models = {x["model"] for k in ("int8", "w4", "w8") for x in res["emb"].get(k, [])} | \
                     {x["model"] for x in res["emb"]["gguf"]}
    for f in sorted(glob.glob(str(root / "bench/results/*.csv"))):
        for r in csv.DictReader(open(f)):
            if r.get("test") != "ndcg10_scifact_subset" or r.get("status") != "ok" or not r.get("value_mean"):
                continue
            if emb_models is not None and r["model_id"] not in emb_models:
                continue
            conv = (r.get("variant_file") or "").startswith("converted:")
            if not conv and not (r.get("backend") or "").startswith("pytorch"):
                continue
            rows.append(dict(family="Embeddings", model=r["model_id"], repo=r.get("variant_repo") or r["model_id"],
                             file=("<weights file in repo>" if not conv else r["variant_file"]),
                             quant=("GGUF:" + r["quant"]) if conv else r["quant"],
                             nominal={"FP32": "32", "INT8-DYNAMIC": "8", "W4-RTN": "4", "W8-RTN": "8"}.get(r["quant"], ""),
                             bpw="", runtime=r["backend"] + "; " + (r.get("backend_version") or ""), build="",
                             runner=r["machine_id"] + " (" + r.get("cpu_model", "") + ")", date=day(r["date_utc"]),
                             run=r["run_id"], template="sentence-transformers prompts (bench/models.yaml)",
                             ctx="max 1,200 characters per document", gen="none (embedding)",
                             seed="deterministic (no sampling)", logged_revision=""))
    # ---- Rerankers (PyTorch FP32 / int8 dynamic)
    rr_models = set(res["rerank"]) if res and res.get("rerank") else None
    for f in sorted((root / "data/measured/quality").glob("rerank_*.csv")):
        for r in csv.DictReader(f.open()):
            if r.get("evidence_level") != "MEASURED":
                continue
            if rr_models is not None and r["source_model"] not in rr_models:
                continue
            ex = json.loads(r["extra"]) if r.get("extra") else {}
            prec = r["settings"].split(";")[-1].strip()
            rows.append(dict(family="Rerankers", model=r["source_model"], repo=r["source_model"],
                             file="<weights file in repo>", quant={"fp32": "FP32", "int8dyn": "INT8-DYNAMIC"}.get(prec, prec),
                             nominal={"fp32": "32", "int8dyn": "8"}.get(prec, ""), bpw="",
                             runtime="PyTorch CrossEncoder (torch version not logged)", build="",
                             runner=ex.get("machine_id", ""), date=day(r.get("as_of")), run=run_id(r["url"]),
                             template="none (cross-encoder)", ctx="max length 512 tokens", gen="none (scoring)",
                             seed="deterministic (no sampling)", logged_revision=""))
    seen, out = set(), []
    for r in rows:      # the MC CSV has one row per task per file; IFEval/GPQA one per file (x mode)
        k = (r["family"], r["model"], r["file"], r["quant"], r["run"], r.get("template", ""))
        if k not in seen:
            seen.add(k)
            out.append(r)
    return out


def queries(root: Path) -> list[dict]:
    """Lookups for tools/hf_pin_recover.py: one per (repo, file spec, run date), plus dataset repos per date."""
    q = {}
    for a in artifacts(root):
        if a.get("logged_revision"):
            continue
        spec = a["file"]
        if spec.startswith("converted:"):
            spec = "<weights file in repo>"            # GGUF converted in-job from the original checkpoint
        if spec.startswith("<") and a.get("reference"):
            spec = f"<quant:{a['quant']}>"
        q[(a["repo"], "model", spec, a["date"])] = dict(repo=a["repo"], repo_type="model", spec=spec, date=a["date"])
        for repo, kind in DATASETS.get(a["family"], ("", []))[1]:
            q[(repo, kind, "", a["date"])] = dict(repo=repo, repo_type=kind, spec="", date=a["date"])
    for a in artifacts(root):     # also hash the files of pinned runs (pinned revision, file sha at that revision)
        if a.get("logged_revision"):
            q[(a["repo"], "model", a["file"], "@" + a["logged_revision"])] = dict(
                repo=a["repo"], repo_type="model", spec=a["file"], date="", revision=a["logged_revision"])
    return list(q.values())


# --------------------------------------------------------------------------------------------- table
def load_recovery(root: Path) -> dict:
    rec = {}
    for f in sorted(glob.glob(str(root / "docs/reports/hf_pin_run*.csv"))):
        for r in csv.DictReader(open(f)):
            key = (r["repo"], r["repo_type"], r["spec"], r["date"] or "@" + r.get("revision_in", ""))
            rec[key] = r
    return rec


def build(root: Path, res: dict, out: Path, S) -> dict:
    arts = artifacts(root, res)
    rec = load_recovery(root)
    heads = run_heads(root)
    # harness version: commit of the harness checkout, anonymised as H1, H2 ... in date order
    hv = sorted({(heads.get(a["run"], {}).get("date", ""), heads.get(a["run"], {}).get("sha", "")) for a in arts
                 if heads.get(a["run"], {}).get("sha")})
    hid = {sha: f"H{i + 1} ({d[:10]})" for i, (d, sha) in enumerate(hv)}
    gdm = {}
    for f in sorted(glob.glob(str(root / "docs/reports/gguf_meta_run*.csv"))):
        for r in csv.DictReader(open(f)):
            gdm[(r["repo"], r["file"])] = r
    table = []
    for a in arts:
        spec = a["file"]
        if spec.startswith("converted:"):
            spec = "<weights file in repo>"
        if spec.startswith("<") and a.get("reference"):
            spec = f"<quant:{a['quant']}>"
        if a.get("logged_revision"):
            r = rec.get((a["repo"], "model", a["file"], "@" + a["logged_revision"]), {})
            rev, status = a["logged_revision"], "pinned"
            fsha, fname = r.get("sha256", ""), a["file"]
            unchanged = r.get("unchanged_since", "")
        else:
            r = rec.get((a["repo"], "model", spec, a["date"]), {})
            rev = r.get("revision", "")
            status = "recovered" if rev and r.get("status") == "ok" else "not recorded"
            fsha, fname = r.get("sha256", ""), (r.get("file") or a["file"])
            unchanged = r.get("unchanged_since", "")
        ds_desc, ds_repos = DATASETS.get(a["family"], ("", []))
        ds_revs = []
        for repo, kind in ds_repos:
            d = rec.get((repo, kind, "", a["date"]), {})
            ds_revs.append(f"{repo.split('/')[-1]}@{d['revision'][:10]}" if d.get("revision") else f"{repo.split('/')[-1]}@?")
        h = heads.get(a["run"], {})
        table.append({
            "family": a["family"], "model": a["model"], "repo": a["repo"], "revision": rev, "revision_status": status,
            "file": fname, "file_sha256": fsha, "file_unchanged_since_run": unchanged,
            "quant": a["quant"], "nominal_bits": a.get("nominal", ""), "disk_bpw": a.get("bpw", ""),
            "imatrix": (gdm.get((a["repo"], a["file"]), {}).get("has_imatrix", "")),
            "runtime": a["runtime"], "build": a["build"], "runner": a["runner"],
            "harness": hid.get(h.get("sha", ""), "not recorded"),
            "template": a["template"], "dataset": ds_desc,
            "dataset_revision": "; ".join(ds_revs) if ds_revs else "unversioned archive",
            "dataset_revision_status": ("recovered" if ds_revs and all("@?" not in x for x in ds_revs)
                                        else "not recorded"),
            "context_limit": a["ctx"], "generation_limit": a["gen"], "seed": a["seed"],
            "date": a["date"], "run": f"run {a['run']}" if a["run"] else "",
            "note": (r.get("status", "") if status == "not recorded" else ""),
        })
        if status == "not recorded" and a["family"] == "MC" and a["model"] in REF_FALLBACK:
            table[-1]["note"] = ("reference file not in this repository: downloaded from one of "
                                 + " / ".join(REF_FALLBACK[a["model"]]) + "; which one was not logged")
    # write CSV (no URLs anywhere)
    cols = list(table[0].keys())
    with (out / "acl_rq2_pin.csv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(table)
    assert not any("github.com" in str(v) for t in table for v in t.values())
    # keys
    c = Counter(t["revision_status"] for t in table)
    S("acl.rq2.pin.n", len(table))
    S("acl.rq2.pin.pinned", c.get("pinned", 0))
    S("acl.rq2.pin.recovered", c.get("recovered", 0))
    S("acl.rq2.pin.unrecorded", c.get("not recorded", 0))
    S("acl.rq2.pin.sha", sum(1 for t in table if t["file_sha256"]))
    S("acl.rq2.pin.unchanged", sum(1 for t in table if t["file_unchanged_since_run"] == "yes"))
    S("acl.rq2.pin.runs", len({t["run"] for t in table if t["run"]}))
    S("acl.rq2.pin.harness", sum(1 for t in table if t["harness"] != "not recorded"))
    S("acl.rq2.pin.dsrecovered", sum(1 for t in table if t["dataset_revision_status"] == "recovered"))
    # compact appendix table: counts per run family
    fam = defaultdict(list)
    for t in table:
        fam[t["family"]].append(t)
    lines = [r"\begin{tabular}{@{}lrrrrrrr@{}}", r"\toprule",
             r"Family & Rows & Runs & Pinned & Recov. & Not rec. & SHA-256 & Unchanged \\", r"\midrule"]
    for f_ in ("MC", "IFEval", "GPQA", "Embeddings", "Rerankers"):
        g = fam.get(f_, [])
        if not g:
            continue
        cc = Counter(t["revision_status"] for t in g)
        lines.append(f"{f_} & {len(g)} & {len({t['run'] for t in g})} & {cc.get('pinned', 0)} & {cc.get('recovered', 0)} & "
                     f"{cc.get('not recorded', 0)} & {sum(1 for t in g if t['file_sha256'])} & "
                     f"{sum(1 for t in g if t['file_unchanged_since_run'] == 'yes')} \\\\")
        S(f"acl.rq2.pin.{f_.lower()}.n", len(g))
        S(f"acl.rq2.pin.{f_.lower()}.pinned", cc.get("pinned", 0))
        S(f"acl.rq2.pin.{f_.lower()}.recovered", cc.get("recovered", 0))
        S(f"acl.rq2.pin.{f_.lower()}.unrecorded", cc.get("not recorded", 0))
    lines += [r"\midrule", f"All & {len(table)} & {len({t['run'] for t in table if t['run']})} & {c.get('pinned', 0)} & "
              f"{c.get('recovered', 0)} & {c.get('not recorded', 0)} & {sum(1 for t in table if t['file_sha256'])} & "
              f"{sum(1 for t in table if t['file_unchanged_since_run'] == 'yes')} \\\\", r"\bottomrule", r"\end{tabular}"]
    (out / "tab_acl_rq2_pin.tex").write_text("\n".join(lines) + "\n")
    return {"rows": table, "counts": dict(c)}
