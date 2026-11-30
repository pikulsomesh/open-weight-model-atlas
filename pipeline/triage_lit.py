"""Phase 2 triage: data/lit/papers.csv -> docs/project-knowledge/10_related_work.csv.

Two layers, kept distinguishable in the output column `triage_method`:

  manual     a row in curated/lit_triage.csv (label, dimensions, one-line
             contribution) written by a person/Claude after reading at least the
             abstract. Always wins.
  heuristic  keyword scoring over title + abstract. Used only to rank and to
             give a provisional label to the long tail nobody read. Heuristic
             labels are a reading queue, not a claim about the paper.

Labels (plan section 3, Phase 2):
  CORE     directly overlaps an atlas dimension (modality coverage, license,
           compute, quantization, normalization, refresh)
  METHOD   a method the atlas will borrow (scoring, estimation, auditing)
  CONTEXT  cite in the introduction / background
  DROP     not relevant

Usage: python -m pipeline.triage_lit [--papers data/lit/papers.csv]
"""
from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# dimension -> (regex, weight). Title hits count double.
KEYWORDS: dict[str, list[tuple[str, float]]] = {
    "quantization": [
        (r"\bquantiz", 2.0), (r"\bgguf\b|llama\.cpp|k-quant", 3.0), (r"\bgptq\b|\bawq\b", 2.0),
        (r"\b(1|2|3|4)-?bit\b|1\.58|ternary|binar(y|ized) (weight|neural|llm)", 2.0),
        (r"low-bit|bitnet", 2.0), (r"post-training", 0.5),
    ],
    "compute": [
        (r"on-device|edge (device|deploy|inference)|consumer (hardware|gpu)|laptop|smartphone|"
         r"mobile", 2.0),
        (r"\bcpu\b|apple silicon|\bm[1-4]\b|raspberry", 1.5),
        (r"inference (speed|latency|throughput|efficien|benchmark)|tokens? per second|"
         r"memory bandwidth", 2.0),
        (r"small language model|\bslms?\b", 1.5), (r"energy (consumption|efficien)", 1.0),
    ],
    "license": [
        (r"licen[cs]", 2.5), (r"open[- ]weight", 2.0), (r"openness|open[- ]washing", 2.0),
        (r"model cards?|documentation", 1.0), (r"governance|terms of use|acceptable use", 1.0),
        (r"open[- ]source (ai|model|llm)", 1.0),
    ],
    "normalization": [
        (r"leaderboard", 3.0), (r"\bbenchmark", 1.0), (r"arena|elo|bradley", 2.0),
        (r"holistic evaluation|\bhelm\b|livebench", 2.0),
        (r"saturat|contamination|aggregat|ranking", 1.0),
    ],
    "modality": [
        (r"speech recognition|\basr\b|text-to-speech|\btts\b|whisper", 1.5),
        (r"text-to-image|diffusion model|image generation", 1.5),
        (r"vision[- ]language|\bvlms?\b|multimodal", 1.0),
        (r"text embedding|retriev|rerank|\bmteb\b", 1.5), (r"video generation", 1.0),
    ],
    "refresh": [
        (r"living|continuously updated|dynamic benchmark|maintain", 1.5),
        (r"datasheet|reproducib", 1.0),
    ],
}
LLM = re.compile(r"language model|\bllms?\b|foundation model|transformer|generative ai", re.I)
EVAL = re.compile(r"evaluat|benchmark|empirical|comparative|study|survey|leaderboard|analysis",
                  re.I)
METHOD_HINT = re.compile(r"we propose|novel method|we introduce a (new )?(method|algorithm)",
                         re.I)
OFFTOPIC = re.compile(r"\b(medical|clinical|patient|cancer|radiolog|education|student|"
                      r"agricultur|legal (case|document)|finance|stock|protein|molecul|"
                      r"chemistry|power grid|traffic)\b", re.I)


def score(title: str, abstract: str) -> tuple[float, list[str]]:
    total, dims = 0.0, {}
    for dim, pats in KEYWORDS.items():
        s = 0.0
        for pat, w in pats:
            if re.search(pat, title, re.I):
                s += 2 * w
            if re.search(pat, abstract, re.I):
                s += w
        if s > 0:
            dims[dim] = s
        total += s
    ranked = [d for d, _ in sorted(dims.items(), key=lambda kv: -kv[1]) if dims[d] >= 2.0]
    return total, ranked


def heuristic_label(title: str, abstract: str, s: float, dims: list[str]) -> str:
    text = f"{title} {abstract}"
    if OFFTOPIC.search(title):
        return "DROP"
    if not LLM.search(text) and "modality" not in dims and "license" not in dims:
        return "DROP" if s < 8 else "CONTEXT"
    if s >= 12 and EVAL.search(text) and len(dims) >= 2:
        return "CORE"
    if s >= 8 and METHOD_HINT.search(abstract):
        return "METHOD"
    if s >= 5:
        return "CONTEXT"
    return "DROP"


def key_of(row: dict) -> list[str]:
    ks = []
    for f, p in (("openalex_id", "oa:"), ("arxiv_id", "ax:"), ("doi", "doi:")):
        if row.get(f):
            ks.append(p + row[f].strip().lower())
    return ks


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--papers", default=str(ROOT / "data/lit/papers.csv"))
    ap.add_argument("--manual", default=str(ROOT / "curated/lit_triage.csv"))
    ap.add_argument("--out", default=str(ROOT / "docs/project-knowledge/10_related_work.csv"))
    a = ap.parse_args(argv)

    manual: dict[str, dict] = {}
    mp = Path(a.manual)
    if mp.is_file():
        with open(mp, encoding="utf-8") as f:
            for row in csv.DictReader(f):
                for k in key_of(row):
                    manual[k] = row

    rows = []
    used: set[int] = set()
    with open(a.papers, encoding="utf-8") as f:
        for p in csv.DictReader(f):
            s, dims = score(p["title"], p.get("abstract", ""))
            m = next((manual[k] for k in key_of(p) if k in manual), None)
            if m:
                used.add(id(m))
                label, dd, note, how = (m["label"], m["dimensions"], m["contribution"], "manual")
                rank = m.get("read_rank", "")
            else:
                label = heuristic_label(p["title"], p.get("abstract", ""), s, dims)
                dd, note, how, rank = "; ".join(dims), "", "heuristic", ""
            rows.append({
                "label": label, "triage_method": how, "read_rank": rank,
                "read_depth": (m or {}).get("read_depth", ""),
                "dimensions": dd, "contribution": note, "relevance_score": f"{s:.1f}",
                "title": p["title"], "year": p["year"], "venue": p["venue"],
                "first_author": p["first_author"], "cited_by_count": p["cited_by_count"],
                "openalex_id": p["openalex_id"], "doi": p["doi"], "arxiv_id": p["arxiv_id"],
                "url": p["url"], "themes": p["themes"], "found_via": p["found_via"],
            })

    # manual rows the sweep missed (coverage gaps) are appended, flagged as such
    for m in {id(v): v for v in manual.values()}.values():
        if id(m) in used:
            continue
        rows.append({
            "label": m["label"], "triage_method": "manual", "read_rank": m.get("read_rank", ""),
            "read_depth": m.get("read_depth", ""), "dimensions": m["dimensions"],
            "contribution": m["contribution"], "relevance_score": "",
            "title": m.get("title", ""), "year": m.get("year", ""), "venue": m.get("venue", ""),
            "first_author": "", "cited_by_count": "", "openalex_id": m.get("openalex_id", ""),
            "doi": m.get("doi", ""), "arxiv_id": m.get("arxiv_id", ""), "url": m.get("url", ""),
            "themes": "", "found_via": "manual_add (missed by sweep)",
        })

    order = {"CORE": 0, "METHOD": 1, "CONTEXT": 2, "DROP": 3}
    rows.sort(key=lambda r: (order.get(r["label"], 9), r["triage_method"] != "manual",
                             int(r["read_rank"] or 999), -float(r["relevance_score"] or 0),
                             -int(r["cited_by_count"] or 0)))
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["label"])
        w.writeheader()
        w.writerows(rows)
    counts: dict[str, int] = {}
    for r in rows:
        counts[f"{r['label']}/{r['triage_method']}"] = counts.get(
            f"{r['label']}/{r['triage_method']}", 0) + 1
    print(f"wrote {len(rows)} rows to {out}: {dict(sorted(counts.items()))}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
