"""Map leaderboard model names to HF repo ids, conservatively.

Inputs : raw/benchmarks.parquet, raw/models.parquet, curated/match_review.csv (decisions)
Outputs: raw/benchmarks_matched.parquet (rows with a resolved model_id + confidence),
         curated/match_review.csv (low-confidence proposals awaiting ACCEPT/REJECT/FIX).

Confidence ladder (only >= matching.auto_accept in config/pipeline.yaml is used unreviewed):
  1.00  the source keys rows by HF id, or links the HF repo, and the id is in the inventory
  0.95  normalized display name equals one inventory repo name (unique)
  0.90  equal after dropping a chat suffix (-instruct/-chat/-it/-hf) and the repo is a chat model
  0.70  several inventory repos share the name -> most-downloaded proposed, needs review
  0.40-0.69  fuzzy match with identical size tokens -> needs review
Rules that always force review: quantization tokens in the source name (a leaderboard row
for an FP8/NVFP4 build is not the original weights), or a base (non-chat) repo proposed
for an arena row. Human decisions in match_review.csv always win:
  ACCEPT -> use proposed_model_id; FIX -> use fixed_model_id; REJECT -> drop.
"""
from __future__ import annotations

import csv
import difflib
import re
from collections import defaultdict

import pandas as pd

from pipeline.common import CURATED, RAW, load_config, log, parse_size_tokens

REVIEW = CURATED / "match_review.csv"
REVIEW_COLS = ["source", "source_model", "proposed_model_id", "confidence", "method", "reason",
               "decision", "fixed_model_id", "reviewer_note"]
CHAT_SUFFIX = re.compile(r"[-_. ]?(instruct|chat|it|hf|sft|dpo|rlhf)$")
QUANT_IN_NAME = re.compile(r"\b(fp8|nvfp4|fp4|int4|int8|awq|gptq|gguf|4bit|8bit|w4a16|w8a8)\b", re.I)
HF_LINK = re.compile(r"huggingface\.co/([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)")
EFFORT = re.compile(r"\s*\((?:[^)]*)\)\s*")


def key(name: str) -> str:
    n = EFFORT.sub(" ", name).strip().lower()
    n = n.split("/")[-1]
    return re.sub(r"[^a-z0-9.]+", "", n.replace("_", "-"))


def strip_chat(name: str) -> str:
    n = name.lower().split("/")[-1]
    prev = None
    while prev != n:
        prev = n
        n = CHAT_SUFFIX.sub("", n)
    return n


def load_decisions() -> dict[tuple[str, str], dict]:
    if not REVIEW.exists():
        return {}
    with REVIEW.open() as f:
        return {(r["source"], r["source_model"]): r for r in csv.DictReader(f)}


def main() -> int:
    cfg = load_config("pipeline.yaml")["matching"]
    bdf = pd.read_parquet(RAW / "benchmarks.parquet")
    mdf = pd.read_parquet(RAW / "models.parquet")
    sources = {s["id"]: s for s in load_config("sources.yaml")["sources"]}

    ids = {m.lower(): m for m in mdf["model_id"]}
    downloads = dict(zip(mdf["model_id"], mdf["downloads"].fillna(0)))
    chat = dict(zip(mdf["model_id"], mdf["conversational"].fillna(False)))
    by_key: dict[str, list[str]] = defaultdict(list)
    by_stripped: dict[str, list[str]] = defaultdict(list)
    for mid in mdf["model_id"]:
        by_key[key(mid)].append(mid)
        by_stripped[key(strip_chat(mid))].append(mid)
    all_keys = list(by_key)

    decisions = load_decisions()
    resolved: dict[tuple[str, str], tuple[str | None, float, str, str]] = {}

    for (src_id, name), grp in bdf.groupby(["source", "source_model"], sort=False):
        hint = grp["match_hint"].dropna().astype(str)
        hint = hint.iloc[0] if len(hint) else None
        matching = sources.get(src_id, {}).get("matching", "name")
        arena = src_id == "lmarena"
        cand, conf, method, reason = None, 0.0, "none", ""

        link = None
        if hint:
            mm = HF_LINK.search(hint)
            link = mm.group(1) if mm else (hint if "/" in hint and " " not in hint else None)
        if link and link.lower() in ids:
            cand, conf, method = ids[link.lower()], 1.0, "hf_id" if matching == "hf_id" else "link"
        elif matching == "hf_id":
            cand, conf, method, reason = None, 0.0, "hf_id_not_in_inventory", "repo not in inventory"
        else:
            k = key(name)
            exact = by_key.get(k, [])
            stripped = [c for c in by_stripped.get(key(strip_chat(EFFORT.sub(" ", name).strip())), [])]
            if len(exact) == 1:
                cand, conf, method = exact[0], 0.95, "name_exact"
            elif len(exact) > 1:
                cand = max(exact, key=lambda c: downloads.get(c, 0))
                conf, method, reason = 0.7, "name_ambiguous", f"{len(exact)} repos share the name"
            elif stripped:
                chats = [c for c in stripped if chat.get(c)]
                pool = chats or stripped
                cand = max(pool, key=lambda c: downloads.get(c, 0))
                if len(pool) == 1 and chats:
                    conf, method = 0.9, "name_chat_suffix"
                else:
                    conf, method = 0.7, "name_chat_suffix_ambiguous"
                    reason = f"{len(pool)} candidates" if len(pool) > 1 else "candidate is not a chat model"
            else:
                close = difflib.get_close_matches(k, all_keys, n=3, cutoff=0.75)
                sizes = parse_size_tokens(name)
                for c in close:
                    for mid in by_key[c]:
                        if parse_size_tokens(mid) == sizes:
                            r = difflib.SequenceMatcher(None, k, c).ratio()
                            cand, conf, method = mid, round(max(0.4, min(0.69, r - 0.25)), 2), "fuzzy"
                            reason = f"fuzzy ratio {r:.2f}"
                            break
                    if cand:
                        break
        if cand and QUANT_IN_NAME.search(name):
            conf, reason = min(conf, 0.6), (reason + "; " if reason else "") + "quantized build named on leaderboard"
        if cand and arena and not chat.get(cand):
            conf, reason = min(conf, 0.6), (reason + "; " if reason else "") + "proposed repo is not a chat model"

        d = decisions.get((src_id, name))
        if d and d.get("decision"):
            dec = d["decision"].strip().upper()
            if dec == "ACCEPT" and d.get("proposed_model_id"):
                cand, conf, method = d["proposed_model_id"], 1.0, "human_accept"
            elif dec == "FIX" and d.get("fixed_model_id"):
                cand, conf, method = d["fixed_model_id"], 1.0, "human_fix"
            elif dec == "REJECT":
                cand, conf, method = None, 0.0, "human_reject"
        resolved[(src_id, name)] = (cand, conf, method, reason)

    # ---- outputs
    out = bdf.copy()
    res = out.apply(lambda r: resolved[(r["source"], r["source_model"])], axis=1, result_type="expand")
    out[["model_id", "match_confidence", "match_method", "match_reason"]] = res
    accepted = out[(out["match_confidence"] >= cfg["auto_accept"]) & out["model_id"].notna()]
    accepted.to_parquet(RAW / "benchmarks_matched.parquet", index=False)

    rows = []
    for (src_id, name), (cand, conf, method, reason) in resolved.items():
        prev = decisions.get((src_id, name), {})
        if prev.get("decision"):
            rows.append({c: prev.get(c, "") for c in REVIEW_COLS})
            continue
        if cand and cfg["review_min"] <= conf < cfg["auto_accept"]:
            rows.append({"source": src_id, "source_model": name, "proposed_model_id": cand,
                         "confidence": conf, "method": method, "reason": reason,
                         "decision": "", "fixed_model_id": "", "reviewer_note": ""})
    rows.sort(key=lambda r: (r["decision"] != "", r["source"], -float(r["confidence"] or 0)))
    with REVIEW.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=REVIEW_COLS)
        w.writeheader()
        w.writerows(rows)

    n_src = len(resolved)
    n_ok = sum(1 for v in resolved.values() if v[0] and v[1] >= cfg["auto_accept"])
    n_rev = sum(1 for r in rows if not r["decision"])
    log(f"match_models: {n_src} source names -> {n_ok} auto-matched, {n_rev} for review, "
        f"{n_src - n_ok - n_rev} unmatched")
    unmatched = sorted(f"{s}:{n}" for (s, n), v in resolved.items() if not v[0])
    (RAW / "unmatched.txt").write_text("\n".join(unmatched) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
