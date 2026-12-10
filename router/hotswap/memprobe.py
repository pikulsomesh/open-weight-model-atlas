"""Resident-set sampler for the engine process and every child (model workers)."""
from __future__ import annotations

import threading
import time


def tree_rss_gb(pid: int | None = None) -> float:
    import psutil
    try:
        p = psutil.Process(pid)
        procs = [p] + p.children(recursive=True)
    except Exception:  # noqa: BLE001
        return 0.0
    tot = 0
    for x in procs:
        try:
            tot += x.memory_info().rss
        except Exception:  # noqa: BLE001
            pass
    return tot / 1e9


class RssSampler:
    """Samples the process-tree RSS at `hz` in a thread. peak()/reset() bracket a turn."""

    def __init__(self, hz: float = 10.0):
        self.dt = 1.0 / hz
        self._peak = 0.0
        self._stop = threading.Event()
        self._th = threading.Thread(target=self._loop, daemon=True)
        self.available_min_gb = None

    def _loop(self):
        import psutil
        while not self._stop.is_set():
            r = tree_rss_gb()
            self._peak = max(self._peak, r)
            a = psutil.virtual_memory().available / 1e9
            self.available_min_gb = a if self.available_min_gb is None else min(self.available_min_gb, a)
            time.sleep(self.dt)

    def start(self) -> RssSampler:
        self._th.start()
        return self

    def peak(self) -> float:
        return self._peak

    def reset(self) -> None:
        self._peak = tree_rss_gb()
        self.available_min_gb = None

    def stop(self) -> None:
        self._stop.set()
