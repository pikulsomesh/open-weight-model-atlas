"""Probe candidate score sources from a GitHub runner (cloud sessions cannot reach the Hub).

For every candidate source: does it answer, what does it report, what are its declared terms, and how many
atlas models (all / edge / edge without a normalized score) does it cover? Writes docs/reports/score_probe.md and
docs/reports/score_probe_rows.tsv (only rows whose repo id is in the atlas). Nothing here enters the atlas:
a source is used only after it has an entry in config/sources.yaml and an adapter.
"""
from __future__ import annotations

import io
import json
import sys
import traceback
from collections import Counter, defaultdict
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from pipeline._env import get_key  # noqa: E402
from pipeline.common import Http, load_config  # noqa: E402

HF = "https://huggingface.co"
OUT: list[str] = []
ROWS: list[dict] = []


def say(s: str = "") -> None:
    print(s, flush=True)
    OUT.append(s)


def atlas_index() -> dict[str, dict]:
    """lower-case model id -> {id, role, sub_area, scored}"""
    a = json.loads((ROOT / "site/data/atlas.json").read_text())
    out: dict[str, dict] = {}
    for r in a["records"]:
        if r["variant_repo_id"] != r["model_id"]:
            continue
        ns = (r.get("norm_score") or {}).get(r["sub_area"]) or {}
        out[r["model_id"].lower()] = {"id": r["model_id"], "role": r["role"], "sub_area": r["sub_area"],
                                      "scored": ns.get("value") is not None}
    return out


def hub_benchmarks(http: Http, idx: dict) -> None:
    say("\n## Hub benchmark leaderboards (`/api/datasets/<id>/leaderboard`)\n")
    lst = http.get_json(f"{HF}/api/datasets?filter=benchmark:official&limit=500&full=true") or []
    say(f"{len(lst)} official benchmark datasets\n")
    say("| dataset | license | rows | in atlas | edge | edge unscored | verified | sample |\n|---|---|---:|---:|---:|---:|---:|---|")
    for d in lst:
        did = d["id"]
        lic = next((t.split(":", 1)[1] for t in d.get("tags", []) if t.startswith("license:")), "")
        lb = http.get_json(f"{HF}/api/datasets/{did}/leaderboard")
        if not isinstance(lb, list):
            say(f"| {did} | {lic} | no leaderboard: {str(lb)[:80]} | | | | | |")
            continue
        n = Counter()
        for e in lb:
            mid = e.get("modelId") or e.get("model_id") or ""
            m = idx.get(mid.lower())
            n["verified"] += bool(e.get("verified"))
            if not m:
                continue
            n["atlas"] += 1
            if m["role"] == "edge":
                n["edge"] += 1
                n["unscored"] += not m["scored"]
            src = e.get("source")
            ROWS.append({"source": f"hub:{did}", "model": m["id"], "role": m["role"], "sub_area": m["sub_area"],
                         "scored": m["scored"], "value": e.get("value"),
                         "detail": json.dumps({k: e.get(k) for k in ("verified", "filename", "notes", "taskId", "date")}
                                              | {"src": src}, default=str)[:400]})
        s = json.dumps(lb[0], default=str)[:260].replace("|", "/") if lb else ""
        say(f"| {did} | {lic} | {len(lb)} | {n['atlas']} | {n['edge']} | {n['unscored']} | {n['verified']} | `{s}` |")


def mteb(http: Http, idx: dict) -> None:
    say("\n## MTEB results: coverage of the pinned 41 tasks\n")
    src = next(s for s in load_config("sources.yaml")["sources"] if s["id"] == "mteb_results")
    tasks = {t: sub for t, sub in src["pinned_tasks"]}
    ls = http.get_json(f"{HF}/api/datasets/mteb/results/tree/main/data") or []
    paths = sorted(e["path"] for e in ls if "/train-" in e["path"])
    frames, rr = [], []
    for p in paths:
        body = http.get(f"{HF}/datasets/mteb/results/resolve/main/{p}", timeout=300)
        df = pd.read_parquet(io.BytesIO(body))
        if p == paths[0]:
            say(f"columns: {list(df.columns)}")
            say(f"experiments sample: {df['experiments'].dropna().astype(str).value_counts().head(5).to_dict()}")
        low = df["model_name"].str.lower()
        rk = df[low.map(lambda m: (idx.get(m) or {}).get("sub_area") == "retrieval.reranking")]
        rr.append(rk[["model_name", "task_name", "split", "subset", "score"]])
        frames.append(df[df["task_name"].isin(tasks) & (df["split"] == "test")][
            ["model_name", "model_revision", "task_name", "language", "subset", "score", "experiments"]])
    df = pd.concat(frames, ignore_index=True)

    def keep(r) -> bool:
        want = tasks[r["task_name"]]
        if want:
            return r["subset"] == want
        langs = list(r["language"]) if r["language"] is not None else []
        return bool(langs) and all(str(x).startswith("eng") for x in langs)

    df = df[df.apply(keep, axis=1)]
    one = df.groupby(["model_name", "model_revision"])["task_name"].nunique().groupby("model_name").max()
    joined = df.groupby("model_name")["task_name"].nunique()
    say(f"\nmodels: {len(joined)}; all 41 in one revision: {(one >= 41).sum()}; all 41 across revisions: {(joined >= 41).sum()}")
    miss = Counter()
    hist = Counter()
    for m, n in joined.items():
        a = idx.get(m.lower())
        if not a or a["role"] != "edge":
            continue
        hist[(int(n), int(one[m]))] += 1
        missing = sorted(set(tasks) - set(df[df["model_name"] == m]["task_name"]))
        if 0 < len(missing) <= 12:
            miss.update(missing)
        revs = df[df["model_name"] == m]["model_revision"].astype(str).unique()
        ROWS.append({"source": "mteb", "model": a["id"], "role": "edge", "sub_area": a["sub_area"], "scored": a["scored"],
                     "value": int(n), "detail": f"best_rev={int(one[m])}; revs={len(revs)}; missing={','.join(missing[:8])}"})
    say(f"edge atlas models by (tasks joined, best single revision): {sorted(hist.items(), reverse=True)[:40]}")
    say(f"tasks missing most among near-complete models: {miss.most_common(15)}")
    rk = pd.concat(rr, ignore_index=True)
    say(f"\nreranker rows in mteb/results: {len(rk)}; models {rk['model_name'].nunique()}")
    if len(rk):
        c = rk.groupby("task_name")["model_name"].nunique().sort_values(ascending=False)
        say(f"top tasks by reranker coverage: {c.head(25).to_dict()}")
        say(f"tasks per reranker: {rk.groupby('model_name')['task_name'].nunique().sort_values(ascending=False).head(40).to_dict()}")


def gradio(http: Http, idx: dict) -> None:
    say("\n## Gradio leaderboards\n")
    for name, url in (("open_asr", "https://hf-audio-open-asr-leaderboard.hf.space/config"),
                      ("tts_arena_v2", "https://tts-agi-tts-arena-v2.hf.space/config")):
        j = http.get_json(url)
        if not isinstance(j, dict):
            say(f"- {name}: no config ({str(j)[:100]})")
            continue
        for c in j.get("components", []):
            pr = c.get("props") or {}
            if c.get("type") == "dataframe":
                v = pr.get("value") or {}
                rows = v.get("data") or []
                say(f"- {name}: table {len(rows)} rows, headers {v.get('headers')}")
                for r in rows[:3]:
                    say(f"    - `{str(r)[:300]}`")
            elif c.get("type") in ("markdown", "html"):
                t = str(pr.get("value") or "")
                for w in ("licen", "terms", "cite"):
                    k = t.lower().find(w)
                    if k >= 0:
                        say(f"    - text near '{w}': `{t[max(0, k - 80):k + 160]!r}`")


def misc(http: Http, idx: dict) -> None:
    say("\n## Other datasets\n")
    for did in ("evaleval/EEE_datastore", "OpenEvals/leaderboard-data", "hf-audio/open-asr-leaderboard",
                "hf-audio/open-asr-leaderboard-results", "allenai/olmOCR-bench", "opendatalab/OmniDocBench",
                "mteb/results", "lmarena-ai/leaderboard-dataset"):
        j = http.get_json(f"{HF}/api/datasets/{did}")
        if not isinstance(j, dict) or "id" not in j:
            say(f"- {did}: not readable ({str(j)[:100]})")
            continue
        lic = [t for t in j.get("tags", []) if t.startswith("license:")]
        fs = [s["rfilename"] for s in j.get("siblings", [])]
        say(f"- {did}: {lic}; modified {j.get('lastModified')}; {len(fs)} files; first: {fs[:12]}")
    j = http.get_json(f"{HF}/datasets/evaleval/EEE_datastore/resolve/main/manifest.json")
    if isinstance(j, dict):
        say(f"\nEEE manifest keys: {list(j)[:20]}; sample `{json.dumps(j)[:900]}`")
    body = http.get(f"{HF}/datasets/OpenEvals/leaderboard-data/resolve/main/data/train-00000-of-00001.parquet")
    if body:
        df = pd.read_parquet(io.BytesIO(body))
        say(f"\nOpenEvals: {len(df)} rows; non-null per column: {df.notna().sum().to_dict()}")
    j = http.get_json("http://opencompass.openxlab.space/assets/OpenVLM.json")
    if j:
        res = j.get("results", {})
        c = Counter(b for r in res.values() for b in r if b != "META")
        say(f"\nOpenVLM time {j.get('time')}; {len(res)} models; benchmarks {c.most_common(60)}")


def eee(http: Http, idx: dict) -> None:
    """EvalEval's collection of published results (MIT): which boards, how new, how many atlas models."""
    say("\n## evaleval/EEE_datastore\n")
    files = (http.get_json(f"{HF}/datasets/evaleval/EEE_datastore/resolve/main/manifest.json") or {}).get("files", {})
    say(f"{len(files)} files\n\n| board | results | models | in atlas | small | small, unscored | newest file |\n|---|---:|---:|---:|---:|---:|---|")
    by: dict[str, dict] = defaultdict(lambda: {"n": 0, "models": set(), "new": "", "first": None})
    for path, meta in files.items():
        q = path.split("/")
        if len(q) < 5 or q[0] != "data" or not path.endswith(".json"):
            continue
        b = by[q[1]]
        b["n"] += 1
        b["models"].add("/".join(q[2:4]).lower())
        if meta.get("added_at", "") > b["new"]:
            b["new"], b["first"] = meta["added_at"], path
    rows = []
    for name, b in by.items():
        hit = [idx[m] for m in b["models"] if m in idx]
        edge = [m for m in hit if m["role"] == "edge"]
        rows.append((sum(not m["scored"] for m in edge), name, b, len(hit), len(edge)))
    rows.sort(key=lambda r: (-r[0], -r[4], r[1]))
    for un, name, b, hit, edge in rows[:90]:
        say(f"| {name} | {b['n']} | {len(b['models'])} | {hit} | {edge} | {un} | {b['new'][:10]} |")
    for un, name, b, hit, edge in rows[:14]:
        body = http.get(f"{HF}/datasets/evaleval/EEE_datastore/resolve/main/{b['first']}")
        say(f"\n`{b['first']}`\n```\n{(body or b'')[:1500].decode('utf-8', 'replace')}\n```")


def opencompass(http: Http, idx: dict) -> None:
    """Is there a newer OpenVLM table? The board's page code, the server's file date and OpenCompass's own site."""
    say("\n## OpenCompass multimodal boards\n")
    import re

    import requests
    r = requests.head("http://opencompass.openxlab.space/assets/OpenVLM.json", timeout=30, allow_redirects=True)
    say(f"- OpenVLM.json: {r.status_code}, Last-Modified {r.headers.get('Last-Modified')}")
    for sp in ("open_vlm_leaderboard", "openvlm_video_leaderboard"):
        j = http.get_json(f"{HF}/api/spaces/opencompass/{sp}") or {}
        say(f"- Space {sp}: modified {j.get('lastModified')}; license {(j.get('cardData') or {}).get('license')}; "
            f"files {[s['rfilename'] for s in j.get('siblings', [])]}")
        for f in ("meta_data.py", "app.py"):
            t = http.get(f"{HF}/spaces/opencompass/{sp}/raw/main/{f}")
            say(f"    - {f} addresses: {sorted(set(re.findall(r'https?://[^ )>]+json', (t or b'').decode('utf-8', 'replace'))))}")
    base = "https://rank.opencompass.org.cn"
    done: set[str] = set()
    for page_url in (f"{base}/leaderboard/image-vlm", f"{base}/leaderboard-multimodal-official"):
        page = requests.get(page_url, timeout=30).text
        todo = [u for u in re.findall(r'(?:src|href)="([^"]+\.js)"', page) if "cdnjs" not in u and "react" not in u]
        say(f"\n### {page_url}\n\nscripts {todo}")
        for u in todo:
            u = u if u.startswith("http") else base + "/" + u.lstrip("/")
            if u in done or len(done) > 60:
                continue
            done.add(u)
            t = requests.get(u, timeout=60).text
            todo += [f"{u.rsplit('/', 1)[0]}/{c.split('/')[-1]}" for c in
                     re.findall(r'["\'`](?:\./|assets/|/assets/)?([\w./-]*(?:rank|leaderboard|vlm|official)[\w.-]*\.js)["\'`]', t)]
            for w in (r"baseURL", r"listModelRankings", r"listMonthlyNewRankings", r"image-vlm", r"/api/v\d/rank", r"gw/", r"\.json[\"'`]"):
                for m in list(re.finditer(w, t))[:4]:
                    say(f"- `{u.rsplit('/', 1)[1]}` {w}: `{t[max(0, m.start() - 160):m.end() + 220]!r}`")
    for path in ("rank/listModelRankings", "rank/listMonthlyNewRankings", "rank/listNewModels", "rank/listNewModelsV2", "rank/listNewInfo"):
        for root in ("/gw/opencompass-be/api/v1/", "/api/v1/", "/gw/api/v1/"):
            for how in ("get", "post"):
                r = requests.request(how, base + root + path, timeout=30, **({"json": {}} if how == "post" else {}))
                if "json" in r.headers.get("content-type", ""):
                    say(f"- {how.upper()} {root}{path}: {r.status_code} `{r.text[:1200]}`")


def main() -> int:
    http, idx = Http(token=get_key("HF_TOKEN")), atlas_index()
    say(f"# Score source probe\n\nAtlas originals: {len(idx)}")
    every = {f.__name__: f for f in (hub_benchmarks, mteb, gradio, misc, eee, opencompass)}
    for f in [every[n] for n in sys.argv[1:]] or every.values():
        try:
            f(http, idx)
        except Exception:   # one dead source must not hide the others
            say(f"\n{f.__name__} failed:\n```\n{traceback.format_exc()[-1500:]}\n```")
    rep = ROOT / "docs/reports"
    part = "_".join(["score_probe", *sys.argv[1:]])   # a run of named parts must not replace the full report
    (rep / f"{part}.md").write_text("\n".join(OUT) + "\n")
    if ROWS:
        pd.DataFrame(ROWS).to_csv(rep / f"{part}_rows.tsv", sep="\t", index=False)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
