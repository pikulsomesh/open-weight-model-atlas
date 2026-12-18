"""Write the changelog of a refresh (weekly full or daily live): what changed between two atlas builds.

    python tools/refresh_changelog.py --old-atlas old/atlas.json --new-atlas site/data/atlas.json \
        --old-coverage old/coverage.json --new-coverage docs/reports/coverage.json \
        --new-models refresh/new_models.json --speed-csv bench/results/<file>.csv \
        --quality-csv data/measured/quality/*_run<id>.csv --run-url <url> --out docs/changelog/<date>.md

Every number comes from the two atlas.json files, the two coverage reports and this run's
result CSVs; nothing is estimated here. Evidence levels are reported separately, never summed.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path

csv.field_size_limit(sys.maxsize)
LIST_MAX = 40


def load(path: str | None) -> dict:
    if not path or not Path(path).exists() or Path(path).stat().st_size == 0:
        return {}
    return json.loads(Path(path).read_text())


def models(atlas: dict, role: str | None = None) -> dict[str, str]:
    """model_id -> sub_area (first record wins)."""
    out: dict[str, str] = {}
    for r in atlas.get("records", []):
        if role and r.get("role") != role:
            continue
        out.setdefault(r["model_id"], r.get("sub_area", ""))
    return out


def leaders(atlas: dict) -> dict[str, tuple[str, float]]:
    """sub_area -> (model_id, norm score) of the best-scored edge record."""
    best: dict[str, tuple[str, float]] = {}
    for r in atlas.get("records", []):
        if r.get("role") != "edge":
            continue
        for area, ns in (r.get("norm_score") or {}).items():
            v = (ns or {}).get("value")
            if v is not None and (area not in best or v > best[area][1]):
                best[area] = (r["model_id"], v)
    return best


def csv_rows(paths: list[str]) -> list[dict]:
    rows = []
    for p in paths:
        if Path(p).exists():
            with open(p, newline="") as fh:
                rows += list(csv.DictReader(fh))
    return rows


def bullet_list(ids: list[str], fmt=lambda x: f"`{x}`") -> list[str]:
    lines = [f"- {fmt(x)}" for x in ids[:LIST_MAX]]
    if len(ids) > LIST_MAX:
        lines.append(f"- ... and {len(ids) - LIST_MAX} more")
    return lines


def render(a) -> str:
    old, new = load(a.old_atlas), load(a.new_atlas)
    oc, nc = load(a.old_coverage), load(a.new_coverage)
    nm = load(a.new_models)
    om, nwm = models(old, "edge"), models(new, "edge")
    added, removed = sorted(set(nwm) - set(om)), sorted(set(om) - set(nwm))
    kind = "Live atlas update" if getattr(a, "mode", "full") == "live" else "Atlas refresh"
    L = [f"# {kind} {a.date}", ""]
    L.append(f"Build {old.get('generated_at', 'n/a')} -> {new.get('generated_at', 'n/a')}"
             + (f" ([workflow run]({a.run_url}))" if a.run_url else "") + ".")
    L.append("")
    L += ["## Counts", "", "| | before | after | change |", "|---|---:|---:|---:|"]

    def row(label, x, y):
        d = (y - x) if isinstance(x, (int, float)) and isinstance(y, (int, float)) else ""
        L.append(f"| {label} | {x} | {y} | {d:+d} |" if d != "" else f"| {label} | {x} | {y} | |")

    row("records", len(old.get("records", [])), len(new.get("records", [])))
    row("edge models", len(om), len(nwm))
    row("reference models", len(models(old, "reference")), len(models(new, "reference")))
    if nm:
        row("bench catalog models", nm.get("catalog_old", 0), nm.get("catalog_new", 0))
    oe, ne = oc.get("edge_models_by_evidence", {}), nc.get("edge_models_by_evidence", {})
    for k in sorted(set(oe) | set(ne)):
        label = "edge models cataloged" if k == "cataloged" else f"edge models with {k.replace('_', ' ')}"
        row(label, oe.get(k, 0), ne.get(k, 0))
    L.append("")

    L += ["## Models", ""]
    L.append(f"{len(added)} edge models added, {len(removed)} removed (no longer listed on the Hub, "
             "renamed, or outside the edge scope).")
    if added:
        L += ["", "Added:", ""] + bullet_list(added, lambda m: f"`{m}` ({nwm[m]})")
    if removed:
        L += ["", "Removed:", ""] + bullet_list(removed, lambda m: f"`{m}` ({om[m]})")
    L.append("")

    L += ["## Measured this run", ""]
    if nm:
        mode = "new and never-measured models (backfill)" if nm.get("backfill") else "models new since the last catalog"
        L.append(f"Selection: {mode}. Speed: {len(nm.get('speed', []))} models queued"
                 f" ({nm.get('speed_deferred', 0)} deferred to the next refresh). Quality: "
                 f"{len(nm.get('quality', []))} queued ({nm.get('quality_deferred', 0)} deferred).")
        L.append("")
    sp = csv_rows(a.speed_csv)
    st = Counter(r.get("status", "") for r in sp)
    st_txt = ", ".join(f"{k or 'blank'} {v}" for k, v in st.most_common()) or "none"
    L.append(f"Speed rows (MEASURED, GitHub-hosted runners): {len(sp)} ({st_txt}); "
             f"{len({r.get('model_id') for r in sp if r.get('status') == 'ok'})} models with at least one ok row.")
    qr = csv_rows(a.quality_csv)
    qm = Counter(r.get("metric", "") for r in qr)
    qm_txt = ", ".join(f"{k} {v}" for k, v in sorted(qm.items()))
    L.append(f"Quality rows (MEASURED): {len(qr)} for {len({r.get('source_model') for r in qr})} models"
             + (f" ({qm_txt})" if qm else "") + ".")
    L.append("")

    ol, nl = leaders(old), leaders(new)
    changed = [s for s in sorted(nl) if s not in ol or ol[s][0] != nl[s][0]]
    L += ["## Top-scored edge model per sub-area", ""]
    if changed:
        L += ["| sub-area | before | after |", "|---|---|---|"]
        for s in changed:
            b = f"`{ol[s][0]}` ({ol[s][1]:.3g})" if s in ol else "none"
            L.append(f"| {s} | {b} | `{nl[s][0]}` ({nl[s][1]:.3g}) |")
    else:
        L.append("No change.")
    L += ["", "Scores are normalized against the best open model in each sub-area; evidence levels "
          "(PUBLISHED, MEASURED, PREDICTED) are kept separate in atlas.json and on the site.", ""]
    return "\n".join(L)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--old-atlas", required=True)
    ap.add_argument("--new-atlas", required=True)
    ap.add_argument("--old-coverage")
    ap.add_argument("--new-coverage")
    ap.add_argument("--new-models")
    ap.add_argument("--speed-csv", nargs="*", default=[])
    ap.add_argument("--quality-csv", nargs="*", default=[])
    ap.add_argument("--run-url", default="")
    ap.add_argument("--date", required=True)
    ap.add_argument("--mode", default="full", choices=["full", "live"])
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    text = render(a)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(text)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
