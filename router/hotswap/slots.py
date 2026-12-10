"""Slot manager: which models are resident, what to evict, what to prefetch.

Policies (docs/hotswap_design.md §3.3):
  cold    unload after every step (Ollama keep_alive=0)
  lru1    keep only the most recent model
  lru     keep what fits; evict least recently used
  group   at most one model per group (text / vision / speech / generation), then LRU
  cost    evict the lowest expected reload cost per GB:
          P(used within the next `horizon` steps) x reload time / size;
          P = 1 for steps still in the current plan, else a route-transition (Markov) estimate
  belady  offline oracle: evict the model whose next use is farthest (needs the full future)

Prefetch (any policy): `warm` reads the next model's files into the OS page cache in a
background thread (cold load -> warm load, no committed RAM); `preload` also starts the next
model's worker when it fits in spare budget without evicting anything.

The same class drives the real engine (wall clock, real workers) and the trace simulator
(virtual clock, mock workers), so simulated and measured policies cannot drift apart.
"""
from __future__ import annotations

import os
import threading
import time
from collections import defaultdict
from collections.abc import Callable
from dataclasses import dataclass, field

from .kit import Kit, ModelSpec

POLICIES = ("cold", "lru1", "lru", "group", "cost", "belady")
PREFETCH = ("none", "warm", "preload")


@dataclass
class Slot:
    key: str
    worker: object
    mem_gb: float
    loaded_at: float
    last_used: float
    uses: int = 0


@dataclass
class LoadInfo:
    key: str
    hit: bool                     # already resident
    load_s: float = 0.0
    warm: bool | None = None      # page cache warm at load time (when known)
    evicted: list[str] = field(default_factory=list)
    waited_preload_s: float = 0.0


class Markov:
    """Route -> next-route counts with add-one smoothing; persists across sessions."""

    def __init__(self):
        self.counts: dict[str, dict[str, float]] = defaultdict(lambda: defaultdict(float))

    def update(self, a: str | None, b: str) -> None:
        if a:
            self.counts[a][b] += 1

    def p_next(self, a: str | None, routes: list[str]) -> dict[str, float]:
        row = self.counts.get(a or "", {})
        tot = sum(row.values()) + len(routes)
        return {r: (row.get(r, 0.0) + 1.0) / tot for r in routes}


def warm_files(paths: list[str], chunk: int = 16 << 20, stop: threading.Event | None = None) -> float:
    """Read files into the OS page cache (posix_fadvise WILLNEED + sequential read)."""
    t0 = time.perf_counter()
    for p in paths:
        try:
            fd = os.open(p, os.O_RDONLY)
        except OSError:
            continue
        try:
            if hasattr(os, "posix_fadvise"):
                os.posix_fadvise(fd, 0, 0, os.POSIX_FADV_WILLNEED)
            while not (stop and stop.is_set()):
                if not os.read(fd, chunk):
                    break
        finally:
            os.close(fd)
    return time.perf_counter() - t0


class VirtualClock:
    """Simulation clock: worker start()/run() durations are added, not slept."""

    def __init__(self):
        self.t = 0.0

    def __call__(self) -> float:
        return self.t

    def advance(self, dt: float) -> None:
        self.t += max(0.0, dt)


class SlotManager:
    def __init__(self, kit: Kit, launcher: Callable[[ModelSpec], object], policy: str = "cost",
                 prefetch: str = "warm", horizon: int = 3, clock: Callable[[], float] = time.perf_counter,
                 markov: Markov | None = None, warm_fn: Callable[[ModelSpec], None] | None = None,
                 log: Callable[[str], None] | None = None):
        """clock: time.perf_counter for real runs, a VirtualClock for simulation (then load
        times returned by worker.start() advance the clock and preloads complete in virtual time)."""
        if policy not in POLICIES or prefetch not in PREFETCH:
            raise ValueError(f"policy {policy} / prefetch {prefetch}")
        self.kit, self.launcher, self.policy, self.prefetch = kit, launcher, policy, prefetch
        self.horizon, self.clock = horizon, clock
        self.markov = markov or Markov()
        self.slots: dict[str, Slot] = {}
        self.pinned: set[str] = set()
        self.warm_fn = warm_fn
        self.log = log or (lambda m: None)
        self._preloads: dict[str, threading.Thread] = {}
        self._reserved: dict[str, float] = {}       # memory booked by running preloads
        self._ready_at: dict[str, float] = {}       # virtual mode: when a preload finishes
        self.virtual = isinstance(clock, VirtualClock)
        self._lock = threading.RLock()
        self.last_route: str | None = None
        self.future: list[str] = []          # model keys known to come next (plan / oracle)

    # ------------------------------------------------------------ accounting
    @property
    def used_gb(self) -> float:
        return sum(s.mem_gb for k, s in self.slots.items() if k not in self.pinned) + sum(self._reserved.values())

    @property
    def free_gb(self) -> float:
        return self.kit.usable_gb - self.used_gb

    def resident(self) -> list[str]:
        return list(self.slots)

    # ------------------------------------------------------------ resident layer
    def pin(self, key: str) -> None:
        """Load and pin a model that is never evicted (the planner)."""
        spec = self.kit.models[key]
        w = self.launcher(spec)
        w.start()
        now = self.clock()
        self.slots[key] = Slot(key, w, spec.mem_gb, now, now)
        self.pinned.add(key)

    # ------------------------------------------------------------ eviction choice
    def _p_reuse(self, key: str) -> float:
        fut = self.future[: self.horizon]
        if key in fut:
            return 1.0
        spec = self.kit.models[key]
        routes = self.kit.all_routes()
        pn = self.markov.p_next(self.last_route, routes)
        p = sum(pn.get(r, 0) for r in routes if key in self._keys_for_route(r))
        _ = spec
        return min(1.0, p)

    def _keys_for_route(self, route: str) -> set[str]:
        out = set()
        for c in self.kit.chain(route)[:1]:
            out |= {s.key for s in self.kit.stages(c)}
        return out

    def _victim(self, need: str, protect: set[str]) -> str | None:
        cand = [k for k in self.slots if k not in self.pinned and k != need and k not in protect]
        if not cand:
            cand = [k for k in self.slots if k not in self.pinned and k != need]
        if not cand:
            return None
        if self.policy == "belady":
            def nxt(k):
                return self.future.index(k) if k in self.future else 10 ** 9
            return max(cand, key=lambda k: (nxt(k), -self.slots[k].last_used))
        if self.policy == "cost":
            def score(k):
                s = self.kit.models[k]
                return self._p_reuse(k) * s.load_cold_s / max(s.mem_gb, 0.1)
            return min(cand, key=lambda k: (score(k), self.slots[k].last_used))
        return min(cand, key=lambda k: self.slots[k].last_used)          # lru, lru1, group, cold

    def _evict(self, key: str) -> None:
        self._ready_at.pop(key, None)
        s = self.slots.pop(key)
        try:
            s.worker.stop()
        finally:
            self.log(f"evict {key} ({s.mem_gb:.1f} GB)")

    # ------------------------------------------------------------ main entry
    def ensure(self, key: str, protect: set[str] | None = None) -> tuple[object, LoadInfo]:
        """Make `key` resident, evicting by policy. Returns (worker, LoadInfo)."""
        protect = set(protect or ())
        waited = 0.0
        th = self._preloads.pop(key, None)
        if th is not None:                       # join outside the lock: the preload takes it to finish
            t0 = self.clock()
            th.join()
            waited = self.clock() - t0
        with self._lock:
            if key in self._ready_at:
                waited = max(0.0, self._ready_at.pop(key) - self.clock())
                self.clock.advance(waited)
            if key in self.slots:
                s = self.slots[key]
                s.last_used, s.uses = self.clock(), s.uses + 1
                return s.worker, LoadInfo(key, hit=True, waited_preload_s=waited)
            spec = self.kit.models[key]
            evicted = []
            if self.policy == "group":
                for k in [k for k in self.slots if k not in self.pinned and self.kit.models[k].group == spec.group]:
                    self._evict(k)
                    evicted.append(k)
            if self.policy == "lru1":
                for k in [k for k in self.slots if k not in self.pinned]:
                    self._evict(k)
                    evicted.append(k)
            while self.free_gb < spec.mem_gb:
                v = self._victim(key, protect)
                if v is None:
                    break
                self._evict(v)
                evicted.append(v)
            if self.free_gb < spec.mem_gb:
                self.log(f"over budget: {key} needs {spec.mem_gb:.1f} GB, {self.free_gb:.1f} GB free after evictions")
            w = self.launcher(spec)
            load_s = w.start()
            if self.virtual:
                self.clock.advance(load_s)
            now = self.clock()
            self.slots[key] = Slot(key, w, spec.mem_gb, now, now, 1)
            return w, LoadInfo(key, hit=False, load_s=load_s, warm=getattr(w, "was_warm", None), evicted=evicted)

    def after_step(self, key: str, route: str | None) -> None:
        """Called when a step finishes: policy-driven release + transition statistics."""
        if route:
            self.markov.update(self.last_route, route)
            self.last_route = route
        if self.policy == "cold" and key in self.slots and key not in self.pinned:
            self._evict(key)

    def set_future(self, keys: list[str]) -> None:
        self.future = list(keys)

    # ------------------------------------------------------------ prefetch
    def prefetch_next(self, key: str | None) -> str | None:
        """Start prefetching the next model while the current step runs. Returns what was done."""
        if not key or key in self.slots or self.prefetch == "none" or self.policy == "cold" and self.prefetch == "preload":
            return None
        spec = self.kit.models[key]
        if self.prefetch == "preload" and self.free_gb >= spec.mem_gb and key not in self._preloads:
            if self.virtual:
                w = self.launcher(spec)
                self._ready_at[key] = self.clock() + w.start()
                self.slots[key] = Slot(key, w, spec.mem_gb, self.clock(), self.clock())
                return f"preload:{key}"
            self._reserved[key] = spec.mem_gb        # booked now, so ensure() cannot double-book

            def run():
                try:
                    w = self.launcher(spec)
                    w.start()
                    with self._lock:
                        now = self.clock()
                        self.slots[key] = Slot(key, w, spec.mem_gb, now, now)
                finally:
                    self._reserved.pop(key, None)
            th = threading.Thread(target=run, daemon=True)
            self._preloads[key] = th
            th.start()
            return f"preload:{key}"
        if self.warm_fn is not None:
            if self.virtual:
                self.warm_fn(spec)
            else:
                threading.Thread(target=self.warm_fn, args=(spec,), daemon=True).start()
            return f"warm:{key}"
        return None

    def shutdown(self) -> None:
        for th in list(self._preloads.values()):
            th.join()
        self._preloads.clear()
        for k in list(self.slots):
            try:
                self.slots[k].worker.stop()
            except Exception:  # noqa: BLE001
                pass
        self.slots.clear()
        self.pinned.clear()
