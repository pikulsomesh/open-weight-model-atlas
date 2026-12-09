"""WER with the Whisper English text normalizer (the Open ASR Leaderboard convention)."""
from __future__ import annotations

from functools import lru_cache


@lru_cache(maxsize=1)
def _norm():
    try:
        from whisper_normalizer.english import EnglishTextNormalizer

        return EnglishTextNormalizer()
    except ImportError:  # minimal fallback for unit tests; CI always installs whisper-normalizer
        import re

        return lambda s: re.sub(r"\s+", " ", re.sub(r"[^a-z0-9' ]", " ", s.lower())).strip()


def normalize(s: str) -> str:
    return _norm()(s or "")


def word_errors(ref: str, hyp: str) -> tuple[int, int]:
    """(edit operations, reference words) after normalization."""
    r, h = normalize(ref).split(), normalize(hyp).split()
    if not r:
        return len(h), 0
    prev = list(range(len(h) + 1))
    for i, rw in enumerate(r, 1):
        cur = [i] + [0] * len(h)
        for j, hw in enumerate(h, 1):
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (rw != hw))
        prev = cur
    return prev[-1], len(r)


def corpus_wer(pairs: list[tuple[int, int]], idx=None) -> float:
    idx = range(len(pairs)) if idx is None else idx
    e = sum(pairs[i][0] for i in idx)
    n = sum(pairs[i][1] for i in idx)
    return e / n if n else float("nan")
