"""Leaderboard adapters -> raw/benchmarks_*.parquet in the common long format (model_id, source, benchmark, metric, value, higher_is_better, as_of, url).

Status: stub. Implemented in Phase 3 of the plan (docs/project-knowledge/00_plan.md).
"""
from __future__ import annotations

import sys


def main() -> int:
    print("pipeline.ingest_benchmarks: not implemented yet (Phase 3).", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
