"""Print status and a short sample for each candidate data source.

Used from CI (where the Hub and leaderboards are reachable) to check endpoint
shapes before an adapter is written. Read-only, no keys.
"""
import io
import json
import sys
import zipfile

import requests

URLS = sys.argv[1:]
H = {"User-Agent": "open-model-atlas-probe/0.1"}

for url in URLS:
    member = None
    if "#" in url:
        url, member = url.split("#", 1)
    print("=" * 100)
    print("URL", url)
    try:
        r = requests.get(url, headers=H, timeout=60)
    except Exception as e:  # noqa: BLE001
        print("ERR", e)
        continue
    print("STATUS", r.status_code, "BYTES", len(r.content), "TYPE", r.headers.get("content-type"))
    body = r.content
    if url.endswith(".zip") and r.ok:
        z = zipfile.ZipFile(io.BytesIO(body))
        if member:
            for m in member.split(","):
                print("--- member", m)
                print(z.read(m)[:2500].decode("utf-8", "replace"))
            continue
        for n in z.namelist()[:200]:
            print("  zip:", n)
        continue
    if (url.endswith(".parquet") or "/parquet/" in url) and r.ok:
        import pandas as pd
        df = pd.read_parquet(io.BytesIO(body))
        print(df.dtypes.to_string())
        print("ROWS", len(df))
        print(df.head(3).T.to_string()[:4000])
        for c in ("license", "organization", "category", "task_name"):
            if c in df.columns:
                print(c, df[c].value_counts().head(40).to_dict())
        if "model_name" in df.columns:
            print("MODELS", list(df["model_name"].drop_duplicates()[:300]))
        continue
    txt = body[:6000].decode("utf-8", "replace")
    try:
        j = r.json()
        txt = json.dumps(j, indent=1)[:6000]
        if member == "keys" and isinstance(j, dict):
            txt = "TOP KEYS: " + str(list(j)[:50])
            for k, v in j.items():
                if isinstance(v, dict):
                    ks = list(v)
                    txt += f"\n{k}: {len(ks)} keys, first: {ks[:5]}"
                    first = v[ks[0]] if ks else None
                    if isinstance(first, dict):
                        txt += f"\n  first entry keys: {list(first)[:80]}"
                        txt += "\n  " + json.dumps(first)[:3000]
                elif isinstance(v, list):
                    txt += f"\n{k}: list len {len(v)} first: {json.dumps(v[:2])[:800]}"
                    if v and isinstance(v[0], dict) and "model" in v[0]:
                        txt += "\n  models: " + str(sorted({x.get('model') for x in v})[:400])
    except Exception:  # noqa: BLE001
        pass
    print(txt)
