"""Shared helpers for the quality harness: result rows, bootstrap CIs, data manifests.

Every number written here is MEASURED evidence produced on a GitHub-hosted runner (or a
community machine, flagged in `extra.measured_by`). Rows use the pipeline's long benchmark
format (pipeline/ingest_benchmarks.py COLS) so data-build ingests them via the
`atlas_measured` source.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import platform
import random
import sys
import time
import traceback
from pathlib import Path
from typing import Callable, Sequence

HERE = Path(__file__).resolve().parent
REPO = HERE.parent

# Same order as pipeline/ingest_benchmarks.py COLS.
LONG_COLS = ["source", "source_model", "match_hint", "metric", "value", "unit", "higher_is_better",
             "settings", "as_of", "url", "evidence_level", "extra", "license_hint"]

SOURCE_ID = "atlas_measured"
N_BOOT = 1000


def today() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")


def run_url() -> str:
    s, r, i = (os.environ.get(k) for k in ("GITHUB_SERVER_URL", "GITHUB_REPOSITORY", "GITHUB_RUN_ID"))
    return f"{s}/{r}/actions/runs/{i}" if s and r and i else "local"


def machine_id() -> str:
    if os.environ.get("ATLAS_MACHINE_ID"):
        return os.environ["ATLAS_MACHINE_ID"]
    if os.environ.get("GITHUB_ACTIONS") == "true":
        arch = platform.machine().lower()
        osn = platform.system().lower()
        if osn == "linux":
            return "gh_ubuntu_arm64_4c" if arch in ("aarch64", "arm64") else "gh_ubuntu_x64_4c"
        if osn == "darwin":
            return "gh_macos_arm64"
    return "local"


def bootstrap_ci(n_items: int, stat: Callable[[Sequence[int]], float], n_boot: int = N_BOOT,
                 seed: int = 0, alpha: float = 0.05) -> list[float]:
    """Percentile bootstrap over items (utterances, queries, images, prompts).
    `stat` receives a list of item indices (with repeats) and returns the statistic."""
    if n_items < 2:
        return []
    rng = random.Random(seed)
    vals = sorted(stat([rng.randrange(n_items) for _ in range(n_items)]) for _ in range(n_boot))
    lo = vals[int(alpha / 2 * n_boot)]
    hi = vals[min(n_boot - 1, int((1 - alpha / 2) * n_boot))]
    return [lo, hi]


def mean_ci(values: Sequence[float], seed: int = 0) -> tuple[float, list[float]]:
    vals = list(values)
    m = sum(vals) / len(vals) if vals else float("nan")
    ci = bootstrap_ci(len(vals), lambda idx: sum(vals[i] for i in idx) / len(idx), seed=seed)
    return m, ci


def seeded_sample(keys: Sequence[str], n: int, seed: int = 0) -> list[str]:
    """Deterministic sample independent of input order: sort, then random.Random(seed)."""
    ks = sorted(keys)
    if n >= len(ks):
        return ks
    return sorted(random.Random(seed).sample(ks, n))


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def env_versions(pkgs: Sequence[str]) -> dict:
    from importlib.metadata import PackageNotFoundError, version

    out = {"python": platform.python_version()}
    for p in pkgs:
        try:
            out[p] = version(p)
        except PackageNotFoundError:
            pass
    return out


class Result:
    """Collects rows for one job and rewrites the JSON after every row, so a timeout
    or crash keeps what finished. Layout:
    {"task", "model_id", "rows": [long-format dicts], "items": {record_id: {...}},
     "errors": [...], "anchors": [...], "env": {...}}"""

    def __init__(self, out: str | Path, task: str, model_id: str):
        self.path = Path(out)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.data = {"task": task, "model_id": model_id, "run_url": run_url(),
                     "machine_id": machine_id(), "started": time.time(),
                     "rows": [], "items": {}, "errors": [], "anchors": [], "env": {}}
        self.flush()

    def flush(self) -> None:
        self.data["updated"] = time.time()
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.data, indent=1, default=float))
        tmp.replace(self.path)

    def add(self, *, model_id: str, metric: str, value: float, unit: str, higher_is_better: bool,
            settings: str, n: int, ci95: list[float], record_id: str, precision: str,
            extra: dict | None = None, items: list | None = None) -> None:
        row = make_row(model_id=model_id, metric=metric, value=value, unit=unit, higher_is_better=higher_is_better,
                       settings=settings, n=n, ci95=ci95, record_id=record_id, precision=precision, extra=extra,
                       machine=self.data["machine_id"], url=run_url())
        self.data["rows"].append(row)
        if items is not None:
            self.data["items"].setdefault(record_id, {})[metric] = items
        print("RESULT", json.dumps({"record_id": record_id, "metric": metric,
                                    "value": row["value"], "ci95": json.loads(row["extra"])["ci95"], "n": n}), flush=True)
        self.flush()

    def partial(self, **kw) -> None:
        """One item shard of a model that is too slow for one job: per-item scores only. quality/merge.py
        turns a complete set of shards into the same rows a single job would have written."""
        self.data.setdefault("partials", []).append(kw)
        print("PARTIAL", json.dumps({k: v for k, v in kw.items() if k != "per_item"}, default=float), flush=True)
        self.flush()

    def anchor(self, **kw) -> None:
        self.data["anchors"].append(kw)
        print("ANCHOR", json.dumps(kw, default=float), flush=True)
        self.flush()

    def error(self, where: str, exc: BaseException) -> None:
        tb = traceback.format_exc(limit=6)
        self.data["errors"].append({"where": where, "error": f"{exc.__class__.__name__}: {exc}"[:800],
                                    "traceback": tb[-3000:]})
        print(f"ERROR {where}: {exc.__class__.__name__}: {exc}", file=sys.stderr, flush=True)
        print(tb, file=sys.stderr, flush=True)
        self.flush()


def make_row(*, model_id: str, metric: str, value: float, unit: str, higher_is_better: bool, settings: str,
             n: int, ci95: list[float], record_id: str, precision: str, extra: dict | None, machine: str,
             url: str, measured_by: str | None = None) -> dict:
    """One long-format row (pipeline/ingest_benchmarks.py COLS)."""
    ex = {"n": n, "ci95": [round(c, 6) for c in ci95], "machine_id": machine,
          "record_id": record_id, "precision": precision, "measured_by": measured_by or (
              "project" if os.environ.get("GITHUB_ACTIONS") == "true" else "community")}
    ex.update(extra or {})
    return {"source": SOURCE_ID, "source_model": model_id, "match_hint": model_id,
            "metric": metric, "value": round(float(value), 6), "unit": unit,
            "higher_is_better": bool(higher_is_better), "settings": settings,
            "as_of": today(), "url": url, "evidence_level": "MEASURED",
            "extra": json.dumps(ex, sort_keys=True), "license_hint": None}


def quant_extra(fn, precision: str) -> dict:
    """Row extras of a quantized-file backend (quality/gguf.py): which files ran. Empty for PyTorch handlers."""
    files = getattr(fn, "files", None)
    return {"weights_quant": precision, "weight_files": files, **getattr(fn, "stats", {})} if files else {}


def load_manifest(data_dir: Path) -> dict:
    return json.loads((Path(data_dir) / "manifest.json").read_text())


def torch_setup(threads: int | None = None):
    import torch

    torch.set_num_threads(threads or os.cpu_count() or 1)
    torch.manual_seed(0)
    return torch


def int8_dynamic(model):
    """PyTorch dynamic INT8 quantization of nn.Linear layers: the atlas's
    `<model_id>::torch-int8-dynamic` variant (same recipe as the speed harness)."""
    import torch

    # in place: some wrappers (sentence-transformers CrossEncoder) break if the module is reassigned
    torch.ao.quantization.quantize_dynamic(model, {torch.nn.Linear}, dtype=torch.qint8, inplace=True)
    return model
