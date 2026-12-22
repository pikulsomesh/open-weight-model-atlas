"""Leaderboard adapters -> raw/benchmarks.parquet in one long format.

Columns: source, source_model, match_hint, metric, value, unit, higher_is_better,
settings, as_of, url, evidence_level, extra (JSON), license_hint.

Adapters are listed in config/sources.yaml (`adapter:`). Each one only reads public,
no-key endpoints. Sources whose terms are not verified are still read. build.py stores
the score of each listed model with its link; downloads and releases leave it empty
(tools/redistribution.py).

Model names are NOT resolved here; match_models.py maps source_model -> HF id.
"""
from __future__ import annotations

import argparse
import io
import json
import re
import zipfile
from collections import defaultdict

import pandas as pd
import requests

from pipeline._env import get_key
from pipeline.common import RAW, Http, load_config, log, raw_ingest_date, today

HF = "https://huggingface.co"
COLS = ["source", "source_model", "match_hint", "metric", "value", "unit", "higher_is_better",
        "settings", "as_of", "url", "evidence_level", "extra", "license_hint"]


def row(**kw) -> dict:
    out = {c: kw.get(c) for c in COLS}
    out["evidence_level"] = kw.get("evidence_level", "PUBLISHED")
    out["extra"] = json.dumps(kw.get("extra") or {})
    return out


def read_parquet(http: Http, url: str, columns: list[str] | None = None) -> pd.DataFrame | None:
    body = http.get(url, max_age_s=20 * 3600)
    if body is None:
        log(f"benchmarks: could not fetch {url}")
        return None
    return pd.read_parquet(io.BytesIO(body), columns=columns)


# ------------------------------------------------------------------ LMArena
def adapter_lmarena(http: Http, src: dict) -> list[dict]:
    out = []
    for feed in src["feeds"]:
        # The dataset's own file first: the Hub's converted copy answers 400 while it is being rebuilt
        # after an update (seen 2026-12-22), which would drop every arena score.
        df = read_parquet(http, f"{src['url']}/resolve/main/{feed['config']}/latest-00000-of-00001.parquet")
        if df is None:
            df = read_parquet(http, f"{HF}/api/datasets/lmarena-ai/leaderboard-dataset/parquet/{feed['config']}/latest/0.parquet")
        if df is None:
            continue
        df = df[df["category"] == "overall"]
        lic = df["license"].fillna("").str.strip()
        df = df[~lic.str.lower().isin(["proprietary", ""])]
        rating_col = "rating" if "rating" in df.columns else "score"
        lo = "rating_lower" if "rating_lower" in df.columns else "score_ci_lower"
        hi = "rating_upper" if "rating_upper" in df.columns else "score_ci_upper"
        for _, r in df.iterrows():
            canon = src["canonical_settings"][feed["metric"]]
            out.append(row(
                source=src["id"], source_model=r["model_name"], metric=feed["metric"],
                value=float(r[rating_col]), unit="elo", higher_is_better=True,
                settings=f"{canon}; 95% CI [{r[lo]:.1f}, {r[hi]:.1f}]; votes {int(r.get('vote_count') or 0)}",
                as_of=str(r["leaderboard_publish_date"])[:10],
                url=f"https://lmarena.ai/leaderboard/{feed['config'].replace('_', '-')}",
                license_hint=r["license"],
                extra={"organization": r.get("organization"), "ci": [r[lo], r[hi]]}))
        log(f"benchmarks: lmarena/{feed['config']}: {sum(1 for o in out if o['metric'] == feed['metric'])} open-license rows")
    return out


# ------------------------------------------------------------------ Open LLM Leaderboard v2
def adapter_open_llm_leaderboard(http: Http, src: dict) -> list[dict]:
    url = f"{HF}/api/datasets/open-llm-leaderboard/contents/parquet/default/train/0.parquet"
    df = read_parquet(http, url)
    if df is None:
        return []
    df = df[(~df["Flagged"].fillna(False)) & (df["Available on the hub"].fillna(True))]
    pref = {"bfloat16": 0, "float16": 1}
    df = df.assign(_p=df["Precision"].map(lambda p: pref.get(str(p), 9)))
    df = df[df["_p"] < 9].sort_values("_p").drop_duplicates("fullname")
    out = []
    for feed in src["feeds"]:
        canon = src["canonical_settings"][feed["metric"]]
        for _, r in df.iterrows():
            v = r.get(feed["column"])
            if pd.isna(v):
                continue
            out.append(row(
                source=src["id"], source_model=r["fullname"], match_hint=r["fullname"],
                metric=feed["metric"], value=float(v), unit="fraction", higher_is_better=True,
                settings=f"{canon}; precision {r['Precision']}; chat template {'on' if r.get('Chat Template') else 'off'}",
                as_of=str(r.get("Submission Date") or "")[:10] or None,
                url=f"https://huggingface.co/datasets/open-llm-leaderboard/{r['fullname'].replace('/', '__')}-details",
                license_hint=r.get("Hub License"),
                extra={"type": r.get("Type"), "params_b": r.get("#Params (B)"),
                       "official": bool(r.get("Official Providers"))}))
    log(f"benchmarks: open_llm_leaderboard: {len(out)} rows")
    return out


# ------------------------------------------------------------------ Epoch AI
def adapter_epoch(http: Http, src: dict) -> list[dict]:
    body = http.get(src["data_url"])
    if body is None:
        return []
    z = zipfile.ZipFile(io.BytesIO(body))
    meta = pd.read_csv(io.BytesIO(z.read("model_metadata.csv")))
    meta = meta.dropna(subset=["model_version"])
    acc = meta.set_index("model_version")["accessibility"].to_dict()
    group = meta.set_index("model_version")["model_group"].to_dict()
    out = []
    for feed in src["feeds"]:
        df = pd.read_csv(io.BytesIO(z.read(feed["file"])))
        score_col = "Best score (across scorers)" if "Best score (across scorers)" in df.columns else "mean_score"
        best: dict[str, dict] = {}
        for _, r in df.iterrows():
            ver = r["Model version"]
            a = str(acc.get(ver) or "")
            if not a.lower().startswith("open weights"):
                continue
            g = group.get(ver) or re.sub(r"_(low|medium|high|xhigh|max|minimal)$", "", ver)
            v = r[score_col]
            if pd.isna(v):
                continue
            if g not in best or v > best[g]["value"]:
                best[g] = {"value": float(v), "version": ver, "date": r.get("Started at"),
                           "release": r.get("Release date"), "stderr": r.get("stderr"),
                           "access": a, "org": r.get("Organization")}
        canon = src["canonical_settings"][feed["metric"]]
        for g, b in best.items():
            se = f"; stderr {b['stderr']:.3f}" if pd.notna(b["stderr"]) else ""
            out.append(row(
                source=src["id"], source_model=g, match_hint=b["version"], metric=feed["metric"],
                value=b["value"], unit="fraction", higher_is_better=True,
                settings=f"{canon}; model_version {b['version']}{se}",
                as_of=str(b["date"] or today())[:10], url="https://epoch.ai/benchmarks",
                license_hint=b["access"], extra={"organization": b["org"], "release": b["release"]}))
    log(f"benchmarks: epoch: {len(out)} open-weight rows")
    return out


# ------------------------------------------------------------------ MTEB
def adapter_mteb(http: Http, src: dict) -> list[dict]:
    feed = src["feeds"][0]
    tasks = {t: sub for t, sub in src["pinned_tasks"]}
    frames = []
    # The shard count changes when the dataset is re-uploaded (5 -> 4 on 2026-12-17, which silently
    # dropped every MTEB score), so list data/ instead of hard-coding the file names.
    listing = http.get_json(f"{HF}/api/datasets/mteb/results/tree/main/data", max_age_s=6 * 3600) or []
    shards = sorted(e["path"] for e in listing if isinstance(e, dict)
                    and str(e.get("path", "")).endswith(".parquet") and "/train-" in str(e.get("path", "")))
    if not shards:
        log("benchmarks: mteb: could not list data/ shards of mteb/results")
    for path in shards:
        url = f"{HF}/datasets/mteb/results/resolve/main/{path}"
        body = http.get(url, max_age_s=6 * 24 * 3600, timeout=300)
        if body is None:
            log(f"benchmarks: mteb: failed to fetch {path}")
            continue
        df = pd.read_parquet(io.BytesIO(body), columns=[
            "model_name", "model_revision", "task_name", "split", "language", "subset", "score",
            "experiments", "is_public"])
        df = df[df["task_name"].isin(tasks) & (df["split"] == "test")]
        frames.append(df)
    if not frames:
        return []
    df = pd.concat(frames, ignore_index=True)

    def keep(r) -> bool:
        exp = r["experiments"]
        if isinstance(exp, dict) and exp.get("use_image_modality"):
            return False
        want = tasks[r["task_name"]]
        if want:
            return r["subset"] == want
        langs = list(r["language"]) if r["language"] is not None else []
        return bool(langs) and all(str(x).startswith("eng") for x in langs)

    df = df[df.apply(keep, axis=1)]
    df["model_revision"] = df["model_revision"].fillna("no_revision_available").astype(str)
    per_task = df.groupby(["model_name", "model_revision", "task_name"])["score"].mean().reset_index()
    out = []
    canon = src["canonical_settings"][feed["metric"]]
    n_tasks = len(tasks)
    n_joined = 0
    for model, g in per_task.groupby("model_name"):
        if g["task_name"].nunique() < n_tasks:
            continue
        j = join_mteb_revisions(g)
        by_rev = j.groupby("model_revision").size().sort_values(ascending=False)
        n_joined += len(by_rev) > 1
        revs = f"revision {by_rev.index[0]}" if len(by_rev) == 1 else \
            "revisions joined per task: " + ", ".join(f"{r} ({n})" for r, n in by_rev.items())
        val = float(j["score"].mean())
        out.append(row(
            source=src["id"], source_model=model, match_hint=model, metric=feed["metric"],
            value=val, unit="fraction" if val <= 1 else "percent", higher_is_better=True,
            settings=f"{canon}; {revs}", as_of=today(),
            url=f"https://huggingface.co/spaces/mteb/leaderboard?benchmark_name=MTEB%28eng%2C+v2%29",
            extra={"revision": by_rev.index[0], "tasks_by_revision": {str(r): int(n) for r, n in by_rev.items()}}))
    log(f"benchmarks: mteb: {len(out)} models with all {n_tasks} MTEB(eng, v2) tasks; "
        f"{n_joined} of them only after joining revisions")
    return out


def join_mteb_revisions(g: pd.DataFrame) -> pd.DataFrame:
    """One row per task for one model, taking each task from a single revision, as the MTEB leaderboard
    does (mteb BenchmarkResults.join_revisions). The leaderboard prefers the model's registered main revision,
    which the results dataset does not name, so the revision holding the most tasks stands in for it; then an
    explicit revision wins over "no_revision_available" / "external"; then the last revision id, for a stable order.
    When one revision has every task, all tasks come from it."""
    size = g.groupby("model_revision")["task_name"].nunique()
    k = g.assign(_n=-g["model_revision"].map(size),
                 _x=g["model_revision"].isin(["no_revision_available", "external"]))
    return k.sort_values(["task_name", "_n", "_x", "model_revision"], ascending=[True, True, True, False]).drop_duplicates("task_name")[
        ["model_revision", "task_name", "score"]]


# ------------------------------------------------------------------ OpenVLM
def adapter_openvlm(http: Http, src: dict) -> list[dict]:
    j = http.get_json(src["data_url"])
    if not j:
        return []
    t = j.get("time", "")
    as_of = f"{t[:4]}-{t[4:6]}-{t[6:8]}" if len(t) >= 8 else today()
    out = []
    for name, res in j.get("results", {}).items():
        meta = res.get("META", {})
        if str(meta.get("OpenSource", "")).lower() != "yes":
            continue
        method = meta.get("Method") or [name, None]
        link = method[1] if len(method) > 1 else None
        for feed in src["feeds"]:
            b = res.get(feed["benchmark"]) or {}
            v = b.get(feed["field"])
            if v is None and feed["field"] != "Overall":
                v = b.get("Overall")
            if not isinstance(v, (int, float)):
                continue
            out.append(row(
                source=src["id"], source_model=method[0] or name, match_hint=link,
                metric=feed["metric"], value=float(v),
                unit="points_0_1000" if feed["metric"] == "ocrbench" else "percent",
                higher_is_better=True, settings=src["canonical_settings"][feed["metric"]],
                as_of=as_of, url=src["url"],
                extra={"parameters": meta.get("Parameters"), "org": meta.get("Org")}))
    log(f"benchmarks: openvlm: {len(out)} rows")
    try:
        out += compassrank_rows(src, {_norm_name(r["source_model"]) for r in out})
    except (requests.RequestException, KeyError, ValueError, StopIteration) as e:
        print(f"::warning::openvlm: the newer table on OpenCompass's own site could not be read ({e.__class__.__name__}: {e})", flush=True)
    return out


def _norm_name(x: str) -> str:
    return re.sub(r"[^a-z0-9.]", "", str(x).lower())


def compassrank_rows(src: dict, have: set[str]) -> list[dict]:
    """Models that OpenCompass added after it stopped updating OpenVLM.json. Its own site has a dated table of
    the same VLMEvalKit runs. On 2026-12-22 the 87 models in both tables had the same value on all three tests,
    so its rows count as the same source; only models that OpenVLM.json does not list are taken."""
    new = src["newer_table"]
    r = requests.post(new["index_url"], json=new["index_body"], timeout=60)
    r.raise_for_status()
    latest = max(r.json()["data"], key=lambda m: m["updateTime"])
    r = requests.get(new["files_url"] + latest["fileName"], timeout=60)
    r.raise_for_status()
    out = []
    for m in r.json()["Main"]:
        name, link = (m["Method"] + [None])[:2]
        if str(m.get("OpenSource", "")).lower() != "yes" or _norm_name(name) in have:
            continue
        for feed in src["feeds"]:
            v = m.get(feed["benchmark"])
            if isinstance(v, (int, float)):
                out.append(row(
                    source=src["id"], source_model=name, match_hint=link, metric=feed["metric"], value=float(v),
                    unit="points_0_1000" if feed["metric"] == "ocrbench" else "percent", higher_is_better=True,
                    settings=src["canonical_settings"][feed["metric"]], as_of=latest["updateTime"], url=new["url"],
                    extra={"parameters": m.get("Parameters"), "org": m.get("Org")}))
    log(f"benchmarks: openvlm: {len(out)} rows from OpenCompass's table of {latest['updateTime']}")
    return out


# ------------------------------------------------------------------ LiveCodeBench
def adapter_livecodebench(http: Http, src: dict) -> list[dict]:
    j = http.get_json(src["data_url"])
    if not j:
        return []
    start = pd.Timestamp(src["window_start"]).value // 10**6
    perf = pd.DataFrame(j["performances"])
    perf = perf[perf["date"] >= start]
    window = set(perf["question_id"])
    links = {m["model_repr"]: m.get("link") for m in j.get("models", [])}
    out = []
    for model, g in perf.groupby("model"):
        if set(g["question_id"]) != window:
            continue
        out.append(row(
            source=src["id"], source_model=model, match_hint=links.get(model),
            metric="livecodebench", value=float(g["pass@1"].mean()) / 100.0, unit="fraction",
            higher_is_better=True,
            settings=f"{src['canonical_settings']['livecodebench']}; {len(window)} problems",
            as_of=today(), url=src["url"]))
    log(f"benchmarks: livecodebench: {len(out)} models cover the {len(window)}-problem window")
    return out


# ------------------------------------------------------------------ model-index (self-reported)
MODEL_INDEX_MAP = [  # (regex on dataset name/type, metric id)
    (r"gpqa.*diamond", "gpqa_diamond"),
    (r"\baime\b", "aime"),
    (r"livecodebench", "livecodebench"),
    (r"swe-?bench.*verified", "swebench_verified"),
    (r"\bifeval\b", "ifeval"),
    (r"\bmmmu\b", "mmmu_val"),
    (r"mathvista", "mathvista"),
    (r"ocrbench", "ocrbench"),
    (r"docvqa", "docvqa_anls"),
    (r"\bruler\b", "ruler_128k"),
    (r"longbench.?v2", "longbench_v2"),
]


# Metrics the leaderboards report as fractions; model cards give the same scores in percent.
FRACTION_METRICS = {"ifeval", "gpqa_diamond", "livecodebench", "swebench_verified", "aime"}


def card_score(metric: str, v: float) -> tuple[float, str]:
    """A model card's score on the scale the other sources use for that metric."""
    if metric == "ocrbench":
        return v, "points_0_1000"
    if metric in FRACTION_METRICS:
        return (v / 100 if v > 1 else v), "fraction"
    return v, "percent" if v > 1 else "fraction"


def adapter_model_index(http: Http, src: dict) -> list[dict]:
    p = RAW / "models.parquet"
    if not p.exists():
        log("benchmarks: model_index needs raw/models.parquet (run ingest_hf first)")
        return []
    mdf = pd.read_parquet(p)
    out = []
    for _, m in mdf[mdf["model_index"].notna()].iterrows():
        try:
            idx = json.loads(m["model_index"]) or []
        except (TypeError, json.JSONDecodeError):
            continue
        for entry in idx if isinstance(idx, list) else []:
            for res in entry.get("results", []) or []:
                ds = res.get("dataset") or {}
                key = f"{ds.get('name', '')} {ds.get('type', '')}".lower()
                if key.strip().startswith("mteb"):
                    continue
                metric = next((mid for rx, mid in MODEL_INDEX_MAP if re.search(rx, key)), None)
                if not metric:
                    continue
                for mt in res.get("metrics", []) or []:
                    v = mt.get("value")
                    if not isinstance(v, (int, float)):
                        continue
                    value, unit = card_score(metric, float(v))
                    out.append(row(
                        source=src["id"], source_model=m["model_id"], match_hint=m["model_id"],
                        metric=metric, value=value, unit=unit,
                        higher_is_better=True,
                        settings=f"self-reported (model card): {ds.get('name')} / {mt.get('type')}",
                        as_of=m["last_modified"], url=f"https://huggingface.co/{m['model_id']}"))
                    break
    log(f"benchmarks: model_index: {len(out)} self-reported rows")
    return out


# ------------------------------------------------------------------ timm ImageNet
def adapter_timm_imagenet(http: Http, src: dict) -> list[dict]:
    body = http.get(src["data_url"])
    if body is None:
        return []
    df = pd.read_csv(io.BytesIO(body))
    out = []
    canon = src["canonical_settings"]["imagenet_top1"]
    for _, r in df.iterrows():
        out.append(row(
            source=src["id"], source_model=r["model"], match_hint=f"timm/{r['model']}",
            metric="imagenet_top1", value=float(r["top1"]) / 100.0, unit="fraction",
            higher_is_better=True, settings=f"{canon}; img_size {r['img_size']}",
            as_of=today(), url=src["url"]))
    log(f"benchmarks: timm_imagenet: {len(out)} rows")
    return out


def adapter_atlas_measured(http: Http, src: dict) -> list[dict]:
    """The project's own GitHub-runner evaluations: every CSV under src['path'] in the long
    benchmark format (COLS). Rows must be MEASURED and keyed by HF repo id (match_hint)."""
    from pipeline.common import ROOT
    base = ROOT / src["path"]
    out = []
    # runs that did not test the model they name (reason per row in the curated file)
    excl = {(r["model_id"], r["metric"]) for _, r in
            pd.read_csv(ROOT / "curated" / "measurement_exclusions.csv", dtype=str).iterrows()}
    for f in sorted(base.rglob("*.csv")) if base.exists() else []:
        df = pd.read_csv(f, dtype=str, keep_default_na=False)
        missing = [c for c in ("source_model", "match_hint", "metric", "value", "settings") if c not in df.columns]
        if missing:
            log(f"benchmarks: atlas_measured: {f.name} lacks {missing}; skipped")
            continue
        for _, r in df.iterrows():
            if r.get("evidence_level", "MEASURED") != "MEASURED" or not r["value"]:
                continue
            if (r["source_model"], r["metric"]) in excl:
                continue
            extra = r.get("extra") or "{}"
            out.append(row(
                source=src["id"], source_model=r["source_model"], match_hint=r["match_hint"] or r["source_model"],
                metric=r["metric"], value=float(r["value"]), unit=r.get("unit") or None,
                higher_is_better=str(r.get("higher_is_better", "")).lower() in ("true", "1"),
                settings=r["settings"], as_of=r.get("as_of") or today(), url=r.get("url") or src["url"],
                evidence_level="MEASURED", extra=json.loads(extra) if extra.startswith("{") else {"note": extra}))
    log(f"benchmarks: atlas_measured: {len(out)} rows")
    return out


# ------------------------------------------------------------------ VBench (text-to-video, image-to-video)
VB_LINK = re.compile(r"^\s*\[(.*?)\]\((.*?)\)\s*$")


def _vb_num(v) -> float | None:
    """Leaderboard cells are fractions or percent strings ("96.45%"); return a 0-1 fraction."""
    if v is None or (isinstance(v, float) and pd.isna(v)):
        return None
    s = str(v).strip()
    if not s or s.lower() in ("nan", "-", "none"):
        return None
    pct = s.endswith("%")
    try:
        x = float(s.rstrip("%"))
    except ValueError:
        return None
    return x / 100.0 if pct or x > 1.0 else x


def vbench_total(dims: dict[str, float], cfg: dict) -> tuple[float, float, float] | None:
    """The leaderboard's own score (Space app.py / constants.py): min-max normalize each dimension
    with the published Min/Max, weight it, average inside each group, then blend the two groups."""
    norm = cfg["normalize"]
    w = cfg["dim_weight"]
    def group(names: list[str]) -> float | None:
        if any(dims.get(n) is None for n in names):
            return None
        s = sum((dims[n] - norm[n][0]) / (norm[n][1] - norm[n][0]) * w[n] for n in names)
        return s / sum(w[n] for n in names)
    a, b = group(cfg["group_a"]), group(cfg["group_b"])
    if a is None or b is None:
        return None
    wa, wb = cfg["group_weights"]
    return (a * wa + b * wb) / (wa + wb), a, b


def _vb_tables(http: Http, src: dict) -> list[dict]:
    """The leaderboard's dataframes as the public Space serves them (Gradio /config: the initial
    value of every table component). The submissions dataset behind them is private (401)."""
    j = http.get_json(src["data_url"], max_age_s=20 * 3600)
    out = []
    for c in (j or {}).get("components", []):
        if c.get("type") == "dataframe":
            v = (c.get("props") or {}).get("value") or {}
            if v.get("headers") and v.get("data"):
                out.append(v)
    return out


def adapter_vbench(http: Http, src: dict) -> list[dict]:
    tables = _vb_tables(http, src)
    if not tables:
        log(f"benchmarks: vbench: no tables at {src['data_url']}")
        return []
    out = []
    for feed in src["feeds"]:
        cfg = src["formula"][feed["metric"]]
        need = {h.lower() for h in feed["headers"]} | {n.lower() for n in cfg["group_a"] + cfg["group_b"]}
        cands = [tb for tb in tables if need <= {h.strip().lower() for h in tb["headers"]}]
        if not cands:
            log(f"benchmarks: vbench/{feed['metric']}: no table with headers {sorted(need)}")
            continue
        tb = max(cands, key=lambda tb: len(tb["data"]))   # the main tab holds every submission
        hdr = [h.strip().lower() for h in tb["headers"]]
        n0, n_off = len(out), 0
        for cells in tb["data"]:
            r = dict(zip(hdr, cells))
            raw = str(r.get("model name (clickable)") or r.get("model name") or "")
            mm = VB_LINK.match(raw)
            name, link = (mm.group(1).strip(), mm.group(2).strip()) if mm else (raw.strip(), None)
            acc = str(r.get("accessibility") or "")
            am = VB_LINK.match(acc)
            acc_label, acc_link = (am.group(1).strip(), am.group(2).strip()) if am else (acc.strip(), None)
            dims = {n: _vb_num(r.get(n.lower())) for n in cfg["group_a"] + cfg["group_b"]}
            shown = _vb_num(r.get("total score"))
            tot = vbench_total(dims, cfg)
            if shown is None and tot is None:
                continue
            if shown is not None and tot is not None and abs(shown - tot[0]) > 0.0015:
                n_off += 1
            hint = next((u for u in (link, acc_link) if u and "huggingface.co/" in u), link or acc_link)
            out.append(row(
                source=src["id"], source_model=name, match_hint=hint, metric=feed["metric"],
                value=round((shown if shown is not None else tot[0]) * 100, 2), unit="percent",
                higher_is_better=True, settings=src["canonical_settings"][feed["metric"]],
                as_of=str(r.get("date") or today())[:10], url=src["url"],
                extra={"sampled_by": r.get("sampled by"), "evaluated_by": r.get("evaluated by"),
                       "accessibility": acc_label or None, "certification": (r.get("certification") or "").strip() or None,
                       "recomputed_total": round(tot[0] * 100, 2) if tot else None,
                       cfg["group_names"][0]: round(tot[1] * 100, 2) if tot else None,
                       cfg["group_names"][1]: round(tot[2] * 100, 2) if tot else None}))
        log(f"benchmarks: vbench/{feed['metric']}: {len(out) - n0} rows from a {len(tb['data'])}-row table; "
            f"{n_off} rows where the shown total differs from the recomputed one by > 0.15 points")
    return out


# ------------------------------------------------------------------ leaderboard pages (v1 gap sub-areas)
# These leaderboards publish no HF ids (or old ones), so each source carries an `aliases`
# map in sources.yaml: leaderboard name (or linked repo id) -> inventory repo id, checked by
# hand. With `matching: hf_id`, rows without an alias stay unmatched instead of being
# name-matched, so a "Moshi" row can never land on an unrelated repo.
TAG = re.compile(r"<[^>]+>")


def _hint(src: dict, name: str, link: str | None = None) -> str | None:
    al = {str(k).lower(): v for k, v in (src.get("aliases") or {}).items()}
    for k in (name, link):
        if k and str(k).lower() in al:
            return al[str(k).lower()]
    return link


def _cell(s: str) -> str:
    import html as _html
    return " ".join(_html.unescape(TAG.sub(" ", s)).split())


def _num(s) -> float | None:
    m = re.search(r"-?\d+(?:\.\d+)?", str(s or "").replace("<ins>", "").replace("</ins>", ""))
    return float(m.group(0)) if m else None


def _name_link(cell: str) -> tuple[str, str | None]:
    """Display name (text before the org/emoji sub-elements) and the first href of a cell."""
    href = re.search(r'href="([^"]+)"', cell)
    inner = re.search(r"<a[^>]*>(.*?)</a>", cell, re.S)
    body = inner.group(1) if inner else cell
    head = re.split(r"<(?:p|span|br|div)\b", body, maxsplit=1)[0]
    name = _cell(head) or _cell(body)
    return name.replace("\U0001f9e0", "").strip(), (href.group(1) if href else None)


def html_rows(text: str) -> list[list[str]]:
    """Cells of every <tr> as plain text (the leaderboards below are static HTML tables)."""
    out = []
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", text, re.S | re.I):
        out.append([c for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", tr, re.S | re.I)])
    return out


def adapter_ruler(http: Http, src: dict) -> list[dict]:
    """RULER README table: one row per model, columns ... 4K 8K 16K 32K 64K 128K Avg.
    A trailing * on the name marks results the model's authors reported (README notes)."""
    body = http.get(src["data_url"])
    if body is None:
        return []
    out = []
    for line in body.decode("utf-8", "replace").splitlines():
        m = re.search(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", line)
        if not m:
            continue
        cells = [c.strip() for c in line.split("|")]
        mi = next((i for i, c in enumerate(cells) if m.group(0) in c), None)
        if mi is None or len(cells) <= mi + 8:
            continue
        v = _num(cells[mi + 8])  # claimed, effective, 4K..64K, 128K
        if v is None:
            continue
        name = m.group(1).strip()
        author = name.endswith("*")
        name = name.rstrip("*").strip()
        size = re.search(r"\)\s*\(([^()]*B[^()]*)\)", cells[mi])
        hf = HF_LINK_RX.search(m.group(2))
        link = hf.group(1) if hf else None
        label = f"{name} ({size.group(1)})" if size else name
        out.append(row(
            source=src["id"], source_model=label, match_hint=_hint(src, label, link),
            metric="ruler_128k", value=v / 100.0, unit="fraction", higher_is_better=True,
            settings=src["canonical_settings"]["ruler_128k"]
            + ("; reported by the model's authors (README note)" if author else ""),
            as_of=today(), url=src["url"], extra={"claimed_length": cells[mi + 1], "link": m.group(2)}))
    log(f"benchmarks: ruler: {len(out)} rows with a 128K score")
    return out


def adapter_longbench_v2(http: Http, src: dict) -> list[dict]:
    """LongBench v2 leaderboard (static HTML). Overall accuracy is given without and with
    CoT; reasoning models only report the CoT run. The best available run is used and named
    in `settings`, as the Epoch adapter does for reasoning-effort levels."""
    body = http.get(src["data_url"])
    if body is None:
        return []
    out = []
    for cells in html_rows(body.decode("utf-8", "replace")):
        txt = [_cell(c) for c in cells]
        if len(txt) < 8 or not txt[0].strip().isdigit() and txt[0].strip() != "":
            continue
        # columns: rank, model (+org), params, context, date, overall w/o CoT, overall w/ CoT, ...
        name, href = _name_link(cells[1])
        hf = HF_LINK_RX.search(href or "")
        no_cot, cot = _num(txt[5]) if txt[5] not in ("-", "–") else None, _num(txt[6]) if txt[6] not in ("-", "–") else None
        if name in ("Human", "Random") or (no_cot is None and cot is None):
            continue
        v, mode = max(((no_cot, "without CoT"), (cot, "with CoT")), key=lambda t: -1 if t[0] is None else t[0])
        out.append(row(
            source=src["id"], source_model=f"{name} ({txt[4]})", match_hint=_hint(src, f"{name} ({txt[4]})", hf.group(1) if hf else None),
            metric="longbench_v2", value=v / 100.0, unit="fraction", higher_is_better=True,
            settings=f"{src['canonical_settings']['longbench_v2']}; {mode}",
            as_of=today(), url=src["url"], extra={"params": txt[2], "context": txt[3], "date": txt[4],
                                                  "no_cot": no_cot, "cot": cot}))
    log(f"benchmarks: longbench_v2: {len(out)} rows")
    return out


def adapter_videomme(http: Http, src: dict) -> list[dict]:
    """Video-MME leaderboard (static HTML): overall accuracy without subtitles."""
    body = http.get(src["data_url"])
    if body is None:
        return []
    out = []
    for cells in html_rows(body.decode("utf-8", "replace")):
        txt = [_cell(c) for c in cells]
        if len(txt) < 7 or _num(txt[5]) is None:
            continue
        # model cell = "<name> <org>" -> take the first line of the cell
        name, href = _name_link(cells[1])
        hf = HF_LINK_RX.search(href or "")
        label = f"{name} ({txt[2]})"
        out.append(row(
            source=src["id"], source_model=label, match_hint=_hint(src, label, hf.group(1) if hf else None),
            metric="videomme", value=_num(txt[5]) / 100.0, unit="fraction", higher_is_better=True,
            settings=f"{src['canonical_settings']['videomme']}; frames {txt[3]}",
            as_of=today(), url=src["url"], extra={"llm_params": txt[2], "frames": txt[3], "date": txt[4]}))
    log(f"benchmarks: videomme: {len(out)} rows")
    return out


def _json_board(http: Http, src: dict) -> list[dict]:
    j = http.get_json(src["data_url"])
    return (j or {}).get("leaderboardData") or []


def adapter_mmau(http: Http, src: dict) -> list[dict]:
    """MMAU v1.5 leaderboard JSON (the page's 'v15 parsed' table): average accuracy on the
    full test split. Human / random / most-frequent rows are dropped."""
    out = []
    for e in _json_board(http, src):
        info = e.get("info") or {}
        if info.get("type") in ("human_expert", "random_guess"):
            continue
        v = _num((e.get("Avg") or {}).get("Test"))
        if v is None:
            continue
        label = f"{info.get('name')} ({info.get('size')})"
        out.append(row(
            source=src["id"], source_model=label, match_hint=_hint(src, label),
            metric="mmau", value=v / 100.0, unit="fraction", higher_is_better=True,
            settings=src["canonical_settings"]["mmau"], as_of=today(), url=src["url"],
            extra={"type": info.get("type"), "paper": info.get("link"),
                   "test_mini": _num((e.get("Avg") or {}).get("Test-mini"))}))
    log(f"benchmarks: mmau: {len(out)} rows")
    return out


def adapter_omnibench(http: Http, src: dict) -> list[dict]:
    """OmniBench leaderboard JSON: overall accuracy with raw image + raw audio input."""
    out = []
    for e in _json_board(http, src):
        info = e.get("info") or {}
        v = _num((e.get("image-audio") or {}).get("overall"))
        if v is None:
            continue
        label = f"{info.get('name')} ({info.get('size')})"
        out.append(row(
            source=src["id"], source_model=label, match_hint=_hint(src, label),
            metric="omnibench", value=v / 100.0, unit="fraction", higher_is_better=True,
            settings=f"{src['canonical_settings']['omnibench']}; score source {info.get('source_type')}",
            as_of=info.get("date") or today(), url=src["url"],
            extra={"type": info.get("type"), "score_source": info.get("source_type")}))
    log(f"benchmarks: omnibench: {len(out)} rows")
    return out


def adapter_voicebench(http: Http, src: dict) -> list[dict]:
    """VoiceBench leaderboard (static HTML): the Overall column (mean of the subsets, with
    the 1-5 GPT scores scaled to 0-100 by the benchmark)."""
    body = http.get(src["data_url"])
    if body is None:
        return []
    out = []
    for cells in html_rows(body.decode("utf-8", "replace")):
        if 'model-name' not in " ".join(cells):
            continue
        m = re.search(r'class="model-name"[^>]*>(.*?)<', " ".join(cells), re.S)
        name = _cell(m.group(1)) if m else _cell(cells[1])
        txt = [_cell(c) for c in cells]
        nums = [_num(t) for t in txt]
        # the Overall column is the last number before the category-rank cell
        vals = [n for t, n in zip(txt, nums) if n is not None and not t.startswith("#")]
        if len(vals) < 10:
            continue
        overall = vals[-1] if len(vals) == 10 or txt[-1] in ("—", "-", "") else vals[-2]
        weights = "Closed" if "b-closed" in " ".join(cells) else "Open"
        out.append(row(
            source=src["id"], source_model=name, match_hint=_hint(src, name),
            metric="voicebench", value=overall / 100.0, unit="fraction", higher_is_better=True,
            settings=src["canonical_settings"]["voicebench"], as_of=today(), url=src["url"],
            extra={"weights": weights}))
    log(f"benchmarks: voicebench: {len(out)} rows")
    return out


def adapter_bigcodebench(http: Http, src: dict) -> list[dict]:
    """BigCodeBench leaderboard results (HF dataset): calibrated pass@1 on the full
    Complete split; the link column names the HF repo for open models."""
    df = read_parquet(http, f"{HF}/api/datasets/bigcode/bigcodebench-results/parquet/default/train/0.parquet")
    if df is None:
        return []
    out = []
    for _, r in df.iterrows():
        v = r.get("complete")
        if pd.isna(v):
            continue
        link = r.get("link") or ""
        mm = HF_LINK_RX.search(str(link))
        out.append(row(
            source=src["id"], source_model=str(r["model"]), match_hint=_hint(src, str(r["model"]), mm.group(1) if mm else None),
            metric="bigcodebench_complete", value=float(v) / 100.0, unit="fraction", higher_is_better=True,
            settings=src["canonical_settings"]["bigcodebench_complete"] + ("; prefill" if r.get("prefill") else ""),
            as_of=str(r.get("date") or "")[:10] or today(), url=src["url"],
            extra={"size_b": none_if_nan(r.get("size")), "instruct": none_if_nan(r.get("instruct"))}))
    log(f"benchmarks: bigcodebench: {len(out)} rows")
    return out


def none_if_nan(v):
    return None if v is None or (isinstance(v, float) and pd.isna(v)) else float(v)


HF_LINK_RX = re.compile(r"huggingface\.co/([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)")


MODEL_INDEX_MAP += [(r"imagenet", "imagenet_top1"), (r"coco", "coco_box_map"), (r"ade20k", "ade20k_miou")]

# ------------------------------------------------------------------ OmniDocBench (document parsing)
def _squash(s: str) -> str:
    """Name key for joining the README's result table to its model-weights table."""
    return re.sub(r"[^a-z0-9]", "", s.lower())


def adapter_omnidocbench(http: Http, src: dict) -> list[dict]:
    """OmniDocBench README (HTML tables). The end-to-end result table is the one whose header has
    "Model Name", "Methods" and "Overall"; a second table names the weights each model was run with,
    and its Hugging Face links give the repo ids (aliases in sources.yaml win over them)."""
    body = http.get(src["data_url"])
    if body is None:
        return []
    links: dict[str, str] = {}
    board: list[list[str]] = []
    for tb in re.findall(r"<table.*?</table>", body.decode("utf-8", "replace"), re.S | re.I):
        rows = html_rows(tb)
        head = [_cell(c) for c in rows[0]] if rows else []
        if head[:2] == ["Model Name", "Methods"] and any(h.startswith("Overall") for h in head):
            board = board or rows
        elif head[:1] == ["Model Name"] and any("Weights" in h for h in head):
            for c in rows[1:]:
                hf = HF_LINK_RX.search(c[2]) if len(c) > 2 else None
                if hf and not re.match(r"(docs|spaces|datasets)/", hf.group(1)):
                    links.setdefault(_squash(_cell(c[0])), hf.group(1))
    if not board:
        log("benchmarks: omnidocbench: result table not found (README layout changed?)")
        return []
    head = [_cell(c) for c in board[0]]
    ov = next(i for i, h in enumerate(head) if h.startswith("Overall"))
    out = []
    for cells in board[1:]:
        txt = [_cell(c) for c in cells]
        v = _num(txt[ov]) if len(txt) == len(head) else None
        if v is None or not 0 < v <= 100:
            continue
        out.append(row(
            source=src["id"], source_model=txt[0], match_hint=_hint(src, txt[0], links.get(_squash(txt[0]))),
            metric="omnidocbench", value=v / 100.0, unit="fraction", higher_is_better=True,
            settings=src["canonical_settings"]["omnidocbench"], as_of=None, url=src["url"],
            extra={"methods": txt[1], "size": txt[2], **dict(zip(head[ov + 1:], txt[ov + 1:]))}))
    log(f"benchmarks: omnidocbench: {len(out)} rows, {sum(1 for r in out if r['match_hint'])} with a repo id")
    return out


# ------------------------------------------------------------------ Roboflow COCO leaderboard (detection)
def adapter_roboflow_coco(http: Http, src: dict) -> list[dict]:
    """Roboflow model leaderboard: one harness (supervision) for every detector on COCO val2017.
    The file is `const results = [...]`. It names no HF repos, so only rows in `aliases` can match;
    `alias_params` repeats the board's parameter count, and a row whose count changed is left out,
    because a re-released checkpoint under the same name is a different model."""
    # `more_data_urls`: newer files of the same board. The first file wins where both have a model.
    res, seen = [], set()
    for url in [src["data_url"], *(src.get("more_data_urls") or [])]:
        body = http.get(url)
        if body is None:
            log(f"benchmarks: roboflow_coco: could not fetch {url}")
            continue
        t = body.decode("utf-8", "replace")
        rows = json.loads(t[t.index("["):t.rindex("]") + 1])
        # same score and size = the same run under a new spelling ("RT-DETRv1 r18vd", "RT-DETR-R18")
        keys = [(round(r.get("map50_95") or 0, 6), (r.get("metadata") or {}).get("param_count")) for r in rows]
        names = [(str((r.get("metadata") or {}).get("model")).lower(), k[1]) for r, k in zip(rows, keys)]
        res += [r for r, k, n in zip(rows, keys, names) if k not in seen and n not in seen]
        seen |= {*keys, *names}
    want = src.get("alias_params") or {}
    out = []
    for r in res:
        m, v = r.get("metadata") or {}, r.get("map50_95")
        if not isinstance(v, (int, float)):
            continue
        name, n = str(m.get("model")), m.get("param_count")
        hint = _hint(src, name)
        if hint and name in want and want[name] != n:
            log(f"benchmarks: roboflow_coco: {name} has {n} parameters, expected {want[name]}; not matched")
            hint = None
        p = m.get("run_parameters") or {}
        run = "; ".join(f"{k} {p[k]}" for k in ("imgsz", "conf") if p.get(k) is not None)
        out.append(row(
            source=src["id"], source_model=name, match_hint=hint, metric="coco_box_map", value=float(v),
            unit="fraction", higher_is_better=True,
            settings=src["canonical_settings"]["coco_box_map"] + (f"; {run}" if run else ""),
            as_of=str(m.get("run_date") or "")[:10] or None, url=src["url"], license_hint=m.get("license"),
            extra={"param_count": n, "map50": r.get("map50"), "code": m.get("github_url")}))
    log(f"benchmarks: roboflow_coco: {len(out)} rows")
    return out


def adapter_open_asr(http: Http, src: dict) -> list[dict]:
    """Open ASR Leaderboard, English short-form table, from the Space's public Gradio config (what any
    visitor's browser loads). Every row links its repo. The settings string carries the test sets named
    in the table header, so if the maintainers change the sets, scores stop counting until reviewed.
    The page shows no evaluation date per row, so as_of stays empty."""
    cfg = http.get_json(src["data_url"])
    if not isinstance(cfg, dict):
        return []
    out = []
    for c in cfg.get("components") or []:
        v = (c.get("props") or {}).get("value") if c.get("type") == "dataframe" else None
        heads = [re.sub(r"[^\w\s()\-]", "", str(h)).strip() for h in (v or {}).get("headers") or []]
        if "Average WER" not in heads or "SPGISpeech" not in heads:
            continue
        model, avg = next(i for i, h in enumerate(heads) if h.lower() == "model"), heads.index("Average WER")
        first = next(i for i, h in enumerate(heads) if i > avg and not re.match(r"RTFx|VoiceCodeBench", h))
        settings = "Open ASR Leaderboard, English short-form, average WER; " + ", ".join(heads[first:])
        for r in v.get("data") or []:
            cell, wer = str(r[model]), _num(str(r[avg]))
            if wer is None:
                continue
            hf = HF_LINK_RX.search(cell)
            name = _cell(re.sub(r"<span.*", "", cell, flags=re.S))
            out.append(row(
                source=src["id"], source_model=name, match_hint=_hint(src, name, hf.group(1) if hf else None),
                metric="open_asr_wer", value=wer / 100.0, unit="fraction", higher_is_better=False,
                settings=settings, as_of=None, url=src["url"],
                extra={"weights": "Open" if "Open weights" in cell else "Closed", "ensemble": "Ensemble" in cell}))
        break
    if out and out[0]["settings"] != src["canonical_settings"]["open_asr_wer"]:
        log(f"benchmarks: open_asr: test sets changed, scores will not count: {out[0]['settings']}")
    log(f"benchmarks: open_asr: {len(out)} rows")
    return out


def adapter_paper_table(http: Http, src: dict) -> list[dict]:
    """Rows of one published table, typed into sources.yaml (`rows`) because the paper has no data file."""
    m = src["feeds"][0]["metric"]
    return [row(source=src["id"], source_model=r["name"], match_hint=r["hf_id"], metric=m, value=r["value"],
                unit="fraction", higher_is_better=True, settings=src["canonical_settings"][m],
                as_of=str(src["published_on"]), url=src["url"],
                extra={k: v for k, v in r.items() if k not in ("name", "hf_id", "value")})
            for r in src["rows"]]


ADAPTERS = {
    "atlas_measured": adapter_atlas_measured,
    "timm_imagenet": adapter_timm_imagenet,
    "lmarena": adapter_lmarena,
    "open_llm_leaderboard": adapter_open_llm_leaderboard,
    "epoch": adapter_epoch,
    "mteb": adapter_mteb,
    "openvlm": adapter_openvlm,
    "livecodebench": adapter_livecodebench,
    "model_index": adapter_model_index,
    "vbench": adapter_vbench,
    "ruler": adapter_ruler,
    "longbench_v2": adapter_longbench_v2,
    "videomme": adapter_videomme,
    "mmau": adapter_mmau,
    "omnibench": adapter_omnibench,
    "voicebench": adapter_voicebench,
    "bigcodebench": adapter_bigcodebench,
    "omnidocbench": adapter_omnidocbench,
    "roboflow_coco": adapter_roboflow_coco,
    "open_asr": adapter_open_asr,
    "paper_table": adapter_paper_table,
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="*", help="adapter ids to run")
    ap.add_argument("--skip", nargs="*", default=[], help="adapter ids to skip")
    ap.add_argument("--append", action="store_true", help="merge into an existing raw/benchmarks.parquet")
    ap.add_argument("--offline", action="store_true")
    args = ap.parse_args()
    http = Http(token=get_key("HF_TOKEN"), offline=args.offline)
    rows: list[dict] = []
    status = defaultdict(int)
    for src in load_config("sources.yaml")["sources"]:
        a = src.get("adapter")
        if (args.only and src["id"] not in args.only) or src["id"] in args.skip:
            continue
        fn = ADAPTERS.get(a)
        if not fn:
            log(f"benchmarks: no adapter for {src['id']}")
            continue
        try:
            got = fn(http, src)
        except Exception as e:  # noqa: BLE001 - one broken source must not kill the run
            log(f"benchmarks: adapter {a} failed: {e.__class__.__name__}: {e}")
            got = []
        status[src["id"]] = len(got)
        if not got and src["id"] != "atlas_measured":
            print(f"::warning::score source {src['id']} returned no rows; its scores will be missing from this build", flush=True)
        rows.extend(got)
    RAW.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame(rows, columns=COLS)
    p = RAW / "benchmarks.parquet"
    if args.append and p.exists():
        old = pd.read_parquet(p)
        ran = set(status)
        # adapters without real dates stamp the day they run; on a partial re-read that day is not the
        # snapshot's ingest date, so a later build would take it for an evaluation date
        stamp = (df["as_of"].astype(str).str[:10] == today()[:10]) & (df["source"] != "atlas_measured")
        df.loc[stamp, "as_of"] = raw_ingest_date()
        df = pd.concat([old[~old["source"].isin(ran)], df], ignore_index=True)
    df.to_parquet(p, index=False)
    if not args.append:
        # a fresh ingest: record its date so normalize can tell ingest-date stamps from real dates
        (RAW / "ingest_date.txt").write_text(today() + "\n")
    log(f"benchmarks: wrote {len(rows)} rows: {dict(status)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
