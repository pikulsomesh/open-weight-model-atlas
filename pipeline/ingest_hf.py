"""HF Hub API -> raw/models.parquet.

Status: stub. Implemented in Phase 3 (see 00_plan.md). Shows the key-handling
pattern every ingest script follows: optional token, no-key fallback.
"""
from __future__ import annotations

import sys

from pipeline._env import get_key


def main() -> int:
    token = get_key("HF_TOKEN")  # None -> anonymous Hub API
    mode = "authenticated" if token else "anonymous"
    print(f"pipeline.ingest_hf: not implemented yet (Phase 3); would run {mode}.",
          file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
