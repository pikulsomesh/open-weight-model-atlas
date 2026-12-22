"""Blank the benchmark values whose source has not confirmed that they may be redistributed.

One rule, in one place: a score value ships only if its source is marked `redistributable: true`
in config/sources.yaml. Every other value becomes null with a `withheld` marker that names the
source and links to it. Normalized scores are 100 x raw / best, so the raw value could be worked
out from them; they are blanked too when any metric behind them is withheld or cannot be traced.

    from tools.redistribution import load_sources, redact, leaks
    public = redact(atlas, load_sources())
    assert not leaks(public)

What is blanked, and the marker left behind:
    records[].raw_scores[metric].value      withheld: {source, url}
    records[].norm_score[task]              withheld: [metrics]; value, value_commercial and those components null
    cells[].norm_score(_commercial)         withheld: true (also in dict entries of alternatives)
    references[].value                      withheld: {source, url}
Values that were already empty get no marker.
"""
from __future__ import annotations

import copy
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UNKNOWN = {"source": "unknown", "url": None}


def load_sources(path: Path | None = None) -> dict:
    import yaml
    return yaml.safe_load((path or ROOT / "config" / "sources.yaml").read_text())


def allowed_names(sources_config: dict) -> set[str]:
    return {s["name"] for s in sources_config["sources"] if s.get("redistributable") is True}


def blank_report(rows, sources_config: dict, columns: tuple[str, ...]):
    """A copy of a report table (data frame with a `source` id column) without the scores of uncleared sources."""
    clear = {s["id"] for s in sources_config["sources"] if s.get("redistributable") is True}
    out = rows.copy()
    for c in columns:
        if c in out:
            out[c] = out[c].where(out["source"].isin(clear), "")
    return out


class _Tracer:
    """Finds the source behind a model's metric; quantized files inherit it from the original."""

    def __init__(self, atlas: dict, sources_config: dict):
        self.allowed = allowed_names(sources_config)
        self.by_model: dict[tuple[str, str], list[dict]] = {}
        for r in atlas["records"]:
            for metric in r.get("raw_scores") or {}:
                self.by_model.setdefault((r["model_id"], metric), []).append(self.own(r, metric))

    def own(self, rec: dict, metric: str) -> dict:
        ref = rec["raw_scores"][metric].get("source")
        src = next((s for s in rec.get("sources") or [] if s["id"] == ref), None)
        return {"source": src.get("title"), "url": src.get("url")} if src else UNKNOWN

    def ok(self, src: dict) -> bool:
        return src["source"] in self.allowed

    def blocked(self, model_id: str, metric: str, rec: dict | None = None) -> dict | None:
        """The withheld (or untraceable) source behind a metric, or None when it may ship."""
        if rec is not None and metric in (rec.get("raw_scores") or {}):
            srcs = [self.own(rec, metric)]
        else:
            srcs = self.by_model.get((model_id, metric)) or [UNKNOWN]
        return next((s for s in srcs if not self.ok(s)), None)


def score_file(cell: dict) -> str | None:
    """The file a cell's score belongs to: score_variant_id when it is not the file the cell recommends."""
    return cell.get("score_variant_id") or cell.get("best_variant_id")


def redact(atlas: dict, sources_config: dict) -> dict:
    """A copy of the atlas that holds only values whose source allows redistribution."""
    t = _Tracer(atlas, sources_config)
    out = copy.deepcopy(atlas)
    blocked_norm: set[tuple[str, str]] = set()      # (record id, task)
    blocked_model: set[tuple[str, str]] = set()     # (model id, task)
    for r in out["records"]:
        for task, ns in (r.get("norm_score") or {}).items():
            comps = ns.get("components") or {}
            bad = [m for m in comps if t.blocked(r["model_id"], m, r)]
            has_value = ns.get("value") is not None or ns.get("value_commercial") is not None
            if not bad and not (has_value and not comps):
                continue
            for m in bad:
                comps[m] = None
            ns["value"] = ns["value_commercial"] = None
            ns["withheld"] = bad or ["unknown"]
            blocked_norm.add((r["id"], task))
            blocked_model.add((r["model_id"], task))
    for r in out["records"]:
        for metric, sc in (r.get("raw_scores") or {}).items():
            src = t.own(r, metric)
            if not t.ok(src):
                sc["value"] = None
                sc["withheld"] = dict(src)
    for c in out["cells"]:
        key = (score_file(c), c["sub_area"])
        entries = [(c, key in blocked_norm if key[0] else (c["model_id"], c["sub_area"]) in blocked_model)]
        for alt in c.get("alternatives") or []:
            if isinstance(alt, dict):
                aid = alt.get("id") or alt.get("variant_id") or alt.get("best_variant_id")
                hit = (aid, c["sub_area"]) in blocked_norm if aid else (c["model_id"], c["sub_area"]) in blocked_model
                entries.append((alt, hit))
        for e, hit in entries:
            if hit and any(e.get(k) is not None for k in ("norm_score", "norm_score_commercial")):
                e["norm_score"] = e["norm_score_commercial"] = None
                e["withheld"] = True
    for ref in out["references"]:
        src = t.blocked(ref["model_id"], ref["metric"])
        if src and ref.get("value") is not None:
            ref["value"] = None
            ref["withheld"] = dict(src)
    return out


def leaks(public: dict, sources_config: dict | None = None) -> list[str]:
    """Independent check of a redacted atlas: every remaining score value whose source is not cleared."""
    t = _Tracer(public, sources_config or load_sources())
    bad = []
    norm: dict[tuple[str, str], bool] = {}
    for r in public["records"]:
        for m, sc in (r.get("raw_scores") or {}).items():
            if sc.get("value") is not None and not t.ok(t.own(r, m)):
                bad.append(f"raw {r['id']} {m}")
        for task, ns in (r.get("norm_score") or {}).items():
            comps = ns.get("components") or {}
            closed = [m for m in comps if t.blocked(r["model_id"], m, r)]
            shown = ns.get("value") is not None or ns.get("value_commercial") is not None
            norm[(r["id"], task)] = shown
            if any(comps[m] is not None for m in closed) or (shown and (closed or not comps)):
                bad.append(f"norm {r['id']} {task}")
    for c in public["cells"]:
        if (c.get("norm_score") is not None or c.get("norm_score_commercial") is not None) \
                and not norm.get((score_file(c), c["sub_area"])):
            bad.append(f"cell {c['model_id']} {c['sub_area']} {c['compute_tier']}")
    for ref in public["references"]:
        if ref.get("value") is not None and t.blocked(ref["model_id"], ref["metric"]):
            bad.append(f"reference {ref['sub_area']} {ref['metric']} {ref['frontier']}")
    return bad
