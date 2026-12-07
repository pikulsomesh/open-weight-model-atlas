"""Leaderboard adapters -> raw/benchmarks.parquet in one long format.

Columns: source, source_model, match_hint, metric, value, unit, higher_is_better,
settings, as_of, url, evidence_level, extra (JSON), license_hint.

Adapters are listed in config/sources.yaml (`adapter:`). Each one only reads public,
no-key endpoints. Sources whose terms are not verified are still read, but build.py
stores only the per-model value with a link (redistributable false/null), never a
mirror of the source's table.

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

from pipeline._env import get_key
from pipeline.common import RAW, Http, load_config, log, today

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
        url = f"{HF}/api/datasets/lmarena-ai/leaderboard-dataset/parquet/{feed['config']}/latest/0.parquet"
        df = read_parquet(http, url)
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
    for i in range(5):
        url = f"{HF}/datasets/mteb/results/resolve/main/data/train-0000{i}-of-00005.parquet"
        body = http.get(url, max_age_s=6 * 24 * 3600, timeout=300)
        if body is None:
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
    per_task = df.groupby(["model_name", "model_revision", "task_name"])["score"].mean().reset_index()
    out = []
    canon = src["canonical_settings"][feed["metric"]]
    n_tasks = len(tasks)
    for (model, rev), g in per_task.groupby(["model_name", "model_revision"]):
        if g["task_name"].nunique() < n_tasks:
            continue
        val = float(g["score"].mean())
        out.append(row(
            source=src["id"], source_model=model, match_hint=model, metric=feed["metric"],
            value=val, unit="fraction" if val <= 1 else "percent", higher_is_better=True,
            settings=f"{canon}; revision {rev}", as_of=today(),
            url=f"https://huggingface.co/spaces/mteb/leaderboard?benchmark_name=MTEB%28eng%2C+v2%29",
            extra={"revision": rev}))
    # one row per model: prefer the latest-listed revision with full coverage
    dedup: dict[str, dict] = {}
    for o in out:
        dedup[o["source_model"]] = o
    log(f"benchmarks: mteb: {len(dedup)} models with all {n_tasks} MTEB(eng, v2) tasks")
    return list(dedup.values())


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
                    out.append(row(
                        source=src["id"], source_model=m["model_id"], match_hint=m["model_id"],
                        metric=metric, value=float(v), unit="percent" if v > 1 else "fraction",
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
    for f in sorted(base.rglob("*.csv")) if base.exists() else []:
        df = pd.read_csv(f, dtype=str, keep_default_na=False)
        missing = [c for c in ("source_model", "match_hint", "metric", "value", "settings") if c not in df.columns]
        if missing:
            log(f"benchmarks: atlas_measured: {f.name} lacks {missing}; skipped")
            continue
        for _, r in df.iterrows():
            if r.get("evidence_level", "MEASURED") != "MEASURED" or not r["value"]:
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


MODEL_INDEX_MAP += [(r"imagenet", "imagenet_top1"), (r"coco", "coco_box_map"), (r"ade20k", "ade20k_miou")]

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
        rows.extend(got)
    RAW.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame(rows, columns=COLS)
    p = RAW / "benchmarks.parquet"
    if args.append and p.exists():
        old = pd.read_parquet(p)
        ran = set(status)
        df = pd.concat([old[~old["source"].isin(ran)], df], ignore_index=True)
    df.to_parquet(p, index=False)
    log(f"benchmarks: wrote {len(rows)} rows: {dict(status)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
