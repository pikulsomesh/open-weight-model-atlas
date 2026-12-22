"""Sort every catalog model into original / fine-tune / merge / adapter / copy / re-upload / unknown.

    python tools/build_lineage.py [--atlas site/data/atlas.json]

Reads the evidence in data/lineage/ (tools/lineage_fetch.py), curated/lineage.yaml (decisions made by
hand, each with its reason) and atlas.json. Writes site/data/lineage.json, docs/reports/lineage.md and
docs/reports/lineage_duplicates.csv. Labels only: no model is added to or removed from the catalog.

Kinds
  original   no base model is declared and none was found from another publisher
  finetune   changed or trained further from another model: declared, or undeclared but its sampled
             weights point the same way as those of another publisher's older model (cosine >= DERIVED_COS)
  merge      declared as a merge of other models
  adapter    an add-on that works only with another model (adapter, control network, speculative drafter)
  copy       another model's weights converted or quantized (other precision or file format)
  reupload   another model's weights unchanged
  unknown    no declaration, and the name points at another publisher's family or a copy could not be
             checked

same_as = the catalog model a copy or re-upload duplicates (null when that model is not in the catalog, or
when the entry is not a duplicate). Distinct models = models whose same_as is null.
evidence = hash (weight files identical, SHA-256) | sampled (values read from every tensor all equal) |
declared (the publisher says so on the Hub) | weights (undeclared, similar sampled weights) |
name (a cataloged model's name with a format or precision suffix, or from a mirror account) | curated |
none. likely_base (kind unknown only) = the cataloged model whose full name this name contains; a guess.
related_to = an older model with similar sampled weights that is not declared as the base: one by the same
publisher, or (evidence weights) one that few others build on. The two may share a common ancestor, so it is
not called the base.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from lineage_fetch import norm_name, read_jsonl  # noqa: E402
from pipeline.common import load_yaml  # noqa: E402
from pipeline.duplicates import HOME, MIRRORS, file_set, same_weights  # noqa: E402

DERIVED_COS = 0.9
MIN_SAMPLED = 6            # tensors compared before two repos are called equal or related
MIN_BUILDERS = 3           # other publishers that build on a model before close weights make it a base
KINDS = ("original", "finetune", "merge", "adapter", "copy", "reupload", "unknown")
FORMAT = re.compile(
    r"[-_.](gguf|awq|gptq|mlx|exl[23]|onnx|onnx-web|openvino|ov|ct2|ctranslate2|coreml|litert(-lm)?|tflite|"
    r"bnb|nf4|[48]-?bits?|fp(8|4|16|32)|bf16|nvfp4|int[48]|w4a16|w8a8|df11|mxfp[48]|quantized|torchao)(?=$|[-_.])", re.I)
# add-ons that need another model to run
ADDON = re.compile(r"dflash|dspark|dspine|eagle-?3|-assistant$|aurora-spec|speculator|controlnet|ip-adapter|[-_]lora\b", re.I)
# a declared "quantized" child named like this was changed, not only converted
QUANTISH = re.compile(r"bpw|\bspark\b|quant|gguf|gsq|jang|convrot|1\.58bit", re.I)
EDITED = re.compile(r"heretic|abliterat|uncensor|obliterat|derisked|decensor|styletune|wsp|weight-?edit|finetun", re.I)


def family_rules() -> list[tuple[str, re.Pattern]]:
    """The name rules of the site's family filter, so both always agree."""
    js = (ROOT / "site" / "families.js").read_text()
    block = js.split("const RULES = [", 1)[1].split("\n  ];", 1)[0]
    out = [(n, re.compile(p.replace(r"\/", "/"))) for n, p in re.findall(r'\["([^"]+)", /((?:\\.|[^/\\\[]|\[(?:\\.|[^\]])*\])+)/\]', block)]
    if len(out) < 30:
        raise SystemExit("build_lineage: cannot read RULES from site/families.js")
    return out


def family_of(rules, *ids: str) -> str | None:
    for i in ids:
        for name, rx in rules:
            if i and rx.search(i.lower()):
                return name
    return None


def pair_verdict(p: dict) -> str | None:
    """same (same precision) | recast (equal after a precision cast) | related | different | None"""
    n = p.get("sampled") or 0
    if n < MIN_SAMPLED:
        return None
    if p["equal"] == n and not p["shape_differs"]:
        if n < 0.5 * p["tensors_common"]:
            return "related"       # equal so far, but too little was read to call it a copy
        # equal backbone under another head is a fine-tune of the head, not a copy
        if abs(p["tensors_a"] - p["tensors_b"]) > 0.02 * max(p["tensors_a"], p["tensors_b"]):
            return "related"
        return "same" if all(d.split("/")[0] == d.split("/")[1] for d in p["dtypes"]) else "recast"
    if p.get("cos_median") is not None:
        return "related" if p["cos_median"] >= DERIVED_COS else "different"
    return None


def bare_name(mid: str) -> str:
    """Name without format and precision suffixes and the CTranslate2 'faster-' prefix."""
    n = mid.split("/")[-1]
    while (s := FORMAT.sub("", n)) != n:
        n = s
    return norm_name(re.sub(r"^faster-(?=(distil-)?whisper)", "", n))


FLOATS, INTS = {"F64", "F32", "F16", "BF16"}, {"I64", "I32", "BOOL"}


def full_precision(row: dict) -> bool:
    dt = set(row.get("dtypes") or {})
    return bool(dt & FLOATS) and dt <= FLOATS | INTS


def repackaged(row: dict, base: str) -> bool:
    """A declared "quantized" child is a copy only if its name keeps the base's name, names no edit the
    base does not have, and (unless the names are the same) its weights are not full precision."""
    m = row["model_id"]
    if (EDITED.search(m) and not EDITED.search(base)) or "qat" in m.lower() or "prune" in m.lower():
        return False
    if bare_name(m) == bare_name(base):
        return True
    if not (FORMAT.search(m) or QUANTISH.search(m)):
        return False
    words = [set(re.split(r"[-_.]", bare_name(x))) for x in (base, m)]
    return words[0] - {"instruct"} <= words[1] and not full_precision(row)


def declared(row: dict) -> tuple[str | None, list[str]]:
    """(relation, base ids) the publisher declares."""
    rel = row.get("relations") or {}
    name = row["model_id"].split("/")[-1]
    for r in ("merge", "adapter", "quantized", "finetune"):
        ids = [b for b in rel.get(r, []) if b.lower() != row["model_id"].lower()]
        if ids:
            if r == "quantized" and not repackaged(row, ids[0]):
                r = "finetune"     # another model under a "quantized" label (SmolLM2-*-Instruct)
            return r, ids
    ids = [b for b in row.get("card_base") or [] if "/" in b and b.lower() != row["model_id"].lower()]
    return ("finetune", ids) if ids else (None, [])


def classify(atlas: dict, hub: dict[str, dict], pairs: list[dict], curated: dict) -> dict[str, dict]:
    catalog = sorted({r["model_id"] for r in atlas["records"]})
    cat = set(catalog)
    alias = {m: r["id"] for m, r in hub.items() if r.get("found") and r["id"] != m}
    # an old name that the Hub redirects is not a second repo, unless the catalog lists only the old name
    rows = {m: r for m, r in hub.items() if r.get("found") and (m not in alias or (m in cat and alias[m] not in cat))}
    alias |= {v: k for k, v in alias.items() if k in rows and v not in rows}
    alias = {k: v for k, v in alias.items() if k not in rows}
    rules = family_rules()
    decl = {m: declared(r) for m, r in rows.items()}
    decl = {m: (k, [alias.get(b, b) for b in ids]) for m, (k, ids) in decl.items()}

    # ---- groups of repos holding the same weights
    parent = {m: m for m in rows}
    how: dict[frozenset, str] = {}

    def find(x: str) -> str:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def join(a: str, b: str, why: str) -> None:
        how.setdefault(frozenset((a, b)), why)
        parent[find(a)] = find(b)

    by_hash = defaultdict(list)
    for m, r in rows.items():
        for h in file_set(r):
            by_hash[h].append(m)
    seen = set()
    for g in by_hash.values():
        for i, a in enumerate(g):
            for b in g[i + 1:]:
                if (a, b) not in seen:
                    seen.add((a, b))
                    if same_weights(rows[a], rows[b]):
                        join(a, b, "hash")
    verdicts: dict[str, list[tuple[str, str, dict]]] = defaultdict(list)
    not_same = {frozenset(p) for p in curated.get("not_duplicates") or []}
    for p in pairs:
        v = pair_verdict(p)
        if p["a"] not in rows or p["b"] not in rows or not v:
            continue
        verdicts[p["a"]].append((p["b"], v, p))
        verdicts[p["b"]].append((p["a"], v, p))
        if v in ("same", "recast") and frozenset((p["a"], p["b"])) not in not_same and \
                full_precision(rows[p["a"]]) and full_precision(rows[p["b"]]):
            join(p["a"], p["b"], "sampled" if v == "same" else "recast")
    groups = defaultdict(list)
    for m in rows:
        groups[find(m)].append(m)

    def source(g: list[str]) -> str:
        """The member the others were made from."""
        fixed = [m for m in g if m in (curated.get("sources") or {})]
        if fixed:
            return fixed[0]
        named = Counter(b for m in g for b in decl[m][1] if b in g)
        fam_home = {m for m in g if m.split("/")[0].lower() in HOME.get(family_of(rules, m) or "", ())}
        return min(g, key=lambda m: (m not in fam_home, bool(FORMAT.search(m.split("/")[-1])), -named[m],
                                     any(b in g for b in decl[m][1]), rows[m]["created_at"] or "9", -(rows[m]["downloads"] or 0), m))

    dup: dict[str, tuple[str, str, str]] = {}      # model -> (kind, source repo, evidence)
    for g in groups.values():
        if len(g) < 2:
            continue
        src = source(g)
        # the entry kept as the distinct model: the source if cataloged, else the best cataloged member
        for m in g:
            if m == src:
                continue
            e = {w for k, w in how.items() if m in k}
            suffix = FORMAT.search(m.split("/")[-1]) and not FORMAT.search(src.split("/")[-1])
            kind = "copy" if e == {"recast"} or suffix else "reupload"
            dup[m] = (kind, src, "hash" if "hash" in e else "sampled")
    by_norm = defaultdict(list)
    for m in catalog:
        by_norm[bare_name(m)].append(m)
    homes = {m for m in catalog if m.split("/")[0].lower() in HOME.get(family_of(rules, m) or "", ())}
    long_names = sorted(((norm_name(m), m) for m in homes if len(norm_name(m)) >= 9 and re.search(r"\d", norm_name(m))),
                        key=lambda x: (-len(x[0]), x[1]))

    def guess(m: str) -> str | None:
        n = f"-{norm_name(m)}-"
        # the same name on two accounts says nothing about which was made from which
        return next((x for k, x in long_names if f"-{k}-" in n and k != norm_name(m) and not ADDON.search(x)), None)

    def descends(o: str, m: str) -> bool:
        """o's declared chain passes through m."""
        x, seen_ = o, set()
        while x and x not in seen_:
            seen_.add(x)
            x = (decl.get(x, (None, []))[1] or [None])[0]
            if x == m:
                return True
        return False

    builders = defaultdict(set)                     # model -> publishers that declare a model built on it
    for m, (_, ids) in decl.items():
        for b in ids:
            builders[b].add(m.split("/")[0])

    out: dict[str, dict] = {}
    for m in catalog:
        r = rows.get(m)
        cur = (curated.get("models") or {}).get(m)
        rel, bases = decl.get(m, (None, []))
        name = m.split("/")[-1]
        fam = family_of(rules, m)
        e = {"kind": "unknown", "base": bases[0] if bases else None, "evidence": "none"}
        if len(bases) > 1:
            e["bases"] = bases
        if m in alias:
            e["renamed_to"] = alias[m]
        if cur:
            e.update({"kind": cur["kind"], "base": cur.get("base"), "evidence": "curated"})
        elif m in dup:
            k, src, ev = dup[m]
            e.update({"kind": k, "base": src, "evidence": ev})
        elif ADDON.search(name):
            e.update({"kind": "adapter", "evidence": "declared" if bases else "name"})
            if not bases:
                e["likely_base"] = guess(m)
        elif rel == "quantized" or (rel == "finetune" and FORMAT.search(name) and bare_name(m) == bare_name(bases[0])):
            e.update({"kind": "copy", "evidence": "declared"})
        elif rel in ("merge", "adapter", "finetune"):
            e.update({"kind": rel, "evidence": "declared"})
        else:
            twins = [x for x in by_norm.get(bare_name(m), []) if x != m
                     and not FORMAT.search(x.split("/")[-1]) and not x.split("/")[-1].startswith("faster-")]
            twins = [x for x in twins if m not in decl.get(x, (None, []))[1]]
            mirror = [x for x in twins if m.split("/")[0].lower() in MIRRORS and x.split("/")[0].lower() not in MIRRORS]
            suffixed = FORMAT.search(name) or name.startswith("faster-")
            related = sorted(((o, p) for o, v, p in verdicts.get(m, []) if v == "related" and o in rows
                              and (rows[o]["created_at"] or "9") <= ((r or {}).get("created_at") or "9")
                              and not descends(o, m) and (m not in homes or o in homes)),
                             key=lambda x: (x[0] not in homes and x[0].split("/")[0].lower() not in MIRRORS, -(x[1]["cos_median"] or 0), x[0]))
            outside = [x for x in related if x[0].split("/")[0].lower() != m.split("/")[0].lower()]
            if mirror:
                e.update({"kind": "copy" if "-community" in m else "reupload", "base": mirror[0], "evidence": "name"})
            elif suffixed and twins:
                src = min(twins, key=lambda x: (x.split("/")[0] != m.split("/")[0], (rows.get(x) or {}).get("created_at") or "9"))
                e.update({"kind": "copy", "base": src, "evidence": "name"})
            elif outside:
                near, pair = outside[0]
                e.update({"kind": "finetune", "evidence": "weights", "cosine": pair["cos_median"]})
                # close weights do not say which model was made from which: only a family's own release (or
                # a mirror of one), or a model several publishers build on, is named as the base
                if near in homes or near.split("/")[0].lower() in MIRRORS or len(builders[near] - {near.split("/")[0]}) >= MIN_BUILDERS:
                    e["base"] = near
                else:
                    e["related_to"] = near
            elif not r or (fam in HOME and m.split("/")[0].lower() not in HOME[fam]):
                e["kind"] = "unknown"
                e["likely_base"] = guess(m)
            else:
                e["kind"] = "original"
                if related:
                    e["related_to"] = related[0][0]
        out[m] = e

    # a base found from weights may itself be a mirror: name the model it mirrors
    for e in out.values():
        b = out.get(e["base"] or "")
        if e["evidence"] == "weights" and b and b["kind"] in ("reupload", "copy") and b["base"]:
            e["base"] = b["base"]

    # a re-upload of a converted copy is a converted copy of the original
    for e in out.values():
        if e["kind"] == "reupload" and (out.get(e["base"] or "") or {}).get("kind") == "copy":
            e["kind"] = "copy"

    # ---- same_as: the cataloged model a duplicate stands for. One entry per group stays distinct.
    for m, e in out.items():
        e["same_as"] = e["base"] if e["kind"] in ("copy", "reupload") and e["base"] in cat else None
    orphans = defaultdict(list)                     # duplicates of one repo that is not cataloged
    for m, e in out.items():
        if e["kind"] in ("copy", "reupload") and not e["same_as"] and e["base"]:
            orphans[e["base"]].append(m)
    for g in orphans.values():
        keep = max(g, key=lambda m: ((rows.get(m) or {}).get("downloads") or 0, m))
        for m in g:
            if m != keep:
                out[m]["same_as"] = keep
    for m, e in out.items():                         # follow chains, stop at loops
        seen_, t = {m}, e["same_as"]
        while t and out[t]["same_as"] and out[t]["same_as"] not in seen_:
            seen_.add(t)
            t = out[t]["same_as"]
        if t == m or (t and out[t]["same_as"] == m and m < t):
            t = None
        e["same_as"] = t

    # ---- root of the declared chain, family, who made it
    def up(x: str) -> str | None:
        if x in out:
            return out[x]["base"]
        ids = decl.get(x, (None, []))[1]
        return dup[x][1] if x in dup else (ids[0] if ids else None)

    for m, e in out.items():
        x, seen_ = m, {m}
        while (n := up(x)) and n not in seen_:
            seen_.add(n)
            x = n
        e["root"] = x if x != m else None
        e["steps"] = len(seen_) - 1
        e["family"] = family_of(rules, x, m)
        if e["base"]:
            e["same_publisher"] = e["base"].split("/")[0].lower() == m.split("/")[0].lower()
            e["base_in_catalog"] = e["base"] in cat
    kids = Counter(e["base"] for e in out.values() if e["base"])
    for m, e in out.items():
        if kids[m]:
            e["children"] = kids[m]
    return out


def summary(models: dict[str, dict], edge: set[str]) -> dict:
    def block(ids):
        es = [models[m] for m in ids]
        return {"models": len(es), "distinct": sum(not e["same_as"] for e in es),
                "duplicates_of_cataloged_model": sum(bool(e["same_as"]) for e in es),
                "kinds": {k: sum(e["kind"] == k for e in es) for k in KINDS},
                "finetune_same_publisher": sum(e["kind"] == "finetune" and e.get("same_publisher", False) for e in es),
                "finetune_undeclared": sum(e["kind"] == "finetune" and e["evidence"] == "weights" for e in es),
                "with_base": sum(bool(e["base"]) for e in es),
                "with_named_family": sum(bool(e["family"]) for e in es)}
    return {"all": block(sorted(models)), "edge": block(sorted(edge)), "reference": block(sorted(set(models) - edge))}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--atlas", default=str(ROOT / "site/data/atlas.json"))
    a = ap.parse_args()
    atlas = json.loads(Path(a.atlas).read_text())
    d = ROOT / "data" / "lineage"
    hub = {r["model_id"]: r for r in read_jsonl(d / "hub.jsonl")}
    pairs = read_jsonl(d / "pairs.jsonl")
    cp = ROOT / "curated" / "lineage.yaml"
    models = classify(atlas, hub, pairs, (load_yaml(cp) if cp.exists() else None) or {})
    edge = {r["model_id"] for r in atlas["records"] if r["role"] == "edge"}
    s = summary(models, edge)
    out = {"generated_from": atlas["generated_at"], "summary": s, "models": models}
    (ROOT / "site/data/lineage.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")) + "\n")
    rep = ROOT / "docs" / "reports"
    dl = {m: r.get("downloads") for m, r in hub.items() if r.get("found")}
    with open(rep / "lineage_duplicates.csv", "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["model_id", "same_as", "source_repo", "kind", "evidence", "in_primary_set", "downloads"])
        for m, e in sorted(models.items()):
            if e["kind"] in ("copy", "reupload"):
                w.writerow([m, e["same_as"] or "", e["base"] or "", e["kind"], e["evidence"], "yes" if m in edge else "no", dl.get(m) or ""])
    fams = Counter(e["family"] or "(no named family)" for e in models.values())
    roots = Counter(e["root"] for m, e in models.items() if e["root"])
    L = ["# Duplicate and derivative models", "",
         "Generated by `tools/build_lineage.py` from `data/lineage/`; the kinds are defined in that file. Labels only:",
         "every model stays in the catalog.", "", "| | All | Edge | Reference |", "|---|---|---|---|"]
    lab = [("Models listed", lambda b: b["models"]), ("Distinct models", lambda b: b["distinct"]),
           ("Duplicates of another listed model", lambda b: b["duplicates_of_cataloged_model"])]
    lab += [(f"Kind: {k}", lambda b, k=k: b["kinds"][k]) for k in KINDS]
    lab += [("Fine-tunes by the base model's own publisher", lambda b: b["finetune_same_publisher"]),
            ("Fine-tunes with no base declared (found from weights)", lambda b: b["finetune_undeclared"])]
    L += [f"| {n} | " + " | ".join(f"{f(s[c]):,}" for c in ("all", "edge", "reference")) + " |" for n, f in lab]
    L += ["", "## Families with the most listed models", "", "| Family | Models |", "|---|---|"]
    L += [f"| {k} | {v:,} |" for k, v in fams.most_common(25)]
    L += ["", "## Models most often built upon", "", "| Root model | Listed descendants |", "|---|---|"]
    L += [f"| {k} | {v:,} |" for k, v in roots.most_common(25)]
    (rep / "lineage.md").write_text("\n".join(L) + "\n")
    print(json.dumps(s, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
