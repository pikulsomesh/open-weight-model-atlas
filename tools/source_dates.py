"""How old is each score source, and what would a fresh read add? (docs/reports/source_dates.md)

Reads every leaderboard in config/sources.yaml again and compares it with the stored raw copy
(raw/benchmarks.parquet). For each source: the date of our copy, the date of the live version, and the rows and
models that only the live version has. Writes a report; the atlas is not changed. Needs a machine that can reach
the sources (a GitHub runner).

    python tools/source_dates.py            # raw/ must hold the stored copy
"""
from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

import pandas as pd
import requests

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from pipeline._env import get_key  # noqa: E402
from pipeline.common import Http, load_config, raw_ingest_date  # noqa: E402
from pipeline.ingest_benchmarks import ADAPTERS, COLS  # noqa: E402

SKIP = {"atlas_measured", "hf_model_index"}   # our own runs, and model cards read with every Hub ingest
KEY = ["source_model", "metric", "settings"]


def live_date(src: dict) -> tuple[str | None, str]:
    """(date, what the date is) of the live version, from the host that serves it."""
    url = src.get("data_url") or src.get("url") or ""
    if m := re.match(r"https://raw\.githubusercontent\.com/([^/]+/[^/]+)/([^/]+)/(.+)", url):
        h = {"Authorization": f"Bearer {t}"} if (t := os.environ.get("GITHUB_TOKEN")) else {}
        r = requests.get(f"https://api.github.com/repos/{m[1]}/commits", headers=h, timeout=30,
                         params={"path": m[3], "sha": m[2], "per_page": 1})
        if r.ok and r.json():
            return r.json()[0]["commit"]["committer"]["date"][:10], "last change to the file"
    if m := re.match(r"https://huggingface\.co/datasets/([^/]+/[^/]+)", url):
        r = requests.get(f"https://huggingface.co/api/datasets/{m[1]}", timeout=30)
        if r.ok:
            return r.json().get("lastModified", "")[:10], "last change to the dataset"
    if m := re.match(r"https://huggingface\.co/spaces/([^/]+/[^/]+)", src.get("url") or ""):
        r = requests.get(f"https://huggingface.co/api/spaces/{m[1]}", timeout=30)
        if r.ok:
            return r.json().get("lastModified", "")[:10], "last change to the board's page"
    r = requests.head(url, timeout=30, allow_redirects=True)
    lm = r.headers.get("Last-Modified")
    return (pd.Timestamp(lm).strftime("%Y-%m-%d") if lm else None), "file date sent by the server"


def compare(old: pd.DataFrame, new: pd.DataFrame) -> dict:
    """Rows and models that only the new read has, scores that changed, and rows that are gone."""
    def rows(df: pd.DataFrame) -> dict:
        # LMArena writes each score's interval and vote count into the settings; they move with every update
        return {(m, k, str(s).split("; 95% CI")[0]): v for m, k, s, v in df[KEY + ["value"]].astype(object).values.tolist()}
    k_old, k_new = rows(old), rows(new)
    models = {k[0] for k in k_new} - {k[0] for k in k_old}
    return {"rows": len(k_new), "models": len({k[0] for k in k_new}), "new_rows": len(k_new.keys() - k_old.keys()),
            "new_models": sorted(map(str, models)),
            "changed": sum(abs(float(k_new[k]) - float(k_old[k])) > 1e-9 for k in k_new.keys() & k_old.keys()),
            "gone": len(k_old.keys() - k_new.keys())}


def main() -> int:
    http = Http(token=get_key("HF_TOKEN"))
    old = pd.read_parquet(ROOT / "raw/benchmarks.parquet")
    ingest = raw_ingest_date()
    out = [f"# Score sources: our copy against the live version\n\nStored copy: `{(ROOT / 'data/live/raw_source.json').read_text().strip()}`",
           "\n| Source | Read by us | Newest score in our copy | Live version | What that date is | Live rows (models) "
           "| New rows | New models | Changed | Gone | Reuse terms |\n|---|---|---|---|---|---:|---:|---:|---:|---:|---|"]
    added = []
    for src in load_config("sources.yaml")["sources"]:
        if src["id"] in SKIP or src.get("adapter") not in ADAPTERS:
            continue
        try:
            when, kind = live_date(src)
        except Exception as e:  # noqa: BLE001 - one dead host must not hide the others
            when, kind = None, f"unreadable ({e.__class__.__name__})"
        try:
            new = pd.DataFrame(ADAPTERS[src["adapter"]](http, src), columns=COLS)
        except Exception as e:  # noqa: BLE001
            new, kind = pd.DataFrame(columns=COLS), f"{kind}; read failed ({e.__class__.__name__})"
        mine = old[old["source"] == src["id"]]
        d = compare(mine, new)
        dates = [x for x in mine["as_of"].dropna().astype(str).str[:10] if x[:2] == "20" and x != ingest]
        terms = src.get("terms") or "none stated"
        out.append(f"| {src['id']} | {ingest if len(mine) else 'never'} | {max(dates, default='no dates')} | {when or 'unknown'} | {kind} "
                   f"| {d['rows']} ({d['models']}) | {d['new_rows']} | {len(d['new_models'])} | {d['changed']} | {d['gone']} | {terms} |")
        if d["new_models"] and len(mine):
            added.append(f"- **{src['id']}**: " + ", ".join(d["new_models"][:60]))
    out += ["\n## Models only the live version has\n", *(added or ["None."])]
    (ROOT / "docs/reports/source_dates.md").write_text("\n".join(out) + "\n")
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
