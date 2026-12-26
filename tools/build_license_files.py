"""Which audited license a repository's own LICENSE file is, for models whose Hub tag does not say.

Reads the license files that tools/license_scan.py saved (data/license_scan/) and writes
curated/license_files.yaml: model id -> {license, file or link}. Read by pipeline/license_lineage.py through
pipeline/classify.py, only for a model with no Hub license tag, or with "other" and a license name the
rules do not know. A file is matched when it is nearly word for word an audited text (three-word overlap of at
least MIN_OVERLAP) and holds every clause the audit quotes from that text. With several license files the
strictest one counts, and a file that is a permissive license only counts when there is no tag at all: a
publisher who tags a repository "other" is saying that more than the permissive text applies. It does not count
either when the card's own words on the license name another one: the file is then often the license of the code.

NOT LEGAL ADVICE.  Usage: python tools/build_license_files.py [--check]
"""
from __future__ import annotations

import argparse
import gzip
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT)]
from build_license_audit import TEXTS, norm  # noqa: E402

SCAN = ROOT / "data" / "license_scan"
OUT = ROOT / "curated" / "license_files.yaml"
MIN_OVERLAP = 0.9
LICENSE_FILE = re.compile(r"(licen[cs]e|copying)", re.I)
NOT_ITS_LICENSE = re.compile(r"(third|notice|code|dependenc|_zh|policy)", re.I)


def shingles(text: str) -> set[tuple[str, ...]]:
    w = re.findall(r"\w+", norm(text))
    return set(zip(w, w[1:], w[2:]))


def match_texts(texts: dict[str, str], licenses: dict[str, dict]) -> dict[str, str]:
    """text id -> audited license id"""
    audited = {}
    for lid, lic in licenses.items():
        f = TEXTS / (lic.get("text_file") or "-")
        if f.is_file() and lic["tier"] != "E" and not f.name.startswith("web_") and not f.name.startswith("card_"):
            audited[lid] = (shingles(f.read_text(errors="replace")),
                            [norm(c["clause"]) for c in lic.get("conditions") or [] if not c.get("text_file")])
    out = {}
    for tid, text in texts.items():
        s, flat = shingles(text), norm(text)
        best = max(((len(s & a) / max(len(s | a), 1), lid) for lid, (a, clauses) in audited.items()
                    if all(c in flat for c in clauses)), default=(0, None))
        if best[0] >= MIN_OVERLAP:
            out[tid] = best[1]
    return out


def card_agrees(lid: str, lines: list[str] | None) -> bool:
    """False if the card talks about its license without naming this permissive one, or names a separate model license."""
    text = " ".join(lines or []).lower()
    return not text or (lid.split("-")[0].lower() in re.findall(r"[a-z]+", text) and not re.search(r"model[ _-]license|license-model", text))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="fail if the output is out of date")
    args = ap.parse_args()
    licenses = {x["id"]: x for x in yaml.safe_load(
        (ROOT / "curated" / "license_audit" / "licenses.yaml").read_text())["licenses"]}
    with gzip.open(SCAN / "texts.json.gz", "rt") as f:
        texts = json.load(f)
    with gzip.open(SCAN / "scan.jsonl.gz", "rt") as f:
        rows = [json.loads(x) for x in f]
    rules = yaml.safe_load((ROOT / "config" / "license_rules.yaml").read_text())
    names = {str(n).lower() for ns in rules["license_names"].values() for n in ns}
    links = rules["license_links"]
    todo, linked = {}, {}
    said = {r["model_id"]: r.get("license_lines") for r in rows}
    for r in rows:
        tag = r.get("license")
        tag = (tag[0] if isinstance(tag, list) and tag else tag) or None
        if tag not in (None, "other", "unknown") or str(r.get("license_name") or "").lower() in names:
            continue
        files = {n: t for n, t in (r.get("files") or {}).items()
                 if t in texts and LICENSE_FILE.search(n) and not NOT_ITS_LICENSE.search(n)}
        if files:
            todo[r["model_id"]] = (tag, files)
        else:
            where = " ".join([r.get("license_link") or "", *(r.get("license_lines") or [])]).lower()
            hit = next((lid for part, lid in links.items() if part.lower() in where), None)
            if hit:
                linked[r["model_id"]] = {"license": hit, "link": next(p for p in links if p.lower() in where)}
    known = match_texts({t: texts[t] for _, fs in todo.values() for t in fs.values()}, licenses)
    out = dict(linked)
    for mid, (tag, files) in sorted(todo.items()):
        # one unread text among them could be the stricter one, so every file must be known
        if any(t not in known for t in files.values()):
            continue
        name, lid = max(((n, known[t]) for n, t in files.items()), key=lambda x: ("ABCD".index(licenses[x[1]]["tier"]), x[0]))
        if licenses[lid]["tier"] == "A" and (tag is not None or not card_agrees(lid, said.get(mid))):
            continue
        out[mid] = {"license": lid, "file": name}
    body = yaml.safe_dump({"models": out}, sort_keys=True, allow_unicode=True, width=110)
    text = ("# GENERATED by tools/build_license_files.py from data/license_scan/. Do not edit by hand.\n"
            "# The license file in each repository, matched to a license text the audit has read. NOT LEGAL ADVICE.\n" + body)
    if args.check:
        if not OUT.exists() or OUT.read_text() != text:
            print("ERROR curated/license_files.yaml is stale; run python tools/build_license_files.py")
            return 1
        print(f"ok: {len(out)} models")
        return 0
    OUT.write_text(text)
    print(f"wrote {OUT.relative_to(ROOT)}: {len(out)} models")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
