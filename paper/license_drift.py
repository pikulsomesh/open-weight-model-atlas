"""License tiers across two snapshots (paper appendix "Do license tiers change between snapshots?").

Compares the license fields of every checkpoint (atlas record: an original or one published file) that is
in both a previous build and the analysed build. Existing data only; nothing is fetched or run.

The previous build is stored as a small extract (docs/reports/license_fields_<sha8>.csv.gz, one row per
record, <sha8> = SHA-256 prefix of that build's atlas.json), so the comparison does not need the 60 MB
atlas file. Make an extract with
    python paper/license_drift.py --extract path/to/atlas.json

What counts as a change, per record in both builds:
  tier       license_tier differs (A-E). Direction: toward stricter (later letter) or looser.
  license    license_id differs (the Hub tag the build read, or the curated audit's id).
  other      only conditions, decision, gating or the treatment note differ (tier and id unchanged).
Each tier change gets a cause from the fields alone:
  retag      the original's license_id changed (the publisher changed the card's license tag);
  tagged     the original had no usable tag before (decision default_e) and has one now;
  repackage  a third-party file whose own tag disagreed with the original's (held at E by the
             repackage rule) and no longer does, or the reverse; the license_id is the original's in both.
             The atlas does not store the file's own tag, so this cause cannot tell a real retag from a
             build that did not read the tag (see FLAG below).
  audit      the curated audit entry changed (decision curated in either build).

Keys are prefixed "x.licsnap."; table tab_x_licsnap.tex (transition matrix + every tier change).
Called from figures.py after robustness.run; standalone:
    python paper/license_drift.py [--atlas site/data/atlas.json] [--prev docs/reports/license_fields_*.csv.gz]
"""
from __future__ import annotations

import csv
import gzip
import hashlib
import io
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# the 2026-12-09 build (data-build commit 4b52f36, atlas.json SHA-256 4e42258b...), the paper's snapshot
# before snapshot 2; at submission point this at the 2026-12 snapshot and analyse 2027-01.
PREV = ROOT / "docs/reports/license_fields_4e42258b.csv.gz"
PREV_DATE = "2026-12-09"   # generated_at of that build (the extract does not store it)
FIELDS = ["id", "model_id", "family", "quant_method", "variant_repo_id", "license_id", "license_tier",
          "license_conditions", "license_decision", "gated_access", "license_treatment_note"]
TIERS = "ABCDE"
COMMERCIAL = set("AB")
# Clauses quoted in the appendix; checked verbatim against the stored license texts so the quote cannot drift.
CLAUSES = {"CC-BY-NC-4.0 s2(a)(1)(A)": ("data/license_texts/spdx_CC-BY-NC-4.0.txt",
                                        "reproduce and Share the Licensed Material, in whole or in part, for "
                                        "NonCommercial purposes only"),
           "CC-BY-NC-4.0 s1(i)": ("data/license_texts/spdx_CC-BY-NC-4.0.txt",
                                  "NonCommercial means not primarily intended for or directed towards commercial "
                                  "advantage or monetary compensation")}


def sha8(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()[:8]


def row(r):
    out = {k: r.get(k) for k in FIELDS}
    out["license_conditions"] = ";".join(sorted(r.get("license_conditions") or []))
    out["gated_access"] = str(bool(r.get("gated_access")))
    out["license_treatment_note"] = r.get("license_treatment_note") or ""
    return {k: ("" if v is None else str(v)) for k, v in out.items()}


def extract(atlas_path, out_dir=ROOT / "docs/reports"):
    atlas = json.loads(Path(atlas_path).read_text())
    path = Path(out_dir) / f"license_fields_{sha8(atlas_path)}.csv.gz"
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=FIELDS, lineterminator="\n")
    w.writeheader()
    for r in sorted(atlas["records"], key=lambda r: r["id"]):
        w.writerow(row(r))
    with gzip.GzipFile(path, "wb", mtime=0) as f:     # mtime=0: byte-identical on rebuild
        f.write(buf.getvalue().encode())
    return path


def load_prev(path):
    with gzip.open(path, "rt", newline="") as f:
        return {r["id"]: r for r in csv.DictReader(f)}


def cause(a, b):
    if "curated" in (a["license_decision"], b["license_decision"]):
        return "audit"
    if a["quant_method"] != "none" and a["license_id"] == b["license_id"]:
        return "repackage"
    if a["license_decision"] == "default_e":
        return "tagged"
    return "retag"


def compare(atlas, prev):
    # hand-resolved leaderboard rows (figures.apply_hand_resolution) are not cataloged checkpoints
    cur = {r["id"]: row(r) for r in atlas["records"] if not r.get("hand_resolved")}
    both = sorted(set(cur) & set(prev))
    trans = Counter((prev[i]["license_tier"], cur[i]["license_tier"]) for i in both)
    changes, lic_only, other = [], 0, Counter()
    for i in both:
        a, b = prev[i], cur[i]
        if a["license_tier"] != b["license_tier"]:
            changes.append({"id": i, "model_id": b["model_id"], "family": b["family"],
                            "quant": b["quant_method"], "repo": b["variant_repo_id"],
                            "tier0": a["license_tier"], "tier1": b["license_tier"],
                            "lic0": a["license_id"], "lic1": b["license_id"], "cause": cause(a, b),
                            "stricter": TIERS.index(b["license_tier"]) > TIERS.index(a["license_tier"])})
        elif a["license_id"] != b["license_id"]:
            lic_only += 1
        else:
            for f in ("license_conditions", "license_decision", "gated_access", "license_treatment_note"):
                if a[f] != b[f]:
                    other[f] += 1
    return {"cur": cur, "both": both, "trans": trans, "changes": changes, "lic_only": lic_only,
            "other": other, "only_prev": sorted(set(prev) - set(cur)), "only_cur": sorted(set(cur) - set(prev))}


def check_clauses(root=ROOT):
    for lic, (rel, text) in CLAUSES.items():
        body = " ".join((Path(root) / rel).read_text().split())
        if text not in body:
            raise SystemExit(f"license_drift: clause for {lic} not found verbatim in {rel}")


def esc(s):
    return str(s).replace("\\", r"\textbackslash{}").replace("&", r"\&").replace("_", r"\_").replace("%", r"\%")


CAUSE_TXT = {"retag": "card's license tag changed", "tagged": "license tag added to the card",
             "repackage": "repackage check no longer fires", "audit": "curated audit entry changed"}
# treatment note that classify.py writes when a repackage's own tag differs from its original's
FLAG = "* A quantized or repackaged"


def set_numbers(R, prev, nums, prev_path, atlas_date=None):
    ch, both = R["changes"], R["both"]
    models_prev = {p["model_id"] for p in prev.values()}
    models_cur = {r["model_id"] for r in R["cur"].values()}
    nums.set("x.licsnap.prev.sha", Path(prev_path).stem.split("_")[-1].replace(".csv", ""))
    nums.set("x.licsnap.prev.date", PREV_DATE)
    try:
        from datetime import date
        d1 = str(atlas_date or "")[:10]
        nums.set("x.licsnap.days", (date.fromisoformat(d1) - date.fromisoformat(PREV_DATE)).days)
    except ValueError:
        pass
    nums.set("x.licsnap.both", len(both), "{:,}")
    nums.set("x.licsnap.models.both", len(models_prev & models_cur), "{:,}")
    nums.set("x.licsnap.onlyprev", len(R["only_prev"]), "{:,}")
    nums.set("x.licsnap.onlycur", len(R["only_cur"]), "{:,}")
    nums.set("x.licsnap.models.gone", len(models_prev - models_cur), "{:,}")
    nums.set("x.licsnap.changed", len(ch))
    nums.set("x.licsnap.changed.pct", 100 * len(ch) / len(both) if both else None, "{:.2f}")
    nums.set("x.licsnap.changed.models", len({c["model_id"] for c in ch}))
    nums.set("x.licsnap.changed.families", len({c["family"] for c in ch}))
    nums.set("x.licsnap.stricter", sum(c["stricter"] for c in ch))
    nums.set("x.licsnap.looser", sum(not c["stricter"] for c in ch))
    lost = [c for c in ch if c["tier0"] in COMMERCIAL and c["tier1"] not in COMMERCIAL]
    gained = [c for c in ch if c["tier0"] not in COMMERCIAL and c["tier1"] in COMMERCIAL]
    nums.set("x.licsnap.comm.lost", len(lost))
    nums.set("x.licsnap.comm.gained", len(gained))
    nums.set("x.licsnap.comm.same", len(ch) - len(lost) - len(gained))
    for k in CAUSE_TXT:
        nums.set(f"x.licsnap.cause.{k}", sum(c["cause"] == k for c in ch))
    nums.set("x.licsnap.liconly", R["lic_only"])
    nums.set("x.licsnap.gating", R["other"].get("gated_access", 0))
    nums.set("x.licsnap.noteonly", R["other"].get("license_treatment_note", 0))
    cur_dec = Counter(r["license_decision"] for i, r in R["cur"].items() if i in prev)
    fam_prev = {p["family"] for p in prev.values()}
    nums.set("x.licsnap.families.both", len(fam_prev & {r["family"] for r in R["cur"].values()}), "{:,}")
    flag = lambda r: r["license_treatment_note"].startswith(FLAG)
    nums.set("x.licsnap.flag.prev", sum(flag(p) for p in prev.values()))
    nums.set("x.licsnap.flag.cur", sum(flag(r) for r in R["cur"].values()))
    nums.set("x.licsnap.flag.cleared", sum(flag(prev[i]) and not flag(R["cur"][i]) for i in both))
    nums.set("x.licsnap.flag.added", sum(flag(R["cur"][i]) and not flag(prev[i]) for i in both))
    cl = {R["cur"][i]["variant_repo_id"] for i in both if flag(prev[i]) and not flag(R["cur"][i])}
    nums.set("x.licsnap.flag.cleared.repos", len(cl))
    nums.set("x.licsnap.curated.both", cur_dec.get("curated", 0), "{:,}")
    # the relicensed original with the clearest change (commercial -> non-commercial), named for the text
    relic = sorted([c for c in ch if c["cause"] == "retag"], key=lambda c: (not c["stricter"], c["id"]))
    if relic:
        c = relic[0]
        nums.set("x.licsnap.relic.model", c["model_id"])
        nums.set("x.licsnap.relic.lic0", c["lic0"])
        nums.set("x.licsnap.relic.lic1", c["lic1"])
        nums.set("x.licsnap.relic.tier0", c["tier0"])
        nums.set("x.licsnap.relic.tier1", c["tier1"])
        nums.set("x.licsnap.relic.files", sum(x["model_id"] == c["model_id"] for x in ch))


def table(R, out):
    tiers_seen = TIERS
    L = [r"\begin{tabular}{@{}l" + "r" * len(tiers_seen) + r"@{}}", r"\toprule",
         r" & \multicolumn{" + str(len(tiers_seen)) + r"}{c}{Tier in the analysed snapshot} \\",
         r"\cmidrule(l){2-" + str(len(tiers_seen) + 1) + "}",
         "Previous tier & " + " & ".join(tiers_seen) + r" \\", r"\midrule"]
    for t0 in tiers_seen:
        cells = []
        for t1 in tiers_seen:
            n = R["trans"].get((t0, t1), 0)
            s = f"{n:,}" if n else "--"
            cells.append(s if t0 == t1 or not n else r"\textbf{" + s + "}")
        L.append(f"{t0} & " + " & ".join(cells) + r" \\")
    L += [r"\bottomrule", r"\end{tabular}"]
    (Path(out) / "tab_x_licsnap.tex").write_text("\n".join(L) + "\n")
    rag = r">{\raggedright\arraybackslash}"
    rows = [r"\begin{tabular}{@{}" + rag + "p{3.3cm}l" + rag + "p{2.0cm}" + rag + r"p{1.9cm}@{}}", r"\toprule",
            r"Checkpoint & Tier & License tag & Cause \\", r"\midrule"]
    for c in sorted(R["changes"], key=lambda c: (c["model_id"], c["id"])):
        q = c["id"].split("::")[-1]
        if c["quant"] == "none":
            name = esc(c["model_id"])
        elif c["repo"] == c["model_id"]:   # quantized at load from the original's own weights
            name = esc(c["model_id"]) + " (" + esc(q) + ")"
        else:
            name = esc(c["model_id"]) + " (" + esc(q) + " file from " + esc(c["repo"]) + ")"
        tag = esc(c["lic0"]) if c["lic0"] == c["lic1"] else esc(c["lic0"]) + r" $\to$ " + esc(c["lic1"])
        rows.append(rf"{name} & {c['tier0']} $\to$ {c['tier1']} & {tag} & "
                    rf"{CAUSE_TXT[c['cause']]} \\")
    if not R["changes"]:
        rows.append(r"\multicolumn{4}{@{}l}{No checkpoint changed tier.} \\")
    rows += [r"\bottomrule", r"\end{tabular}"]
    (Path(out) / "tab_x_licsnap_list.tex").write_text("\n".join(rows) + "\n")


def run(atlas, nums, out, root=ROOT, prev_path=PREV):
    if not Path(prev_path).exists():
        return None
    check_clauses(root)
    prev = load_prev(prev_path)
    R = compare(atlas, prev)
    set_numbers(R, prev, nums, prev_path, atlas.get("generated_at"))
    table(R, out)
    summary = {k: R[k] for k in ("changes", "lic_only")}
    summary.update({"both": len(R["both"]), "other": dict(R["other"]),
                    "transitions": {f"{a}->{b}": n for (a, b), n in sorted(R["trans"].items())}})
    (Path(out) / "license_drift.json").write_text(json.dumps(summary, indent=1) + "\n")
    return R


def main(argv=None):
    import argparse
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--atlas", default=str(ROOT / "site/data/atlas.json"))
    ap.add_argument("--prev", default=str(PREV))
    ap.add_argument("--out", default=str(Path(__file__).resolve().parent / "generated"))
    ap.add_argument("--extract", help="write the license-field extract of this atlas.json and exit")
    a = ap.parse_args(argv)
    if a.extract:
        print(extract(a.extract))
        return
    from figures import Numbers
    nums = Numbers(False)
    Path(a.out).mkdir(parents=True, exist_ok=True)
    R = run(json.loads(Path(a.atlas).read_text()), nums, a.out, ROOT, a.prev)
    for k, v in sorted(nums.vals.items()):
        print(k, "=", v)
    for c in (R or {}).get("changes", []):
        print(c)


if __name__ == "__main__":
    main()
