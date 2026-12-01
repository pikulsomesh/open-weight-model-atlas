"""Export license texts for the Phase 4 audit, in batches of ~10 families per Markdown file.

Scope (00_plan.md Phase 4): the top families by downloads (default 150) plus every family
whose license tag is custom ("other", missing, or a bespoke family license that the rules
hold at tier E). For each family the batch file has:
  * the representative repo (most downloaded) and other member repos,
  * card metadata: license tag, license_name, license_link,
  * the verbatim text of LICENSE* / USE_POLICY* / NOTICE files in the repo (truncated),
  * the "License" section of the model card README, if any.
Gated repos need HF_TOKEN with the model's terms accepted; otherwise the file is marked
NOT FETCHED and the link is given. Output: curated/license_batches/batch_NN.md + index.md.

These files are raw inputs for the audit chats. They are not audit decisions and not legal advice.
"""
from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict

from pipeline._env import get_key
from pipeline.common import CURATED, RAW, Http, log, today

HF = "https://huggingface.co"
OUT = CURATED / "license_batches"
MAX_CHARS = 25000
STANDARD = {"apache-2.0", "mit", "bsd-2-clause", "bsd-3-clause", "cc0-1.0"}
AUDIT_PROMPT = (
    "For each model family below, classify into tiers A-E per 03_license_tiers.md (strict policy: "
    "debatable cases take the more conservative tier with a treatment_note). For each, output YAML: "
    "family, license_name, tier, conditions (list: mau_cap, attribution, naming_restriction, aup, "
    "maas_restriction, region_exclusion, output_use_restriction, copyleft_scope, non_commercial), "
    "the verbatim clause (<= 2 sentences) driving each condition, effective use-case verdicts "
    "(internal_tool, saas, on_device, finetune_redistribute, api_resale: allowed / conditional / "
    "prohibited / unclear), treatment_note, and confidence. Mark anything ambiguous E.")


def readme_license_section(md: str) -> str | None:
    md = re.sub(r"^---\n.*?\n---\n", "", md, flags=re.S)
    m = re.search(r"^(#{1,4})\s*(license|licen[cs]e and (terms|usage)|terms of use)\b.*?$", md, re.I | re.M)
    if not m:
        return None
    level = len(m.group(1))
    rest = md[m.end():]
    nxt = re.search(rf"^#{{1,{level}}}\s", rest, re.M)
    sec = rest[: nxt.start()] if nxt else rest
    return sec.strip()[:6000] or None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--top", type=int, default=150)
    ap.add_argument("--batch-size", type=int, default=10)
    ap.add_argument("--offline", action="store_true")
    args = ap.parse_args()
    recs = json.loads((RAW / "records_base.json").read_text())
    http = Http(token=get_key("HF_TOKEN"), offline=args.offline)

    fam: dict[str, dict] = defaultdict(lambda: {"downloads": 0, "repos": [], "tags": set(), "tiers": set()})
    for r in recs:
        if r["is_variant"]:
            continue
        f = fam[r["family"]]
        f["downloads"] += r["downloads"]
        f["repos"].append(r)
        f["tags"].add(r["hf_license_tag"] or "(none)")
        f["tiers"].add(r["license_tier"])
    ranked = sorted(fam.items(), key=lambda kv: -kv[1]["downloads"])
    chosen = [k for k, _ in ranked[: args.top]]
    custom = [k for k, v in ranked if k not in chosen and ("E" in v["tiers"])]
    families = chosen + custom
    log(f"license_batch: {len(chosen)} top families + {len(custom)} custom/E families")

    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("batch_*.md"):
        old.unlink()
    index = [f"# License batches for the Phase 4 audit ({today()})", "",
             "Raw license texts exported by `pipeline/export_license_batch.py`. Not audit decisions; not legal advice.",
             "", "Paste one batch into an audit chat with this prompt:", "", f"> {AUDIT_PROMPT}", "",
             "| Batch | Families |", "|---|---|"]
    for bi in range(0, len(families), args.batch_size):
        chunk = families[bi: bi + args.batch_size]
        n = bi // args.batch_size + 1
        lines = [f"# License batch {n:02d} ({today()})", "", f"> {AUDIT_PROMPT}", ""]
        for name in chunk:
            f = fam[name]
            rep = max(f["repos"], key=lambda r: r["downloads"])
            mid = rep["model_id"]
            lines += [f"## Family `{name}`", "",
                      f"- Representative repo: https://huggingface.co/{mid} ({rep['downloads']:,} downloads)",
                      f"- Other repos: {', '.join(r['model_id'] for r in sorted(f['repos'], key=lambda r: -r['downloads'])[1:12]) or 'none'}",
                      f"- HF license tags in family: {', '.join(sorted(f['tags']))}",
                      f"- Current atlas tier (pre-audit): {', '.join(sorted(f['tiers']))}",
                      f"- Card license_link: {rep.get('license_url') or 'none'}",
                      f"- Gated: {'yes' if rep.get('gated_access') else 'no'}", ""]
            tree = http.get_json(f"{HF}/api/models/{mid}/tree/main") or []
            lic_files = [x["path"] for x in tree if x.get("type") == "file"
                         and re.match(r"^(LICEN[CS]E|USE_POLICY|NOTICE|ACCEPTABLE_USE)", x["path"], re.I)]
            if not lic_files:
                lines += ["_No LICENSE / USE_POLICY / NOTICE file in the repo root._", ""]
            standard = f["tags"] <= STANDARD
            for lf in lic_files[:3]:
                if standard and re.match(r"^LICEN[CS]E", lf, re.I):
                    lines += [f"### `{lf}`: standard {', '.join(sorted(f['tags']))} text, not copied "
                              f"(spot-check that it is unmodified): https://huggingface.co/{mid}/blob/main/{lf}", ""]
                    continue
                body = http.get(f"{HF}/{mid}/resolve/main/{lf}")
                if body is None:
                    lines += [f"### `{lf}`: NOT FETCHED (gated or missing; set HF_TOKEN and accept the terms)",
                              f"Link: https://huggingface.co/{mid}/blob/main/{lf}", ""]
                    continue
                text = body.decode("utf-8", "replace")
                cut = len(text) > MAX_CHARS
                lines += [f"### `{lf}` (verbatim{', truncated' if cut else ''})",
                          f"Source: https://huggingface.co/{mid}/blob/main/{lf}", "", "```text",
                          text[:MAX_CHARS].replace("```", "ʼʼʼ"), "```", ""]
            readme = http.get(f"{HF}/{mid}/resolve/main/README.md")
            sec = readme_license_section(readme.decode("utf-8", "replace")) if readme else None
            if sec:
                lines += ["### Model card: License section (verbatim)", "", "```text",
                          sec.replace("```", "ʼʼʼ"), "```", ""]
        path = OUT / f"batch_{n:02d}.md"
        path.write_text("\n".join(lines) + "\n")
        index.append(f"| [{path.name}]({path.name}) | {', '.join(f'`{c}`' for c in chunk)} |")
    (OUT / "index.md").write_text("\n".join(index) + "\n")
    log(f"license_batch: wrote {(len(families) + args.batch_size - 1) // args.batch_size} batches to {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
