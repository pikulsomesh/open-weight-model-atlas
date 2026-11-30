"""Read API keys from the environment, never from code.

Every key is optional at runtime: when it is missing the caller falls back to the
service's no-key tier and a warning is printed once. Keys live in a git-ignored
.env file locally and in GitHub Actions secrets in CI (see .env.example).
"""
from __future__ import annotations

import os
import warnings
from pathlib import Path

KNOWN_KEYS = {
    "OPENALEX_API_KEY": "OpenAlex: falling back to the anonymous pool (lower limits).",
    "OPENALEX_MAILTO": "OpenAlex: no mailto set; requests will not join the polite pool.",
    "HF_TOKEN": "Hugging Face: anonymous Hub API (lower rate limits, no gated cards).",
    "GH_TOKEN": "GitHub: unauthenticated REST API (low hourly limit).",
    "S2_API_KEY": "Semantic Scholar: using the shared public rate-limited pool.",
    "AA_API_KEY": "Artificial Analysis: no key; this source will be skipped.",
}

_warned: set[str] = set()


def load_dotenv(path: str | Path = ".env") -> None:
    """Minimal .env loader (no extra dependency). Existing env vars win."""
    p = Path(path)
    if not p.is_file():
        return
    for line in p.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def get_key(name: str) -> str | None:
    """Return the env value or None, warning once about the no-key fallback."""
    load_dotenv()
    value = os.environ.get(name) or None
    if value is None and name not in _warned:
        _warned.add(name)
        warnings.warn(f"{name} not set. {KNOWN_KEYS.get(name, 'Using no-key fallback.')}",
                      stacklevel=2)
    return value
