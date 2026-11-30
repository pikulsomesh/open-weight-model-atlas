"""Bandwidth-based speed estimates per compute tier (config/compute_tiers.yaml). Always tagged ESTIMATED.

Status: stub. Implemented in Phase 3 of the plan (docs/project-knowledge/00_plan.md).
"""
from __future__ import annotations

import sys


def main() -> int:
    print("pipeline.estimate_speed: not implemented yet (Phase 3).", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
