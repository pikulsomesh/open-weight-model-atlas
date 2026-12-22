"""Check that a live update changed only the sub-areas its new models belong to.

    python tools/live_locality.py --old baseline/atlas.json --new site/data/atlas.json \
        --ids refresh/watch/admitted.txt --out refresh/locality.json --main main_atlas.json

--old is a baseline: the raw snapshot main was built from, rebuilt with the code, curated files and
measurements of this run but without the new models. Comparing with it isolates what the new models
did. A pipeline fix already merged on main, or new speed runs shifting the fitted predictions, changes
records everywhere and is not the new models' doing (before 2026-12-22 it blocked the update). --main is
the published atlas: a model that is in it and not in the new build makes the update wait for review.

Affected sub-areas = the sub-areas (primary and secondary) of every record whose model_id is a
new model. A new model can move the frontier of its sub-area, which renormalizes every score in
that sub-area, so those sub-areas are rebuilt whole. Every record, cell and frontier reference
outside them must be identical, apart from build-date stamps (generated_at, "accessed" and
"as_of" fields, and a frontier's previous_model_id, which names the frontier of whichever
atlas.json the build started from). If they are, the update is LOCAL and
may be merged unattended; if not (e.g. the raw snapshot drifted from what main was built from),
the PR waits for review. Prints a markdown summary; writes the details as JSON.
"""
from __future__ import annotations

import argparse
import json
import os
from collections import Counter
from pathlib import Path


# Build-date stamps: every build writes today's date into derived sources ("accessed") and into
# the as_of of scores it derives itself, so they differ between any two builds of the same data.
VOLATILE = ("accessed", "as_of", "retrieved_at")


def stable(x):
    """x without build-date stamps (dict keys in VOLATILE, at any depth)."""
    if isinstance(x, dict):
        return {k: stable(v) for k, v in x.items() if k not in VOLATILE}
    if isinstance(x, list):
        return [stable(v) for v in x]
    return x


def _key_records(atlas: dict) -> dict[str, dict]:
    return {r["id"]: stable(r) for r in atlas.get("records", [])}


def _key_cells(atlas: dict) -> dict[tuple, dict]:
    return {(c.get("sub_area"), c.get("model_id"), c.get("compute_tier")): stable(c) for c in atlas.get("cells", [])}


def _ref(r: dict) -> dict:
    # previous_model_id is the frontier of whatever atlas.json the build found on disk, i.e. a
    # build-to-build note rather than data; it differs between two builds of the same data
    return {k: v for k, v in stable(r).items() if k != "previous_model_id"}


def _key_refs(atlas: dict) -> dict[tuple, dict]:
    return {(r.get("sub_area"), r.get("metric"), r.get("reference_scope"), r.get("frontier")): _ref(r)
            for r in atlas.get("references", [])}


def subs_of(r: dict) -> set[str]:
    return {r.get("sub_area")} | set(r.get("secondary_sub_areas") or [])


def lost_models(main: dict, new: dict) -> list[str]:
    """Models published now that the new build no longer has."""
    return sorted({r["model_id"] for r in main.get("records", [])} - {r["model_id"] for r in new.get("records", [])})


def changed_records(main: dict, base: dict) -> int:
    a, b = _key_records(main), _key_records(base)
    return sum(a.get(k) != b.get(k) for k in set(a) | set(b))


def check(old: dict, new: dict, ids: set[str]) -> dict:
    affected = set()
    for r in new.get("records", []):
        if r["model_id"] in ids:
            affected |= subs_of(r)
    out: dict = {"new_models": sorted(ids), "affected_sub_areas": sorted(s for s in affected if s),
                 "in_atlas": sorted({r["model_id"] for r in new.get("records", []) if r["model_id"] in ids})}
    outside: Counter = Counter()
    inside: Counter = Counter()
    examples: list[str] = []
    for kind, fn, subs in (("records", _key_records, subs_of),
                           ("cells", _key_cells, lambda c: {c.get("sub_area")}),
                           ("references", _key_refs, lambda r: {r.get("sub_area")})):
        a, b = fn(old), fn(new)
        for k in set(a) | set(b):
            x, y = a.get(k), b.get(k)
            if x == y:
                continue
            s = subs(y or x)
            if y and x:
                s = s | subs(x)
            if s & affected:
                inside[kind] += 1
            else:
                outside[kind] += 1
                if len(examples) < 20:
                    examples.append(f"{kind}: {k} ({'added' if not x else 'removed' if not y else 'changed'})")
    out.update({"changed_inside": dict(inside), "changed_outside": dict(outside),
                "outside_examples": examples, "local": not outside})
    for f in ("schema_version", "atlas_version"):
        if old.get(f) != new.get(f):
            out["local"] = False
            out["outside_examples"].append(f"{f}: {old.get(f)} -> {new.get(f)}")
    return out


def render(res: dict) -> str:
    L = ["## Live update scope", "",
         f"- New models: {len(res['new_models'])} admitted, {len(res['in_atlas'])} in the rebuilt atlas",
         f"- Affected sub-areas (rebuilt whole): {', '.join(res['affected_sub_areas']) or 'none'}",
         f"- Changed inside them: {res['changed_inside'] or 'nothing'}",
         f"- Changed anywhere else: {res['changed_outside'] or 'nothing'}",
         f"- Verdict: {'LOCAL (safe to merge unattended)' if res['local'] else 'NOT LOCAL (needs review)'}"]
    if "changed_by_main" in res:
        L.insert(-1, f"- Records changed by code, curated files or measurements already on main: {res['changed_by_main']}")
    if res.get("lost"):
        L += ["", f"{len(res['lost'])} published models are missing from this build (first 50):", ""]
        L += [f"- `{m}`" for m in res["lost"][:50]]
    if res["outside_examples"]:
        L += ["", "Changes outside the affected sub-areas (first 20):", ""]
        L += [f"- {e}" for e in res["outside_examples"]]
    return "\n".join(L) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--old", required=True)
    ap.add_argument("--new", required=True)
    ap.add_argument("--ids", required=True, help="file with one model id per line")
    ap.add_argument("--out", required=True)
    ap.add_argument("--main", help="published atlas.json: no model in it may disappear")
    ap.add_argument("--md", help="also write the markdown summary here")
    a = ap.parse_args(argv)
    ids = {x.strip() for x in Path(a.ids).read_text().splitlines() if x.strip()}
    old, new = json.loads(Path(a.old).read_text()), json.loads(Path(a.new).read_text())
    res = check(old, new, ids)
    if a.main:
        main_atlas = json.loads(Path(a.main).read_text())
        res["changed_by_main"] = changed_records(main_atlas, old)
        res["lost"] = lost_models(main_atlas, new)
        res["local"] = res["local"] and not res["lost"]
    Path(a.out).write_text(json.dumps(res, indent=1))
    md = render(res)
    if a.md:
        Path(a.md).write_text(md)
    print(md)
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as fh:
            fh.write(f"local={'true' if res['local'] else 'false'}\n"
                     f"affected={','.join(res['affected_sub_areas'])}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
