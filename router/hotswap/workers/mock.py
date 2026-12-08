"""Mock workers: no model files. Used by tests, by the kit UI offline (`--mock`), and by the
trace simulator. Load time = warm if the model's files are in the simulated page cache, else cold.
"""
from __future__ import annotations

import time
from collections import OrderedDict

from ..kit import ModelSpec


class PageCache:
    """LRU model of the OS page cache: model files up to a capacity (RAM not committed to
    processes; `capacity_fn` makes it shrink as models load). Coarse on purpose: a model's files
    are cached or not. With a clock, a prefetch (`warm`) completes after disk_gb / read_gbps
    seconds (ASSUMPTION: 0.4 GB/s cold read), so a short step cannot hide a long read."""

    def __init__(self, capacity_gb: float, clock=None, read_gbps: float = 0.4):
        self.capacity = capacity_gb
        self.capacity_fn = None
        self.clock, self.read_gbps = clock, read_gbps
        self.files: OrderedDict[str, float] = OrderedDict()
        self.ready_at: dict[str, float] = {}

    def disk_gb(self, spec: ModelSpec) -> float:
        return float(spec.opts.get("disk_gb", spec.mem_gb * 0.8))

    def _cap(self) -> float:
        return max(0.5, self.capacity_fn()) if self.capacity_fn else self.capacity

    def _insert(self, spec: ModelSpec, ready: float) -> None:
        self.files.pop(spec.key, None)
        self.files[spec.key] = self.disk_gb(spec)
        self.ready_at[spec.key] = ready
        while sum(self.files.values()) > self._cap() and len(self.files) > 1:
            k, _ = self.files.popitem(last=False)
            self.ready_at.pop(k, None)

    def touch(self, spec: ModelSpec) -> bool:
        """A load reads the model's files; True if they were already (fully) cached."""
        now = self.clock() if self.clock else 0.0
        hit = spec.key in self.files and self.ready_at.get(spec.key, 0.0) <= now
        self._insert(spec, now)
        return hit

    def warm(self, spec: ModelSpec) -> None:
        """Background prefetch into the cache."""
        if spec.key in self.files:
            self.files.move_to_end(spec.key)
            return
        now = self.clock() if self.clock else 0.0
        self._insert(spec, now + self.disk_gb(spec) / self.read_gbps)

    def contains(self, key: str) -> bool:
        return key in self.files


class MockWorker:
    def __init__(self, spec: ModelSpec, cache: PageCache, sleep: bool = True, speed: float = 1.0, **_):
        self.spec, self.cache, self.sleep, self.speed = spec, cache, sleep, speed
        self.was_warm = None
        self.alive = False

    def _wait(self, s: float) -> float:
        s *= self.speed
        if self.sleep:
            time.sleep(s)
        return s

    def start(self) -> float:
        self.was_warm = self.cache.touch(self.spec)
        self.alive = True
        return self._wait(self.spec.load_warm_s if self.was_warm else self.spec.load_cold_s)

    def run(self, req: dict) -> dict:
        assert self.alive, f"{self.spec.key} not loaded"
        run_s = self._wait(self.spec.run_s)
        out = {"run_s": run_s, "ttft_s": min(run_s, 0.5) if self.spec.runtime == "llama" else None}
        prompt = req.get("prompt") or req.get("text") or ""
        if req.get("messages"):
            prompt = req["messages"][-1]["content"]
            if isinstance(prompt, list):
                prompt = " ".join(p.get("text", "") for p in prompt if isinstance(p, dict))
        if req.get("out"):
            open(req["out"], "wb").write(f"mock {self.spec.key}: {prompt[:200]}".encode())
            out["path"] = req["out"]
        else:
            last = [x for x in str(prompt).strip().split("\n") if x.strip()][-1:] or [""]
            out["text"] = f"[mock {self.spec.key}] reply to: {last[0][:160]}"
        return out

    def stop(self) -> None:
        self.alive = False

    def rss_gb(self) -> float:
        return self.spec.mem_gb if self.alive else 0.0

    def files(self) -> list[str]:
        return []

    def warm(self) -> None:
        self.cache.warm(self.spec)
