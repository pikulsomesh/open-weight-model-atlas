"""Map leaderboard model names to HF repo ids, conservatively.

Inputs : raw/benchmarks.parquet, raw/models.parquet, curated/match_review.csv (decisions),
         curated/renamed_repos.yaml (old Hub id -> current id)
Outputs: raw/benchmarks_matched.parquet (rows with a resolved model_id + confidence),
         curated/match_review.csv (low-confidence proposals awaiting ACCEPT/REJECT/FIX).

Confidence ladder (only >= matching.auto_accept in config/pipeline.yaml is used unreviewed):
  1.00  the source keys rows by HF id, or links the HF repo, and the id is in the inventory
  0.95  normalized display name equals one inventory repo name (unique)
  0.90  equal after dropping a chat suffix (-instruct/-chat/-it/-hf) and the repo is a chat model
  0.70  several inventory repos share the name -> most-downloaded proposed, needs review
        (first settled, when it can be: copies by known re-uploaders are dropped, a source that also
        gives an exact version name picks its repo, and a name that says chat/instruct picks that repo)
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
import yaml

from pipeline.common import CURATED, RAW, load_config, log, sub_areas

REVIEW = CURATED / "match_review.csv"
REVIEW_COLS = ["source", "source_model", "proposed_model_id", "confidence", "method", "reason",
               "decision", "fixed_model_id", "reviewer_note"]
RENAMED = CURATED / "renamed_repos.yaml"
# accounts whose same-named repos are copies or conversions of another publisher's model
REUPLOADERS = {"unsloth", "nousresearch", "litert-community", "deepseek-community", "comfy-org"}
CHAT_SUFFIX = re.compile(r"[-_. ]?(instruct|chat|it|hf|sft|dpo|rlhf)$")
QUANT_IN_NAME = re.compile(r"\b(fp8|nvfp4|fp4|int4|int8|awq|gptq|gguf|4bit|8bit|w4a16|w8a8)\b", re.I)
HF_LINK = re.compile(r"huggingface\.co/([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)")
EFFORT = re.compile(r"\s*\((?:[^)]*)\)\s*")
# A dated release tag is part of the model's identity, not an effort/mode note: LMArena's
# "Qwen3-235B-A22B-Instruct (2507)" is the repo Qwen3-235B-A22B-Instruct-2507, and dropping the
# tag joined its score to the base Qwen3-235B-A22B. Turn "(2507)", "(0528)", "(2025-07)" or
# "(20250715)" into a "-<tag>" suffix before the other parentheticals are stripped.
DATE_TAG = re.compile(r"\s*\(\s*(\d{4}(?:-\d{2}){0,2}|\d{8})\s*\)")


def untag(name: str) -> str:
    return EFFORT.sub(" ", DATE_TAG.sub(lambda m: "-" + m.group(1).replace("-", ""), name))
CHAT_METRICS = {"lmarena_text", "ifeval"}
# Natively multimodal LLMs (Qwen3.5, Gemma 3/3n, Molmo, ...) carry a VLM / omni pipeline tag on the
# Hub but are scored on text leaderboards under their own name. Without this, "Qwen3.5-9B" on GPQA
# and "Gemma 3 4B IT" on the text arena stayed unmatched although both repos are cataloged
# (catalog recall sweep, 2026-12-09).
MULTIMODAL_LLM_TAGS = {"image-text-to-text", "any-to-any", "video-text-to-text", "audio-text-to-text"}


def area_tags(allowed: set[str] | None) -> set[str] | None:
    """Pipeline tags a metric's rows may match: its sub-areas' tags, plus multimodal LLM tags
    when the metric scores text generation."""
    if not allowed:
        return None
    return allowed | MULTIMODAL_LLM_TAGS if "text-generation" in allowed else allowed
NUM = re.compile(r"\d+(?:\.\d+)?")


def numbers(name: str) -> tuple:
    n = untag(name).split("/")[-1].lower().replace("_", ".")
    return tuple(sorted(NUM.findall(n)))


def key(name: str) -> str:
    n = untag(name).strip().lower()
    n = n.split("/")[-1]
    return re.sub(r"[^a-z0-9.]+", "", n.replace("_", "-"))


def strip_chat(name: str) -> str:
    n = name.lower().split("/")[-1]
    prev = None
    while prev != n:
        prev = n
        n = CHAT_SUFFIX.sub("", n)
    return n


def linked_repo(hint: str | None) -> str | None:
    if not hint:
        return None
    mm = HF_LINK.search(hint)
    return mm.group(1) if mm else (hint if "/" in hint and " " not in hint else None)


def wrong_links(rows: pd.DataFrame) -> set[str]:
    """Source names whose Hub link belongs to another row of the same leaderboard. OpenVLM links
    "MiniCPM-V-2.6" to the Mantis repository and "360VL-70B" to MiniCPM-Llama3-V-2_5, and keeping the best
    value per metric then gave one model the other's score (2026-12-22). When several rows link to one
    repository, only the row whose name is closest to the repository's keeps the link."""
    by_repo: dict[str, set[str]] = defaultdict(set)
    for name, hint in rows[["source_model", "match_hint"]].dropna().drop_duplicates().itertuples(index=False):
        repo = linked_repo(str(hint))
        if repo:
            by_repo[repo.lower()].add(name)

    def plain(n: str) -> str:
        return re.sub(r"[^a-z0-9]+", "", n.lower().split("/")[-1])

    out = set()
    for repo, names in by_repo.items():
        best = max(sorted(names), key=lambda n: difflib.SequenceMatcher(None, plain(n), plain(repo)).ratio())
        out |= names - {best}
    return out


def narrow(pool: list[str], name: str, version: str | None) -> list[str]:
    """Settle several repos that share a display name, or return them unchanged for review."""
    originals = [c for c in pool if c.split("/")[0].lower() not in REUPLOADERS]
    pool = originals or pool
    if version:
        same = [c for c in pool if key(c) == key(version)]
        pool = same if len(same) == 1 else pool
    if len(pool) > 1 and strip_chat(name) != name.lower().split("/")[-1]:
        same = [c for c in pool if key(c) == key(name)]
        pool = same if len(same) == 1 else pool
    return pool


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

    # metric -> pipeline tags of the sub-areas it scores, so a text-to-image arena row can
    # only match an image model and an embedding benchmark only an embedding model.
    metric_tags: dict[str, set[str]] = defaultdict(set)
    for _sid, sa in sub_areas().items():
        for m in sa.get("primary_metrics") or []:
            metric_tags[m["id"]].update(sa.get("hf_pipeline_tags") or [])
    tag_of = dict(zip(mdf["model_id"], mdf["pipeline_tag"].fillna("")))

    ids = {m.lower(): m for m in mdf["model_id"]}
    downloads = dict(zip(mdf["model_id"], mdf["downloads"].fillna(0)))
    chat = dict(zip(mdf["model_id"], mdf["conversational"].fillna(False)))
    by_key: dict[str, list[str]] = defaultdict(list)
    by_stripped: dict[str, list[str]] = defaultdict(list)
    for mid in mdf["model_id"]:
        by_key[key(mid)].append(mid)
        by_stripped[key(strip_chat(mid))].append(mid)

    decisions = load_decisions()
    renamed = {k.lower(): v for k, v in (yaml.safe_load(RENAMED.read_text()) or {}).items()} if RENAMED.exists() else {}
    resolved: dict[tuple[str, str], tuple[str | None, float, str, str]] = {}

    unlinked = {s: wrong_links(bdf[bdf["source"] == s]) for s, c in sources.items() if c.get("one_row_per_link")}

    for (src_id, name), grp in bdf.groupby(["source", "source_model"], sort=False):
        hint = grp["match_hint"].dropna().astype(str)
        hint = hint.iloc[0] if len(hint) else None
        metric = grp["metric"].iloc[0]
        allowed = area_tags(metric_tags.get(metric))
        ok_area = (lambda c: True) if not allowed else (lambda c: tag_of.get(c) in allowed)
        matching = sources.get(src_id, {}).get("matching", "name")
        wants_chat = metric in CHAT_METRICS
        cand, conf, method, reason = None, 0.0, "none", ""

        link = None if name in unlinked.get(src_id, ()) else linked_repo(hint)
        if link and link.lower() not in ids:
            link = renamed.get(link.lower(), link)
        if link and link.lower() in ids:
            cand, conf, method = ids[link.lower()], 1.0, "hf_id" if matching == "hf_id" else "link"
        elif matching == "hf_id":
            cand, conf, method, reason = None, 0.0, "hf_id_not_in_inventory", "repo not in inventory"
        else:
            k = key(name)
            exact = [c for c in by_key.get(k, []) if ok_area(c)]
            stripped = [c for c in by_stripped.get(key(strip_chat(untag(name).strip())), [])
                        if ok_area(c)]
            pool = list(dict.fromkeys(exact + stripped))
            if wants_chat:
                chats = [c for c in pool if chat.get(c)]
                if chats:
                    pool = chats
            shared = len(pool) > 1
            if shared:
                pool = narrow(pool, name, hint if hint and "/" not in hint else None)
            if len(pool) == 1:
                cand = pool[0]
                if shared:
                    conf, method = 0.92, "name_settled"
                elif cand in exact:
                    conf, method = 0.95, "name_exact"
                else:
                    conf, method = 0.9, "name_chat_suffix"
                if wants_chat and not chat.get(cand):
                    conf, reason = 0.8, "repo has no chat-template tag; check it is the chat model"
            elif len(pool) > 1:
                cand = max(pool, key=lambda c: downloads.get(c, 0))
                conf, method, reason = 0.7, "name_ambiguous", f"{len(pool)} candidates: {', '.join(pool[:4])}"
            else:
                # fuzzy: only among same-area repos whose number tokens (versions, sizes) are identical
                nums = numbers(name)
                same = [c for kk, cs in by_key.items() for c in cs if ok_area(c) and numbers(c) == nums]
                keys_same = list({key(c): None for c in same})
                close = difflib.get_close_matches(k, keys_same, n=1, cutoff=0.8)
                if close:
                    mid = max(by_key[close[0]], key=lambda c: downloads.get(c, 0))
                    r = difflib.SequenceMatcher(None, k, close[0]).ratio()
                    cand, conf, method = mid, round(max(0.4, min(0.69, r - 0.25)), 2), "fuzzy"
                    reason = f"fuzzy ratio {r:.2f}, same version/size numbers"
        if cand and QUANT_IN_NAME.search(name):
            conf, reason = min(conf, 0.6), (reason + "; " if reason else "") + "quantized build named on leaderboard"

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
    # name-matched sources only (id-keyed ones are mostly models outside the inventory)
    named = sorted(f"{s}\t{n}" for (s, n), v in resolved.items()
                   if not v[0] and sources.get(s, {}).get("matching", "name") != "hf_id")
    rep = RAW.parent / "docs" / "reports"
    rep.mkdir(parents=True, exist_ok=True)
    (rep / "unmatched_named.tsv").write_text("source\tsource_model\n" + "\n".join(named) + "\n")
    # the same names with their scores, so the paper can check recall and whether an unmatched open model
    # sits above a metric's frontier (reviewers, 2026-12-08). The committed copy leaves out the scores of
    # sources without clear reuse terms; raw/unmatched_scored.tsv, which is not committed, has them all.
    keep = {tuple(x.split("\t")) for x in named}
    sc = bdf[[tuple(k) in keep for k in bdf[["source", "source_model"]].itertuples(index=False)]]
    cols = [c for c in ("source", "source_model", "metric", "value", "unit", "as_of", "license_hint", "extra")
            if c in sc.columns]
    sc = sc[cols].astype(str).replace({"None": "", "nan": ""})
    sc.to_csv(RAW / "unmatched_scored.tsv", sep="\t", index=False)
    clear = {k for k, s in sources.items() if s.get("redistributable") is True}
    for c in ("value", "extra"):
        if c in sc:
            sc[c] = sc[c].where(sc["source"].isin(clear), "")
    sc.to_csv(rep / "unmatched_scored.tsv", sep="\t", index=False)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
