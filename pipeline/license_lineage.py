"""Which license governs a model, once the models it was built from are taken into account.

A Hub license tag is what the uploader chose. It can be missing, or looser than the license of the model
the weights came from. The rules here (strict policy, docs/project-knowledge/03_license_tiers.md):

  1. A model's own license: curated/license_audit.yaml, else the reviewed entry in
     curated/license_lineage.yaml, else the Hub tag (config/license_rules.yaml), else the license file in its
     repository when that is a text the audit has read (curated/license_files.yaml).
  2. Its parents: every base model the card declares, plus the parents that curated/license_lineage.yaml
     names with a quote from the card, its license file or its config.
  3. A model is never more permissive than a parent, however many steps up the parent is. The strictest
     parent wins, and the record then shows that parent's license, with a note that names it.
     A parent in the same tier (B or stricter) under another license does not replace the license, but its extra conditions
     are added and the note names it.
  4. A card can limit use where the license does not ("for research purposes only" next to an MIT license).
     Then the license is unclear and the model is held to tier B at least, with the card's words in the note.
  5. A parent whose own license is unknown (tier E) changes nothing, and neither does a parent of a model
     that is itself at tier E.

A license set by hand in the audit is not overruled by a declared base model (the audit looked at it); it is
overruled by a parent in curated/license_lineage.yaml. Not legal advice.
"""
from __future__ import annotations

import re

TIER_RANK = {"A": 0, "B": 1, "C": 2, "D": 3, "E": 4}


class Lineage:
    def __init__(self, licenser, family_of, catalog: dict[str, dict], reviewed: list[dict] | None = None,
                 files: dict[str, dict] | None = None) -> None:
        """catalog: model id -> {"family", "tag", "name", "bases"}, for models and any known parent."""
        self.lic, self.family_of, self.catalog = licenser, family_of, catalog
        self.reviewed = {x["model_id"]: x for x in reviewed or []}
        self.files = files or {}
        self.cache: dict[str, dict] = {}

    def own(self, mid: str) -> dict:
        c = self.catalog.get(mid) or {}
        r = self.reviewed.get(mid) or {}
        if r.get("license"):
            return self.lic.audited(r["license"], "curated", r.get("note"))
        own = self.lic.classify(c.get("family") or self.family_of(mid), c.get("tag"), mid, c.get("name"))
        # The saved file describes the repository as scanned: a tag added since then speaks for itself.
        if (own["license_tier"] == "E" and own["license_decision"] != "curated" and mid in self.files
                and (c.get("tag") or "other").lower() in ("other", "unknown")):
            return self.lic.audited(self.files[mid]["license"], "rule")
        return own

    def parents(self, mid: str) -> list[tuple[str, bool]]:
        """(parent id, named in the reviewed file)"""
        named = [p["id"] for p in (self.reviewed.get(mid) or {}).get("parents") or []]
        ignored = set((self.reviewed.get(mid) or {}).get("not_parents") or [])
        declared = [b for b in (self.catalog.get(mid) or {}).get("bases") or []
                    if b not in named and b not in ignored]
        return [(p, True) for p in named if p != mid] + [(p, False) for p in declared if p != mid]

    @staticmethod
    def card_limit(l: dict, limit: str, quote: str) -> dict:
        """A sentence on the card that limits use although the license does not. "research" makes the license
        unclear, so a tier A model is held to tier B; "data" (non-commercial training data) is only shown."""
        note = f'* The model card says: "{re.sub(r"[*_#]+", "", quote).strip(" -.")}." The license text does not say this. '
        if limit == "data":
            return {**l, "license_treatment_note": note + "Check the data terms if you plan commercial use."}
        note += "Ask the publisher before you use it in a product."
        if TIER_RANK[l["license_tier"]] > TIER_RANK["B"]:
            return {**l, "license_treatment_note": " ".join(x for x in (l["license_treatment_note"], note[2:]) if x)}
        return {**l, "license_tier": "B", "license_treatment_note": note,
                "license_use_cases": {k: "conditional" for k in l["license_use_cases"]}}

    def resolve(self, mid: str, _path: tuple[str, ...] = ()) -> dict:
        """License fields for a record. `license_from` names the parent that sets them, if one does."""
        if mid in self.cache:
            return self.cache[mid]
        own = self.own(mid)
        best, src, by_hand, seen = own, None, False, []
        if own["license_tier"] != "E":
            given = {p["id"]: p["license"] for p in (self.reviewed.get(mid) or {}).get("parents") or [] if p.get("license")}
            for pid, named in self.parents(mid):
                if pid in _path or (own["license_decision"] == "curated" and not named):
                    continue
                p = self.lic.audited(given[pid], "rule") if pid in given else self.resolve(pid, (*_path, mid))
                seen.append((pid, p))
                if p["license_tier"] != "E" and TIER_RANK[p["license_tier"]] > TIER_RANK[best["license_tier"]]:
                    best, src, by_hand = p, pid, named
        if src:
            root = best.get("license_from") or src
            via = f", through {src}" if root != src else ""
            how = "its card or files name" if by_hand else "its card declares"
            tag = own["license_id"]
            caveat = (best.get("license_treatment_note") or "") if not best.get("license_from") else ""
            best = {**best, "license_from": root,
                    "license_conditions": sorted(set(own["license_conditions"]) | set(best["license_conditions"])),
                    "license_decision": "curated" if by_hand and best["license_decision"] == "curated" else "rule",
                    "license_treatment_note":
                        f"* Published under {tag}, but {how} {root} as a source model{via}. That model's license "
                        f"({best.get('license_name') or best['license_id']}) is stricter, so the atlas applies it here."
                        + (f" {caveat.lstrip('* ')}" if caveat else "")}
        for pid, p in seen:
            more = set(p["license_conditions"]) - set(best["license_conditions"])
            if pid != src and p["license_tier"] == best["license_tier"] != "A" and p["license_id"] != best["license_id"] and more:
                note = (f"Also built from {pid}. That model's license ({p.get('license_name') or p['license_id']}) "
                        "adds conditions, so follow both.")
                best = {**best, "license_conditions": sorted(set(best["license_conditions"]) | more),
                        "license_treatment_note": f"{best.get('license_treatment_note') or '*'} {note}"}
        limit = (self.reviewed.get(mid) or {}).get("card_limit")
        if limit and best["license_tier"] != "E":
            best = self.card_limit(best, limit, self.reviewed[mid]["quote"])
        if not _path:   # inside a cycle the answer can depend on the path, so only full answers are kept
            self.cache[mid] = best
        return best
