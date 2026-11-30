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
        for n in z.namelist()[:60]:
            print("  zip:", n)
        continue
    if url.endswith(".parquet") and r.ok:
        import pandas as pd
        df = pd.read_parquet(io.BytesIO(body))
        print(df.dtypes.to_string())
        print(df.head(3).T.to_string()[:4000])
        continue
    txt = body[:6000].decode("utf-8", "replace")
    try:
        j = r.json()
        txt = json.dumps(j, indent=1)[:6000]
    except Exception:  # noqa: BLE001
        pass
    print(txt)
