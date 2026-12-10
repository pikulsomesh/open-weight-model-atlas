"""Turn a commit message tag into the hotswap-bench job matrix.

  [hotswap set=smoke]                       1 session per template, default config, profile x1
  [hotswap set=memory shards=3]             handoff strategies none/last/full/packet (cost+warm, rules planner)
  [hotswap set=policies shards=3]           cold, lru1, cost (no prefetch), cost+preload (packet memory)
  [hotswap set=planner shards=3]            LLM planner end to end (packet, cost+warm)
  [hotswap set=memory,policies,profile]     several sets; `profile` = per-model swap cost (3 repeats)
  [hotswap set=plans]                       held-out planner test on m&m's (rules, embed, LLM planner)
  [hotswap rescore=<run_id> parts=9]       re-score that run's session artifacts in parallel parts (no new runs)
  extra: limit=N (sessions per shard), only=T1,T2 (templates)
"""
from __future__ import annotations

import json
import os
import re
import sys

SETS = {
    "smoke": [("cost", "warm", "packet", "rules")],
    "memory": [("cost", "warm", m, "rules") for m in ("none", "last", "full", "packet")],
    "policies": [("cold", "none", "packet", "rules"), ("lru1", "none", "packet", "rules"),
                 ("cost", "none", "packet", "rules"), ("cost", "preload", "packet", "rules")],
    "planner": [("cost", "warm", "packet", "llm")],
}


def main():
    msg = os.environ.get("MSG", "") or ""
    m = re.search(r"\[hotswap([^\]]*)\]", msg)
    opts = dict(re.findall(r"(\w+)=([\w,./-]+)", m.group(1))) if m else {}
    for k in ("set", "shards", "limit", "only"):
        if os.environ.get(f"IN_{k.upper()}"):
            opts[k] = os.environ[f"IN_{k.upper()}"]
    sets = (opts.get("set") or "smoke").split(",")
    smoke = "smoke" in sets
    shards = 1 if smoke else int(opts.get("shards", 3))
    limit = opts.get("limit", "6" if smoke else "0")
    only = opts.get("only", "")
    seen, inc = set(), []
    for s in sets:
        for c in SETS.get(s, []):
            if c in seen:
                continue
            seen.add(c)
            for k in range(1, shards + 1):
                inc.append({"policy": c[0], "prefetch": c[1], "memory": c[2], "planner": c[3],
                            "shard": f"{k}/{shards}", "tag": f"{c[0]}-{c[1]}-{c[2]}-{c[3]}-s{k}of{shards}"})
    rescore = opts.get("rescore", "")
    if rescore:
        inc = []
        sets = []
    parts = int(opts.get("parts", 9))
    out = {"rescore": rescore, "parts": json.dumps([f"{k}/{parts}" for k in range(1, parts + 1)]),
           "matrix": json.dumps({"include": inc}), "has_runs": "true" if inc else "false",
           "profile": "true" if ("profile" in sets or (smoke and not rescore)) else "false",
           "repeats": "1" if smoke else "3", "limit": limit, "only": only,
           "per_template": "1" if smoke else "0", "plans": "true" if ("plans" in sets or (smoke and not rescore)) else "false"}
    with open(os.environ.get("GITHUB_OUTPUT", "/dev/stdout"), "a") as f:
        for k, v in out.items():
            f.write(f"{k}={v}\n")
    print(json.dumps(out, indent=1), file=sys.stderr)


if __name__ == "__main__":
    main()
