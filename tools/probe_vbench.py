"""Find where the VBench leaderboard's numbers can be read anonymously (run on Actions: the cloud
sandbox cannot reach huggingface.co). Prints shapes and two sample rows only, never the table.
No credentials are sent."""
import json

import requests

URLS = [
    "https://huggingface.co/api/datasets/Vchitect/vbench_leaderboard_submission",
    "https://huggingface.co/datasets/Vchitect/vbench_leaderboard_submission/resolve/main/results.csv",
    "https://huggingface.co/api/spaces/Vchitect/VBench_Leaderboard",
    "https://huggingface.co/api/spaces/Vchitect/VBench_Leaderboard_backup",
    "https://vchitect-vbench-leaderboard.hf.space/config",
    "https://vchitect-vbench-leaderboard.hf.space/gradio_api/info",
    "https://vchitect-vbench-leaderboard-backup.hf.space/config",
]

for u in URLS:
    try:
        r = requests.get(u, timeout=60)
    except Exception as e:  # noqa: BLE001
        print(u, "ERR", e)
        continue
    print(u, r.status_code, len(r.content), r.headers.get("content-type"))
    if not r.ok:
        continue
    if u.endswith("/config"):
        for c in r.json().get("components", []):
            if c.get("type") == "dataframe":
                props = c.get("props") or {}
                v = props.get("value") or {}
                data = v.get("data") or []
                print("  dataframe", c.get("id"), props.get("label"), "rows", len(data), "headers", v.get("headers"))
                for row in data[:2]:
                    print("   sample", json.dumps(row)[:400])
    elif "/api/" in u:
        j = r.json()
        print("  files", [s.get("rfilename") for s in j.get("siblings", [])][:60],
              "private", j.get("private"), "gated", j.get("gated"))
