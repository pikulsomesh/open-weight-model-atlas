"""OpenAlex (+ arXiv, optional Semantic Scholar) -> raw/papers.csv.

Status: stub. Implemented in Phase 2 (see 00_plan.md).
"""
from __future__ import annotations

import sys

from pipeline._env import get_key


def main() -> int:
    key = get_key("OPENALEX_API_KEY")
    mailto = get_key("OPENALEX_MAILTO")
    print(f"pipeline.ingest_openalex: not implemented yet (Phase 2); "
          f"key={'set' if key else 'none'}, mailto={'set' if mailto else 'none'}.",
          file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
