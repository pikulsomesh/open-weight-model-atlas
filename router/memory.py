"""Free-memory probe and memory-aware choice along a sub-area's fallback chain."""
from __future__ import annotations

from dataclasses import dataclass

import psutil

from .tree import Candidate


def available_gb() -> float:
    """Memory the OS says can be given to a new process now (psutil 'available')."""
    return psutil.virtual_memory().available / 1e9


@dataclass
class Choice:
    candidate: Candidate | None
    reason: str
    skipped: list[tuple[str, str]]


def choose(chain: list[Candidate], free_gb: float, reserve_gb: float,
           prefer_large: bool = False) -> Choice:
    """Walk the chain best-first; return the first model that fits in free memory.

    prefer_large: for 'hard' prompts, try candidates in descending memory order first
    (a larger fallback can be the better answer when it fits). Ties keep chain order.
    """
    budget = free_gb - reserve_gb
    order = sorted(chain, key=lambda c: -c.est_mem_gb) if prefer_large else chain
    skipped = []
    for c in order:
        if c.est_mem_gb <= budget:
            return Choice(c, f"fits: needs ~{c.est_mem_gb:.1f} GB, {budget:.1f} GB usable", skipped)
        skipped.append((c.key, f"needs ~{c.est_mem_gb:.1f} GB > {budget:.1f} GB usable"))
    return Choice(None, "no candidate fits in free memory", skipped)
