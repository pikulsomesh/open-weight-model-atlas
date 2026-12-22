"""Catalog recall sweep: which leaderboard rows have no model in the catalog, and should they?

Every source in config/sources.yaml publishes scores for models that the Hub listing may have
missed (low downloads, a pipeline tag outside the listings, a release after the last ingest).
This tool takes the raw ingest (raw/benchmarks.parquet + raw/models.parquet) after
pipeline.match_models has run, lists every scored leaderboard row whose model did not join a
cataloged repository, and looks each one up on the Hugging Face Hub (needs network: run it in
GitHub Actions, workflow catalog-recall.yml):

  in_catalog_other_task  the name equals a cataloged repo whose pipeline tag the metric does not
                         accept (matcher rule to fix, not a missing model)
  pending_review         a low-confidence proposal waits in curated/match_review.csv
  found                  a Hub repo with this name (or this id, for id-keyed sources) exists
  gated                  found, but the weights are gated
  not_found              no open repo by this name (closed model, or a display name we cannot resolve)

Found repos get params, pipeline tag, license, dates and GGUF availability, and a proposed role:
edge (params <= taxonomy edge.max_params) or reference. Outputs:
  docs/reports/recall_sweep.tsv   one row per unmatched (source, model), with the Hub lookup
  docs/reports/recall_sweep.md    summary + proposed allowlist / alias additions
  docs/reports/recall_add.yaml    machine-readable proposal (ids to allowlist, per-source aliases)

Nothing is added to the catalog automatically: the proposal is reviewed and copied into
config/sources.yaml by a PR.
"""
from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
from collections import Counter
from pathlib import Path

import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from pipeline._env import get_key  # noqa: E402
from pipeline.common import RAW, Http, edge_cfg, load_config, log, sub_areas, today  # noqa: E402
from pipeline.ingest_hf import is_adapter, is_quantized_repo, is_reupload  # noqa: E402
from pipeline.match_models import area_tags, key, strip_chat, untag  # noqa: E402
from tools.redistribution import blank_report  # noqa: E402

HF = "https://huggingface.co"
REP = ROOT / "docs" / "reports"
SIZE = re.compile(r"(?<![a-z0-9.])(\d+(?:\.\d+)?)\s*b(?![a-z])", re.I)
QUANT_NOTE = re.compile(r"\b(nvfp4|fp8|fp4|bf16|int4|int8|q\d_\w+|gguf)\b", re.I)


def loose(name: str) -> str:
    """key() that also treats '_' as a version dot (nvidia/Llama-3_3-Nemotron... vs 'Llama 3.3 ...')."""
    n = untag(name).strip().lower().split("/")[-1].replace("_", ".")
    n = QUANT_NOTE.sub(" ", n)
    return re.sub(r"[^a-z0-9.]+", "", n)


def queries(name: str) -> list[str]:
    base = QUANT_NOTE.sub(" ", untag(name)).strip()
    hy = re.sub(r"\s+", "-", base).strip("-")
    out = [hy, hy.replace(".", "_")]
    parts = hy.split("-")
    if len(parts) > 2:
        out.append("-".join(parts[1:]))          # drop a family/org prefix ("NVIDIA-Nemotron-..." -> "Nemotron-...")
    return [q for q in dict.fromkeys(out) if len(q) >= 3]


def name_params(name: str) -> float | None:
    m = SIZE.findall(untag(name))
    return max(float(x) for x in m) * 1e9 if m else None


def hub_detail(http: Http, mid: str) -> dict | None:
    return http.get_json(f"{HF}/api/models/{mid}")


def gguf_children(http: Http, mid: str) -> list[str]:
    kids = http.get_json(f"{HF}/api/models", params={
        "filter": f"base_model:quantized:{mid}", "search": "gguf", "sort": "downloads",
        "direction": "-1", "limit": "5"}) or []
    return [k["id"] for k in kids]


def search(http: Http, name: str) -> tuple[str | None, str]:
    """Best original Hub repo for a leaderboard display name -> (repo id, how)."""
    want = loose(name)
    want_chat = loose(strip_chat(untag(name).strip()))
    seen: dict[str, dict] = {}
    for q in queries(name):
        for m in http.get_json(f"{HF}/api/models", params={
                "search": q, "sort": "downloads", "direction": "-1", "limit": "40"}) or []:
            seen.setdefault(m["id"], m)
    originals = [m for m in seen.values()
                 if not (is_quantized_repo(m) or is_adapter(m) or is_reupload(m))]
    exact = [m for m in originals if loose(m["id"]) == want]
    if not exact:
        exact = [m for m in originals if loose(strip_chat(m["id"])) in (want, want_chat)]
    if exact:
        exact.sort(key=lambda m: m.get("downloads") or 0, reverse=True)
        return exact[0]["id"], "name_exact" if len(exact) == 1 else f"name_exact_of_{len(exact)}"
    keys = {loose(m["id"]): m for m in originals}
    close = difflib.get_close_matches(want, list(keys), n=1, cutoff=0.88)
    if close:
        return keys[close[0]]["id"], f"fuzzy_{difflib.SequenceMatcher(None, want, close[0]).ratio():.2f}"
    return None, ""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-lookups", type=int, default=1500)
    ap.add_argument("--offline", action="store_true")
    args = ap.parse_args()

    bdf = pd.read_parquet(RAW / "benchmarks.parquet")
    mdf = pd.read_parquet(RAW / "models.parquet")
    matched = pd.read_parquet(RAW / "benchmarks_matched.parquet")
    review = pd.read_csv(ROOT / "curated" / "match_review.csv", dtype=str).fillna("")
    pending = {(r.source, r.source_model): r.proposed_model_id
               for r in review.itertuples() if not r.decision}
    sources = {s["id"]: s for s in load_config("sources.yaml")["sources"]}
    edge_max = float(edge_cfg()["max_params"])

    metric_tags: dict[str, set[str]] = {}
    metric_sa: dict[str, list[str]] = {}
    for sid, sa in sub_areas(scope={"v1"}).items():
        for m in sa.get("primary_metrics") or []:
            metric_tags.setdefault(m["id"], set()).update(sa.get("hf_pipeline_tags") or [])
            metric_sa.setdefault(m["id"], []).append(sid)

    ok = set(map(tuple, matched[["source", "source_model"]].drop_duplicates().itertuples(index=False)))
    cat_ids = {m.lower(): m for m in mdf["model_id"]}
    cat_by_loose: dict[str, list[str]] = {}
    for mid in mdf["model_id"]:
        cat_by_loose.setdefault(loose(mid), []).append(mid)
        cat_by_loose.setdefault(loose(strip_chat(mid)), []).append(mid)
    tag_of = dict(zip(mdf["model_id"], mdf["pipeline_tag"].fillna("")))

    # one row per unmatched (source, model): its best score on each metric, so the report can
    # say whether a missing model would change a frontier
    um = bdf[[(s, n) not in ok for s, n in bdf[["source", "source_model"]].itertuples(index=False)]]
    um = um[um["metric"].isin(metric_sa)]           # only metrics that score a v1 sub-area
    groups = []
    for (src, name), g in um.groupby(["source", "source_model"], sort=False):
        hint = g["match_hint"].dropna().astype(str)
        hint = hint.iloc[0] if len(hint) else ""
        mm = re.search(r"huggingface\.co/([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)", hint)
        hid = mm.group(1) if mm else (hint if re.fullmatch(r"[A-Za-z0-9._-]+/[A-Za-z0-9._-]+", hint) else "")
        if not hid and re.fullmatch(r"[A-Za-z0-9._-]+/[A-Za-z0-9._-]+", str(name)):
            hid = str(name)
        scores = "; ".join(f"{r.metric}={r.value:.4g}" for r in g.drop_duplicates("metric").itertuples()
                           if pd.notna(r.value))
        lic = g["license_hint"].dropna().astype(str) if "license_hint" in g else pd.Series([], dtype=str)
        groups.append({"source": src, "source_model": name, "hf_hint": hid,
                       "matching": sources.get(src, {}).get("matching", "name"),
                       "metrics": ",".join(sorted(set(g["metric"]))), "scores": scores,
                       "sub_areas": ",".join(sorted({s for m in g["metric"] for s in metric_sa.get(m, [])})),
                       "license_hint": lic.iloc[0] if len(lic) else ""})
    # name-keyed rows first (display names the join could not resolve), then id-keyed rows by score
    groups.sort(key=lambda g: (g["matching"] == "hf_id", g["source"]))
    log(f"recall_sweep: {len(groups)} unmatched (source, model) pairs on v1 metrics")

    http = Http(token=get_key("HF_TOKEN"), min_interval_s=0.3, offline=args.offline)
    rows, lookups, detail_cache = [], 0, {}
    for g in groups:
        st, how, rid = "", "", ""
        if (g["source"], g["source_model"]) in pending:
            st, rid, how = "pending_review", pending[(g["source"], g["source_model"])], "match_review.csv"
        elif g["hf_hint"] and g["hf_hint"].lower() in cat_ids:
            st, rid, how = "in_catalog_other_task", cat_ids[g["hf_hint"].lower()], "hf_id"
        else:
            cands = cat_by_loose.get(loose(g["source_model"]), [])
            if cands:
                st, rid, how = "in_catalog_other_task", cands[0], "name"
        if st:
            allowed = area_tags(set().union(*(metric_tags.get(m, set()) for m in g["metrics"].split(","))))
            rows.append({**g, "status": st, "hf_id": rid, "how": how,
                         "pipeline_tag": tag_of.get(rid, ""),
                         "tag_accepted": bool(allowed is None or tag_of.get(rid) in allowed)})
            continue
        if lookups >= args.max_lookups:
            rows.append({**g, "status": "not_looked_up"})
            continue
        lookups += 1
        if g["hf_hint"]:
            rid, how = g["hf_hint"], "hf_id"
        else:
            rid, how = search(http, g["source_model"])
        d = None
        if rid:
            d = detail_cache.get(rid) or hub_detail(http, rid)
            detail_cache[rid] = d
        if not d:
            rows.append({**g, "status": "not_found", "hf_id": rid or "", "how": how})
            continue
        card = d.get("cardData") or {}
        lic = card.get("license")
        lic = lic[0] if isinstance(lic, list) and lic else lic
        params = (d.get("safetensors") or {}).get("total")
        p_src = "safetensors"
        if not params:
            params, p_src = name_params(d["id"]) or name_params(g["source_model"]), "name"
        gated = bool(d.get("gated"))
        role = "" if params is None else ("edge" if params <= edge_max else "reference")
        ggufs = gguf_children(http, d["id"]) if role == "edge" and d.get("pipeline_tag") in (
            "text-generation", "image-text-to-text", "any-to-any", "video-text-to-text",
            "audio-text-to-text") else []
        rows.append({**g, "status": "gated" if gated else "found", "hf_id": d["id"], "how": how,
                     "pipeline_tag": d.get("pipeline_tag") or "", "params_b": round(params / 1e9, 3) if params else None,
                     "params_from": p_src, "license": lic or card.get("license_name") or "",
                     "created": (d.get("createdAt") or "")[:10], "downloads": d.get("downloads"),
                     "likes": d.get("likes"), "role": role, "gguf_repos": ",".join(ggufs),
                     "in_catalog": d["id"].lower() in cat_ids})
        if lookups % 50 == 0:
            log(f"recall_sweep: {lookups} lookups (calls {http.calls})")

    out = pd.DataFrame(rows)
    REP.mkdir(parents=True, exist_ok=True)
    # recall_select.py needs every score; the committed reports leave out those without clear reuse terms
    out.to_csv(RAW / "recall_sweep.tsv", sep="\t", index=False)
    out = blank_report(out, load_config("sources.yaml"), ("scores",)) if len(out) else out
    out.to_csv(REP / "recall_sweep.tsv", sep="\t", index=False)

    # ---- proposal: found + open + not already cataloged, edge first; references kept too, since a
    # missed large model can move a frontier
    add = out[(out.status == "found") & ~out.get("in_catalog", False).fillna(False).astype(bool)] \
        if "in_catalog" in out else out.iloc[0:0]
    prop: dict = {"generated": today(), "allowlist_edge": [], "allowlist_reference": [], "aliases": {}}
    for r in add.drop_duplicates("hf_id").itertuples():
        prop["allowlist_edge" if r.role == "edge" else "allowlist_reference"].append(r.hf_id)
    for r in add.itertuples():
        if r.matching == "hf_id" and r.how != "hf_id":
            prop["aliases"].setdefault(r.source, {})[r.source_model] = r.hf_id
    (REP / "recall_add.yaml").write_text(yaml.safe_dump(prop, sort_keys=False, allow_unicode=True))

    c = Counter(out.status)
    lines = [f"# Catalog recall sweep ({today()})", "",
             "Leaderboard rows on v1 metrics whose model did not join a cataloged repository, looked up "
             "on the Hugging Face Hub (tools/recall_sweep.py). Generated; do not edit.", "",
             "| status | rows |", "|---|---:|"]
    lines += [f"| {k} | {v} |" for k, v in c.most_common()]
    new = (out.status == "found") & ~out.get("in_catalog", pd.Series(False, index=out.index)).fillna(False).astype(bool)
    for title, sel in (("Edge-sized models to add", new & (out.get("role") == "edge")),
                       ("Reference models to add", new & (out.get("role") == "reference")),
                       ("On the Hub and cataloged, but the name join missed", (out.status == "found") & ~new),
                       ("Cataloged, but the metric's task filter rejects the tag",
                        out.status == "in_catalog_other_task"),
                       ("Gated", out.status == "gated")):
        sub = out[sel] if len(out) else out
        lines += ["", f"## {title} ({len(sub)})", ""]
        if not len(sub):
            continue
        cols = [x for x in ("source", "source_model", "hf_id", "how", "pipeline_tag", "params_b", "license",
                            "created", "scores", "gguf_repos", "tag_accepted") if x in sub]
        lines += ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
        for r in sub[cols].fillna("").astype(str).itertuples(index=False):
            lines.append("| " + " | ".join(v.replace("|", "/")[:80] for v in r) + " |")
    (REP / "recall_sweep.md").write_text("\n".join(lines) + "\n")
    log(f"recall_sweep: {dict(c)}; lookups {lookups}, http calls {http.calls}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
