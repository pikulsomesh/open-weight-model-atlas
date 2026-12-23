#!/usr/bin/env python3
"""Observed turnover: how the atlas's best pick per task and device moved between the builds published on main, and why.

Every build of site/data/atlas.json on the first-parent history of main is read once and kept as a compact state in
cache/ (so a weekly rerun only reads the new builds). A slot is a task and a device tier; its best pick is the scored
model that fits with the highest normalized score (the site's rule; equal scores go to the faster model).

A change of best pick is put in one class by a counterfactual check:
  1. Would the old pick still lead if it had kept its place and score?  yes -> the cause is what happened to the old pick:
     gone / moved task / no longer fits / score withdrawn / score lowered.
  2. otherwise the cause is what brought the new pick: new to the catalog (released in the FRESH days before it was
     added, or older = catalog sweep), new score on a cataloged model, now fits, or score raised.
Classes are then grouped: RELEASE (the only one that is progress in the field that the atlas saw happen), EVALUATION
(a source scored a model after the previous build), COVERAGE (the atlas caught up on older models or scores) and
RECORD (a correction to the atlas's own records or scoring).

Usage: python3 observed.py --repo <clone of the public repo> [--ref origin/main]     writes results/observed.json"""
import argparse, gzip, json, subprocess
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
FRESH = 60                   # days, as on the site's What's new page
FULL_SCOPE = "2026-12-08"    # first build with all 24 tasks on main (PR 57); earlier builds are construction
GOOD = ("fits", "tight")
OUTSIDE = ("PUBLISHED", "MEASURED")


def git(repo, *a):
    return subprocess.run(["git", "-C", str(repo), *a], check=True, capture_output=True, text=True).stdout


def read_atlas(repo, sha):
    """The atlas of one commit: compressed since 2026-12, the plain file before that."""
    got = subprocess.run(["git", "-C", str(repo), "show", f"{sha}:site/data/atlas.json.gz"], capture_output=True)
    return json.loads(gzip.decompress(got.stdout) if got.returncode == 0 else git(repo, "show", f"{sha}:site/data/atlas.json"))


def compact(atlas):
    orig, scored = {}, {}
    for r in atlas["records"]:
        m = r["model_id"]
        if r.get("quant_method") == "none" or m not in orig:
            orig[m] = dict(role=r.get("role"), task=r.get("sub_area"), also=r.get("secondary_sub_areas") or [],
                           rel=r.get("release_date"), tier=r.get("license_tier"))
        if r.get("quant_method") == "none":
            rs = {k: [v.get("value"), v.get("as_of"), v.get("evidence_level"),
                      str(v.get("settings") or "")[:40]] for k, v in (r.get("raw_scores") or {}).items() if v.get("value") is not None}
            if rs:
                scored[m] = rs
    slots, fit = defaultdict(dict), defaultdict(dict)
    for c in atlas["cells"]:
        k, m = f"{c['sub_area']}|{c['compute_tier']}", c["model_id"]
        if m in scored or c.get("norm_score") is not None:
            fit[k][m] = c.get("feasibility")
        if orig.get(m, {}).get("role") == "edge" and c.get("feasibility") in GOOD and c.get("best_variant_id") and c.get("norm_score") is not None:
            slots[k][m] = [c["norm_score"], (c.get("speed") or {}).get("value") or -1]
    refs = {r["sub_area"] + "|" + (r.get("metric") or ""): [r["model_id"], r["value"]] for r in atlas.get("references", [])
            if r.get("frontier") == "overall"}
    return dict(generated=atlas["generated_at"], models=orig, scores=scored, slots=slots, fit=fit, refs=refs)


def cache(repo, sha):
    p = HERE / "cache" / f"{sha[:12]}.json.gz"
    if not p.exists():
        p.parent.mkdir(exist_ok=True)
        st = compact(read_atlas(repo, sha))
        with gzip.open(p, "wt") as f:
            json.dump(st, f)


def builds(repo, ref):
    out = []
    log = git(repo, "log", "--first-parent", "--reverse", "--format=%H%x09%cI%x09%s", ref, "--",
              "site/data/atlas.json", "site/data/atlas.json.gz")
    with ThreadPoolExecutor(2) as pool:            # git show waits on the network the first time; parsing is one core
        list(pool.map(lambda x: cache(repo, x.split("\t")[0]), log.splitlines()))
    for line in log.splitlines():
        sha, when, subj = line.split("\t", 2)
        p = HERE / "cache" / f"{sha[:12]}.json.gz"
        st = json.loads(gzip.open(p, "rt").read())
        kind = "daily" if "Live atlas update" in subj else "weekly" if "atlas refresh" in subj.lower() else "manual"
        out.append(dict(sha=sha[:9], when=when, subject=subj, kind=kind, st=st))
    # only rebuilds that moved the data forward (a merge can bring an older or identical file)
    keep = []
    for b in out:
        if not keep or b["st"]["generated"] > keep[-1]["st"]["generated"]:
            keep.append(b)
    return keep


def order(slot):
    return sorted(slot, key=lambda m: (-slot[m][0], -slot[m][1], m))


def why(k, a, b, old, new):
    """Class of a change of best pick old -> new in slot k between states a and b."""
    A, B = a["slots"].get(k, {}), b["slots"].get(k, {})
    task = k.split("|")[0]
    if old is None:
        return "coverage", "first scored model that fits"
    held = A[old][0]
    newscore = B[new][0] if new else None
    if old in B and new in A and A[old][0] == A[new][0] and B[old][0] == B[new][0]:
        return "tie", "equal scores, speed order"
    if new is None or newscore <= held:                 # the old pick would still lead: what happened to it?
        if old not in b["models"]:
            return "record", "old pick removed from the catalog"
        if old not in b["scores"]:
            return "record", "old pick's score withdrawn"
        if b["fit"].get(k, {}).get(old) not in GOOD and b["fit"].get(k, {}).get(old) is not None:
            return "record", "old pick no longer counted as fitting"
        if old not in B:
            return "record", "old pick moved to another task or no longer scored for it"
        return ("record", "scores re-normalized") if raw(a, old) == raw(b, old) else ("record", "old pick's score revised")
    if new not in a["models"]:                          # the new pick wins on its own
        rel, prev = b["models"][new]["rel"], date.fromisoformat(a["generated"][:10])
        if rel and date.fromisoformat(rel[:10]) >= prev - timedelta(days=FRESH):
            return "release", "new release"
        return "coverage", "older model added to the catalog"
    if new not in A:
        ra, rb = raw(a, new), raw(b, new)
        gained = [m for m in rb if m not in ra]
        if gained:
            fresh = any((rb[m][1] or "") > a["generated"][:10] and rb[m][2] == "PUBLISHED" for m in gained)
            return ("evaluation", "source scored a cataloged model") if fresh else ("coverage", "existing model scored or its score found")
        if a["fit"].get(k, {}).get(new) not in GOOD:
            return "record", "new pick now counted as fitting"
        return "record", "new pick moved to this task or newly eligible"
    return ("record", "scores re-normalized") if raw(a, new) == raw(b, new) else ("record", "new pick's score revised")


def raw(st, m):
    return {k: v[:3] for k, v in st["scores"].get(m, {}).items()}


def tau(x, y):
    """Kendall tau-b over the models scored in both builds."""
    from scipy.stats import kendalltau
    c = sorted(set(x) & set(y))
    if len(c) < 5:
        return None
    return float(kendalltau([x[m][0] for m in c], [y[m][0] for m in c]).statistic)


def analyse(bs, proxies):
    ev, steps, led = [], [], defaultdict(set)      # led: every model that has led the slot in an earlier build
    for A, B in zip(bs, bs[1:]):
        a, b = A["st"], B["st"]
        keys = sorted(k for k in set(a["slots"]) | set(b["slots"]) if k.split("|")[0] not in proxies)
        n = kept3 = tot3 = 0
        ts = []
        for k in keys:
            x, y = a["slots"].get(k, {}), b["slots"].get(k, {})
            ox, oy = order(x), order(y)
            if ox and oy:
                n += 1
                tot3 += min(3, len(ox))
                kept3 += len(set(ox[:3]) & set(oy[:3]))
                t = tau(x, y)
                if t is not None:
                    ts.append(t)
            old, new = (ox or [None])[0], (oy or [None])[0]
            led[k].add(old)
            if old != new:
                group, cause = ("record", "earlier pick restored") if old is None and new in led[k] else why(k, a, b, old, new)
                ev.append(dict(sha=B["sha"], when=B["when"][:10], kind=B["kind"], subject=B["subject"][:90], slot=k,
                               task=k.split("|")[0], device=k.split("|")[1], old=old, new=new, group=group, cause=cause,
                               old_score=x.get(old, [None])[0], new_score=y.get(new, [None])[0]))
        added = [m for m in b["models"] if m not in a["models"]]
        prev = date.fromisoformat(a["generated"][:10])
        steps.append(dict(sha=B["sha"], when=B["when"][:10], generated=b["generated"], kind=B["kind"], subject=B["subject"][:90],
                          phase="construction" if a["generated"][:10] < FULL_SCOPE else "published", slots=n,
                          added=len(added), added_edge=sum(b["models"][m]["role"] == "edge" for m in added),
                          added_edge_scored=sum(b["models"][m]["role"] == "edge" and m in b["scores"] for m in added),
                          added_fresh=sum(bool(b["models"][m]["rel"]) and date.fromisoformat(b["models"][m]["rel"][:10]) >= prev - timedelta(days=FRESH) for m in added),
                          removed=sum(m not in b["models"] for m in a["models"]),
                          top3_kept=kept3 / tot3 if tot3 else None, tau_median=sorted(ts)[len(ts) // 2] if ts else None,
                          changes=dict(Counter(e["group"] for e in ev if e["sha"] == B["sha"]))))
    return ev, steps


def summary(ev, steps):
    out = {}
    for ph in ("construction", "published"):
        sh = {s["sha"] for s in steps if s["phase"] == ph}
        e = [x for x in ev if x["sha"] in sh]
        st = [s for s in steps if s["phase"] == ph]
        out[ph] = dict(builds=len(st), first=st[0]["when"] if st else None, last=st[-1]["when"] if st else None,
                       slot_changes=len(e), groups=dict(Counter(x["group"] for x in e)),
                       causes=dict(Counter(f"{x['group']}: {x['cause']}" for x in e).most_common()),
                       task_changes=len({(x["sha"], x["task"], x["group"]) for x in e}),
                       task_groups=dict(Counter(g for _, _, g in {(x["sha"], x["task"], x["group"]) for x in e})),
                       added_edge=sum(s["added_edge"] for s in st), added_edge_scored=sum(s["added_edge_scored"] for s in st),
                       by_kind={k: dict(builds=sum(s["kind"] == k for s in st), changes=sum(x["kind"] == k for x in e),
                                        added_edge=sum(s["added_edge"] for s in st if s["kind"] == k),
                                        added_edge_scored=sum(s["added_edge_scored"] for s in st if s["kind"] == k))
                                for k in ("daily", "weekly", "manual")})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--ref", default="origin/main")
    a = ap.parse_args()
    import yaml
    t = yaml.safe_load((Path(a.repo) / "config/taxonomy.yaml").read_text())
    proxies = {s["id"] for ar in t["areas"] for s in ar["sub_areas"] if s.get("proxy_of")}
    bs = builds(a.repo, a.ref)
    ev, steps = analyse(bs, proxies)
    out = dict(first=bs[0]["st"]["generated"], last=bs[-1]["st"]["generated"], builds=len(bs), summary=summary(ev, steps), steps=steps, events=ev)
    (HERE / "results").mkdir(exist_ok=True)
    (HERE / "results/observed.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out["summary"], indent=1))


if __name__ == "__main__":
    main()
