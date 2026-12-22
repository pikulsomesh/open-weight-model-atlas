"""Per-item outputs of the Atlas quality harness, loaded as model x item matrices.

Source: data/measured/quality/items/*.jsonl.gz in the public repo (all values MEASURED).
Later runs partly re-export earlier rows (see docs), so the first occurrence of a record id is kept.
"""
import glob, gzip, json, os
from functools import lru_cache
from pathlib import Path
import numpy as np, pandas as pd

REPO = Path(os.environ.get("ATLAS_REPO", Path.home() / "atlas"))
FULL = {"original", "f32", "f16", "bf16"}          # unquantized precisions


@lru_cache
def rows(prefix):
    out = {}
    for f in sorted(glob.glob(str(REPO / f"data/measured/quality/items/{prefix}_*.jsonl.gz"))):
        for line in gzip.open(f, "rt"):
            r = json.loads(line)
            out.setdefault(r["record_id"], r)
    return out


def matrix(prefix, key, field, full_only=True, idf="id"):
    """DataFrame, rows = record ids, columns = item ids, values = field."""
    d = {}
    for rid, r in rows(prefix).items():
        if key not in r or rid.startswith("_"):
            continue
        if full_only and rid.split("::")[1] not in FULL:
            continue
        d[rid] = {(i.get("ds", ""), i[idf]) if "ds" in i else i[idf]: i[field] for i in r[key]}
    return pd.DataFrame(d).T


def asr(full_only=True):
    k = "librispeech_clean_wer"
    return (matrix("asr", k, "errors", full_only), matrix("asr", k, "words", full_only), matrix("asr", k, "hyp", full_only))


def asr_family(rid):
    s = rid.lower()
    if "whisper" in s: return "whisper"
    if any(x in s for x in ("wav2vec2", "hubert", "data2vec")): return "wav2vec2-type"
    if any(x in s for x in ("parakeet", "canary")): return "nemo"
    return "llm-based"
