"""Family links for the model pages: what each model is built on, what is built on it, and
its closest siblings in the atlas.

Writes <out>/<shard>.json (same shards as tools/split_atlas.py, read by site/model.js):
  {model_id: {"base": [row, ...],            # nearest first: base, base of the base, ...
              "derived": {"n": 40, "top": [row, ...]},
              "siblings": {"n": 12, "top": [row, ...]}}}
  plus "features": tool calling, thinking mode and JSON output as stated by the model's own files
  (data/features/model_features.json, tools/fetch_model_features.py), and "languages": the ones its
  card claims (languages.json beside the atlas file, tools/language_claims.py), when read.
A row is [model_id, params_total, license_tier, main task, score, evidence level, role]; a base
model the atlas does not list is a row with only its id. Models without any link are left out.
  plus "origin": {"kind", "base", "evidence"} for a copy, or for a model whose base was found from its
  weights rather than named by its publisher. Where the weights only show a close relative, "related" (a row)
  takes the place of "base".
The base model comes from site/data/lineage.json (tools/build_lineage.py), or for a model that file does
not have yet from its Hugging Face card (base_model). "Built on" covers fine-tunes, merges and copies.
Run by tools/build_site.sh after split_atlas.py; the output is not committed.
    python tools/build_model_links.py [site/data/atlas.json] [site/data/links]
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from split_atlas import N_MODEL_SHARDS, shard_of  # noqa: E402

FEATURES = Path(__file__).resolve().parent.parent / "data" / "features" / "model_features.json"
TOP = 12       # rows kept per list; the counts are complete
MAX_CHAIN = 4  # base of the base of ... at most this many steps


def summarize(records: list[dict]) -> dict:
    """One model as a link row, plus the fields used for sorting and grouping."""
    r = next((x for x in records if x["quant_method"] == "none"), records[0])
    ns = (r.get("norm_score") or {}).get(r["sub_area"]) or {}
    score = ns.get("value")
    base = r.get("base_model")
    return {
        "row": [r["model_id"], r.get("params_total"), r.get("license_tier"), r["sub_area"], score,
                ns.get("evidence_level") if score is not None else None, r.get("role")],
        "score": score, "released": r.get("release_date") or "", "family": r.get("family"),
        "base": base if base and base != r["model_id"] else None,
    }


def claimed_languages(data: dict) -> dict:
    """languages.json -> {model_id: {"names": [...], "from": "listed" | "text" | "base"}}.

    "listed" = the card's language list (plus any the text adds), "text" = only the card's text names
    them, "base" = only the base model's card does. Models with no claim are left out."""
    names, out = data.get("names", {}), {}
    for m, e in data.get("models", {}).items():
        own = [*e.get("l", []), *e.get("s", [])]
        codes = own or e.get("b", [])
        if codes:
            out[m] = {"names": [names.get(c, c) for c in dict.fromkeys(codes)],
                      "from": "listed" if e.get("l") else "text" if own else "base"}
    return out


def build_links(records: list[dict], features: dict | None = None, languages: dict | None = None,
                lineage: dict | None = None) -> dict:
    by_model = defaultdict(list)
    for r in records:
        by_model[r["model_id"]].append(r)
    info = {m: summarize(rs) for m, rs in by_model.items()}
    lineage = lineage or {}
    for m, x in info.items():
        if m in lineage:
            x["base"] = lineage[m]["base"]
    children, family = defaultdict(list), defaultdict(list)
    for m, x in info.items():
        if x["base"]:
            children[x["base"]].append(m)
        if x["family"]:
            family[x["family"]].append(m)

    def top(ids, by_size=False):
        # Edge models first. Then siblings by size, derived models by "has a score" and newest.
        # Ids break ties so rebuilds are stable.
        ids = sorted(ids)
        if by_size:
            ids.sort(key=lambda i: info[i]["row"][1] or 0)
        else:
            ids.sort(key=lambda i: info[i]["released"], reverse=True)
            ids.sort(key=lambda i: info[i]["score"] is None)
        ids.sort(key=lambda i: info[i]["row"][6] != "edge")
        return {"n": len(ids), "top": [info[i]["row"] for i in ids[:TOP]]}

    links = {}
    for m, x in info.items():
        chain, seen, b = [], {m}, x["base"]
        while b and b not in seen and len(chain) < MAX_CHAIN:
            seen.add(b)
            chain.append(b)
            b = info[b]["base"] if b in info else None
        derived = children.get(m, [])
        shown = seen | set(derived)
        siblings = [i for i in family.get(x["family"], []) if i not in shown] if x["family"] else []
        entry = {}
        if chain:
            entry["base"] = [info[b]["row"] if b in info else [b] for b in chain]
        if derived:
            entry["derived"] = top(derived)
        if siblings:
            entry["siblings"] = top(siblings, by_size=True)
        e = lineage.get(m) or {}
        if e.get("base") and (e["kind"] in ("copy", "reupload") or e["evidence"] == "weights"):
            entry["origin"] = {k: e[k] for k in ("kind", "base", "evidence")}
        elif e.get("evidence") == "weights" and e.get("related_to"):
            rel = e["related_to"]
            entry["origin"] = {"kind": e["kind"], "evidence": "weights", "related": info[rel]["row"] if rel in info else [rel]}
        if features and m in features:
            entry["features"] = features[m]
        if languages and m in languages:
            entry["languages"] = languages[m]
        if entry:
            links[m] = entry
    return links


def main(src: str = "site/data/atlas.json", out: str = "site/data/links") -> None:
    features = json.loads(FEATURES.read_text())["models"] if FEATURES.exists() else {}
    lang = Path(src).parent / "languages.json"
    claims = json.loads(lang.read_text()) if lang.exists() else {}
    lp = Path(src).parent / "lineage.json"
    lineage = json.loads(lp.read_text())["models"] if lp.exists() else {}
    links = build_links(json.loads(Path(src).read_text())["records"], features, claimed_languages(claims),
                        lineage)
    outdir = Path(out)
    outdir.mkdir(parents=True, exist_ok=True)
    shards = {f"{i:02x}": {} for i in range(N_MODEL_SHARDS)}
    for m in sorted(links):
        shards[shard_of(m)][m] = links[m]
    for name, body in shards.items():
        (outdir / f"{name}.json").write_text(json.dumps(body, separators=(",", ":")))
    print(f"model links: {len(links)} models with family links, features or languages")


if __name__ == "__main__":
    main(*sys.argv[1:])
