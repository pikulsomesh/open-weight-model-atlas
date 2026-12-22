"""Shared helpers: paths, config loading, a cached and polite HTTP client.

Every network call in the pipeline goes through `Http.get`, which
  * caches responses under cache/http/ (keyed by URL) so reruns are cheap,
  * retries on 429/5xx with exponential backoff and honours Retry-After,
  * spaces requests per host (min_interval_s) to stay inside no-key rate limits,
  * sends an optional bearer token (read from env via pipeline._env, never from code).
"""
from __future__ import annotations

import datetime as dt
import functools
import hashlib
import json
import re
import sys
import time
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

import requests
import yaml

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "config"
CURATED = ROOT / "curated"
RAW = ROOT / "raw"
CACHE = ROOT / "cache"
SITE_DATA = ROOT / "site" / "data"
KNOWLEDGE = ROOT / "docs" / "project-knowledge"

USER_AGENT = "open-model-atlas-pipeline/0.1 (+https://github.com/pikulsomesh/open-weight-model-atlas)"


def today() -> str:
    return dt.date.today().isoformat()


def raw_ingest_date(raw=None) -> str | None:
    """Date the raw snapshot's full ingest ran (raw/ingest_date.txt), or None if unknown.

    Many leaderboard adapters stamp a score with the ingest date when the source gives none, so a
    score whose as_of equals this date has no known evaluation date (rule R8). A live run rebuilds
    days later from the same raw snapshot, so comparing with today() alone is not enough."""
    p = (raw or RAW) / "ingest_date.txt"
    try:
        d = p.read_text().strip()[:10]
    except OSError:
        return None
    return d or None


def now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def log(msg: str) -> None:
    print(msg, file=sys.stderr, flush=True)


def load_yaml(path: Path) -> Any:
    return yaml.safe_load(path.read_text())


def load_config(name: str) -> Any:
    return load_yaml(CONFIG / name)


def taxonomy() -> dict:
    return load_config("taxonomy.yaml")


def sub_areas(scope: set[str] | None = None) -> dict[str, dict]:
    """sub-area id -> sub-area dict (with 'area' added). Retired sub-areas are left out
    unless asked for explicitly."""
    out: dict[str, dict] = {}
    for area in taxonomy()["areas"]:
        for sa in area["sub_areas"]:
            if scope and sa["scope"] not in scope:
                continue
            if not scope and sa["scope"] == "retired":
                continue
            out[sa["id"]] = {**sa, "area": area["id"]}
    return out


@functools.lru_cache(maxsize=1)   # size_band() runs several times per model; parsing the file each time took minutes
def edge_cfg() -> dict:
    return taxonomy().get("edge") or {"max_params": 4e9, "size_bands": []}


def size_band(params: float | None) -> str | None:
    """Edge size band id for a parameter count, or None above the edge bound / unknown."""
    if not params:
        return None
    for i, b in enumerate(edge_cfg()["size_bands"]):
        m = float(b["max_params"])
        if (params < m) if i == 0 else (params <= m):   # first band is "< 1B", the rest inclusive
            return b["id"]
    return None


def metric_index() -> dict[str, list[tuple[str, dict]]]:
    """metric id -> [(sub_area_id, metric dict), ...]."""
    idx: dict[str, list[tuple[str, dict]]] = {}
    for sid, sa in sub_areas().items():
        for m in sa.get("primary_metrics") or []:
            idx.setdefault(m["id"], []).append((sid, m))
    return idx


class Http:
    def __init__(self, token: str | None = None, min_interval_s: float = 0.25,
                 cache_dir: Path = CACHE / "http", max_age_s: float = 20 * 3600,
                 offline: bool = False) -> None:
        self.s = requests.Session()
        self.s.headers["User-Agent"] = USER_AGENT
        self.token = token
        self.min_interval_s = min_interval_s
        self.cache_dir = cache_dir
        self.max_age_s = max_age_s
        self.offline = offline
        self._last: dict[str, float] = {}
        self.calls = 0
        self.cache_hits = 0

    def _cache_path(self, url: str) -> Path:
        h = hashlib.sha256(url.encode()).hexdigest()[:32]
        return self.cache_dir / h[:2] / h

    def get(self, url: str, *, params: dict | None = None, auth: bool = True,
            binary: bool = False, allow_404: bool = True, timeout: int = 60,
            max_age_s: float | None = None) -> bytes | None:
        """Return the body (bytes) or None on 404/401/403 (gated) when allow_404."""
        if params:
            req = requests.Request("GET", url, params=params).prepare()
            url = req.url or url
        cp = self._cache_path(url)
        age = max_age_s if max_age_s is not None else self.max_age_s
        if cp.exists() and (self.offline or time.time() - cp.stat().st_mtime < age):
            self.cache_hits += 1
            body = cp.read_bytes()
            return None if body == b"\x00__MISSING__" else body
        if self.offline:
            return None
        host = urlparse(url).netloc
        headers = {}
        if auth and self.token and host.endswith("huggingface.co"):
            headers["Authorization"] = f"Bearer {self.token}"
        delay = 2.0
        for attempt in range(6):
            wait = self.min_interval_s - (time.time() - self._last.get(host, 0))
            if wait > 0:
                time.sleep(wait)
            self._last[host] = time.time()
            self.calls += 1
            try:
                r = self.s.get(url, headers=headers, timeout=timeout)
            except requests.RequestException as e:
                log(f"http: {e.__class__.__name__} on {url}; retry {attempt + 1}")
                time.sleep(delay)
                delay *= 2
                continue
            if r.status_code == 200:
                cp.parent.mkdir(parents=True, exist_ok=True)
                cp.write_bytes(r.content)
                return r.content
            if r.status_code in (401, 403, 404) and allow_404:
                cp.parent.mkdir(parents=True, exist_ok=True)
                cp.write_bytes(b"\x00__MISSING__")
                return None
            if r.status_code == 429 or r.status_code >= 500:
                ra = r.headers.get("Retry-After")
                sleep_s = float(ra) if ra and ra.replace(".", "").isdigit() else delay
                log(f"http: {r.status_code} on {url}; sleeping {sleep_s:.0f}s")
                time.sleep(min(sleep_s, 300))
                delay *= 2
                continue
            log(f"http: {r.status_code} on {url}")
            return None
        log(f"http: giving up on {url}")
        return None

    def get_json(self, url: str, **kw: Any) -> Any:
        body = self.get(url, **kw)
        if body is None:
            return None
        try:
            return json.loads(body)
        except json.JSONDecodeError:
            return None


# ---------------------------------------------------------------- name helpers

SIZE_RE = re.compile(r"(?<![a-z0-9])(\d+(?:\.\d+)?)\s*([bm])(?![a-z0-9])", re.I)
QUANT_TOKENS = ("gguf", "awq", "gptq", "mlx", "exl2", "bnb", "4bit", "8bit", "int4", "int8",
                "fp8", "hqq", "q4", "q8", "nf4")


def parse_size_tokens(name: str) -> set[str]:
    """Return normalized size tokens such as {'7b'} or {'560m'} found in a name."""
    out = set()
    for num, unit in SIZE_RE.findall(name.replace("_", "-")):
        n = float(num)
        out.add(f"{n:g}{unit.lower()}")
    return out


def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9._-]+", "-", s.lower()).strip("-")


def none_nan(df):
    """Return a copy where NaN/NA cells are None (pandas >= 3 keeps NaN in object columns)."""
    return df.astype(object).where(df.notna(), None)


def write_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=1, ensure_ascii=False, sort_keys=False) + "\n")
