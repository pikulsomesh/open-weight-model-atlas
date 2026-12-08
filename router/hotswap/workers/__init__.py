"""Model workers. Every loaded model is one OS process, so unloading returns its memory at once.

Common interface:
  start() -> float          load the model, return seconds until ready
  run(req: dict) -> dict    one step; returns {"text"?, "path"?, "ttft_s"?, "run_s", ...}
  stop()
  rss_gb() -> float | None  resident set of the worker process tree
  files() -> list[str]      model files on disk (for page-cache prefetch)
"""
from __future__ import annotations

from ..kit import ModelSpec


def make_launcher(mode: str, **kw):
    """mode: real | mock | sim. Returns spec -> worker."""
    if mode == "real":
        from .llama import LlamaWorker
        from .py import PyWorker

        def launch(spec: ModelSpec):
            if spec.runtime == "llama":
                return LlamaWorker(spec, **kw)
            return PyWorker(spec, **kw)
        return launch
    from .mock import MockWorker, PageCache
    cache = kw.pop("page_cache", None) or PageCache(kw.pop("cache_gb", 8.0))
    sleep = mode == "mock"
    return lambda spec: MockWorker(spec, cache=cache, sleep=sleep, **kw)
