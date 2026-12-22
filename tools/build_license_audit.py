"""Build curated/license_audit.yaml from the audit sources and check them.

Sources (human/assistant-edited):
  curated/license_audit/licenses.yaml  one entry per license text: tier, conditions with the
                                       verbatim clause, use-case verdicts, treatment note
  curated/license_audit/families.yaml  one entry per model family: which license governs it,
                                       repos checked, repo_id_patterns, gating, notes
  data/license_texts/<file>            the license texts the clauses are quoted from

Output (read by pipeline/classify.py): curated/license_audit.yaml, one flattened entry per
family, plus open_questions for tier E.

Checks (exit 1 on failure, so CI catches drift):
  * every quoted clause appears verbatim (whitespace-normalised) in its license text file
  * every clause is at most 2 sentences
  * the tier agrees with the decision procedure in 03_license_tiers.md given the conditions
  * every family points to a known license; every family has a source URL and date

NOT LEGAL ADVICE.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "curated" / "license_audit"
TEXTS = ROOT / "data" / "license_texts"
OUT = ROOT / "curated" / "license_audit.yaml"

TIERS = {"A", "B", "C", "D", "E"}
CONDITIONS = {"mau_cap", "attribution", "naming_restriction", "aup", "maas_restriction",
              "region_exclusion", "output_use_restriction", "copyleft_scope", "non_commercial", "registration"}
B_CONDS = {"mau_cap", "naming_restriction", "aup", "maas_restriction", "region_exclusion",
           "output_use_restriction", "registration"}
USE_CASES = ("internal_tool", "saas", "on_device", "finetune_redistribute", "api_resale")
VERDICTS = {"allowed", "conditional", "prohibited", "unclear"}


def norm(s: str) -> str:
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"[*_`\\]", "", s)  # markdown emphasis/escapes in .md license files
    return re.sub(r"\s+", " ", s).strip().lower()


def sentences(s: str) -> int:
    # Count sentence ends followed by a capital letter / end; ignore "e.g." "i.e." "Inc." etc.
    t = re.sub(r"\b(e\.g|i\.e|etc|Inc|Ltd|Co|vs|No|U\.S|cf|Sec|art)\.", "X", s)
    t = re.sub(r"\b[a-zA-Z]\.(?=\s)", "X", t)       # single-letter list markers "a."
    t = re.sub(r"\d+\.(?=\d|\s)", "X", t)           # "1." "2.5"
    return max(1, len(re.findall(r"[.!?](\s+[\"'(A-Z]|\s*$)", t.strip())))


def expected_tier(conds: set[str]) -> str:
    if "non_commercial" in conds:
        return "D"
    if "copyleft_scope" in conds:
        return "C"
    if conds & B_CONDS:
        return "B"
    return "A"


def check(licenses: dict, families: list) -> list[str]:
    errs = []
    text_cache: dict[str, str] = {}
    for lid, lic in licenses.items():
        tier = lic.get("tier")
        if tier not in TIERS:
            errs.append(f"{lid}: bad tier {tier}")
        conds = set()
        for c in lic.get("conditions") or []:
            ctype = c.get("type")
            if ctype not in CONDITIONS:
                errs.append(f"{lid}: unknown condition {ctype}")
            conds.add(ctype)
            clause = c.get("clause")
            if not clause:
                errs.append(f"{lid}/{ctype}: missing clause")
                continue
            if sentences(clause) > 2:
                errs.append(f"{lid}/{ctype}: clause has more than 2 sentences")
            src = c.get("text_file") or lic.get("text_file")
            if not src:
                errs.append(f"{lid}/{ctype}: no text_file to verify the clause against")
                continue
            if src not in text_cache:
                p = TEXTS / src
                if not p.exists():
                    errs.append(f"{lid}: text file {src} missing")
                    text_cache[src] = ""
                    continue
                text_cache[src] = norm(p.read_text(errors="replace"))
            if text_cache[src] and norm(clause) not in text_cache[src]:
                errs.append(f"{lid}/{ctype}: clause not found verbatim in {src}: {clause[:80]}...")
        if tier in TIERS - {"E"}:
            exp = expected_tier(conds)
            # Strict policy: the audit may classify MORE conservatively than the conditions
            # imply (e.g. CC-BY-4.0 -> B*), but only with a treatment_note.
            order = "ABCDE"
            if exp != tier:
                stricter = order.index(tier) > order.index(exp) or (tier == "B" and exp == "A")
                if not (stricter and lic.get("treatment_note")):
                    errs.append(f"{lid}: tier {tier} but conditions imply {exp}"
                                f"{' (stricter tier needs a treatment_note)' if stricter else ''}")
        uc = lic.get("use_cases") or {}
        for k in USE_CASES:
            if uc.get(k) not in VERDICTS:
                errs.append(f"{lid}: use case {k} has verdict {uc.get(k)!r}")
        if not lic.get("url"):
            errs.append(f"{lid}: no url")
    seen = set()
    for f in families:
        name = f.get("family")
        if name in seen:
            errs.append(f"duplicate family {name}")
        seen.add(name)
        if f.get("license") not in licenses:
            errs.append(f"{name}: unknown license {f.get('license')}")
        if not f.get("source_url"):
            errs.append(f"{name}: no source_url")
        if not f.get("last_checked"):
            errs.append(f"{name}: no last_checked")
    return errs


def build(licenses: dict, families: list) -> dict:
    out = []
    for f in families:
        lic = licenses[f["license"]]
        tier = f.get("tier_override") or lic["tier"]
        entry = {
            "family": f["family"],
            "display_name": f.get("display_name"),
            "area": f.get("area"),
            "license_id": lic.get("spdx") or f["license"],
            "license_name": lic["name"],
            "license_url": lic["url"],
            "tier": tier,
            "conditions": [{"type": c["type"], "clause": " ".join(c["clause"].split())}
                           for c in lic.get("conditions") or []],
            "use_cases": dict(lic["use_cases"]),
            "use_case_notes": lic.get("use_case_notes"),
            "treatment_note": f.get("treatment_note") or lic.get("treatment_note"),
            "open_question": (f.get("open_question") or lic.get("open_question")) if tier == "E" else None,
            "gated_access": bool(f.get("gated_access", False)),
            "repos_checked": f.get("repos_checked") or [],
            "repo_id_patterns": f.get("repo_id_patterns") or [],
            "source_url": f["source_url"],
            "notes": f.get("notes"),
            "hf_license_tags": f.get("hf_license_tags"),
            "downloads_30d": f.get("downloads_30d"),
            "selected_because": f.get("selected_because"),
            "edge_member": f.get("edge_member"),
            "fits_16gb_member": f.get("fits_16gb_member"),
            "min_params_b": f.get("min_params_b"),
            "confidence": f.get("confidence") or lic.get("confidence", "medium"),
            "reviewed_by": f.get("reviewed_by", "claude-draft (owner review pending)"),
            "last_checked": str(f["last_checked"]),
        }
        out.append({k: v for k, v in entry.items() if v not in (None, [], {})} | {
            "gated_access": entry["gated_access"]})
    open_q = [{"family": e["family"], "license_id": e["license_id"],
               "question": next((f.get("open_question") for f in families if f["family"] == e["family"]), None)
               or licenses[next(f["license"] for f in families if f["family"] == e["family"])].get("open_question")}
              for e in out if e["tier"] == "E"]
    counts = {t: sum(1 for e in out if e["tier"] == t) for t in "ABCDE"}
    return {
        "version": "0.3.0",
        "status": "draft (assistant audit, owner review pending)",
        "not_legal_advice": "Tiers summarise our reading of each license text and quote the clause that drives "
                            "the decision. Deployers must read the license and consult counsel.",
        "generated_by": "tools/build_license_audit.py from curated/license_audit/{licenses,families}.yaml",
        "tier_counts": counts,
        # every audited license text, for models outside the audited families that carry it
        "licenses": {lid: {k: v for k, v in {
            "license_id": lic.get("spdx") or lid, "license_name": lic["name"], "license_url": lic["url"], "tier": lic["tier"],
            "conditions": [{"type": c["type"], "clause": " ".join(c["clause"].split())} for c in lic.get("conditions") or []],
            "use_cases": dict(lic["use_cases"]), "use_case_notes": lic.get("use_case_notes"),
            "treatment_note": lic.get("treatment_note")}.items() if v not in (None, {})} for lid, lic in licenses.items()},
        "families": out,
        "open_questions": open_q,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="only check; do not write the output")
    args = ap.parse_args()
    licenses = {l["id"]: l for l in yaml.safe_load((SRC / "licenses.yaml").read_text())["licenses"]}
    families = yaml.safe_load((SRC / "families.yaml").read_text())["families"]
    errs = check(licenses, families)
    for e in errs:
        print("ERROR", e)
    if errs:
        return 1
    data = build(licenses, families)
    header = ("# GENERATED by tools/build_license_audit.py. Do not edit by hand: edit\n"
              "# curated/license_audit/licenses.yaml and families.yaml, then run\n"
              "#   python tools/build_license_audit.py\n# NOT LEGAL ADVICE.\n")
    rendered = header + yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=110)
    if args.check:
        if OUT.exists() and OUT.read_text() != rendered:
            print("ERROR curated/license_audit.yaml is stale; run python tools/build_license_audit.py")
            return 1
        print(f"ok: {len(licenses)} licenses, {len(families)} families, tiers {data['tier_counts']}")
        return 0
    OUT.write_text(rendered)
    print(f"wrote {OUT.relative_to(ROOT)}: {len(families)} families, tiers {data['tier_counts']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
