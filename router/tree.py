"""Decision tree for the router: area -> sub-area -> ordered candidate models.

Level 1 and 2 options come from config/taxonomy.yaml, so the router's label set is
the atlas taxonomy. Level 3 (which model) comes from atlas.json when it has records
for the sub-area (ordered by norm_score), else from router/catalog.yaml.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

import yaml

from pipeline.atlas_file import load, packed

ROOT = Path(__file__).resolve().parent.parent
TAXONOMY = ROOT / "config" / "taxonomy.yaml"
CATALOG = Path(__file__).resolve().parent / "catalog.yaml"

# Sub-areas that are views or input properties, not tasks a prompt asks for.
# text.small_edge is a size-bounded view of text.chat; text.long_context is decided
# from the input length, not by the router model.
# multimodal.generalist is a kind of model, not a kind of request.
NOT_ROUTABLE = {"text.small_edge", "text.long_context", "multimodal.generalist"}


@dataclass
class Candidate:
    key: str
    name: str
    est_mem_gb: float
    license_id: str | None = None
    norm_score: float | None = None
    source: str = "catalog"          # "atlas" or "catalog"
    gguf: dict | None = None


@dataclass
class SubArea:
    id: str
    name: str
    definition: str
    candidates: list[Candidate] = field(default_factory=list)


@dataclass
class Area:
    id: str
    name: str
    sub_areas: dict[str, SubArea] = field(default_factory=dict)

    def description(self) -> str:
        subs = "; ".join(s.name for s in self.sub_areas.values())
        return f"{self.name}: {subs}"


def load_catalog(path: Path = CATALOG) -> dict:
    return yaml.safe_load(path.read_text())


def _atlas_candidates(atlas: dict, sub_area: str) -> list[Candidate]:
    out = []
    for r in atlas.get("records", []):
        ns = (r.get("norm_score") or {}).get(sub_area)
        if r.get("sub_area") != sub_area or not ns or ns.get("value") is None:
            continue
        out.append(Candidate(key=r["id"], name=r["model_id"], est_mem_gb=r.get("min_mem_gb") or 0.0,
                             license_id=r.get("license_id"), norm_score=ns["value"], source="atlas"))
    return sorted(out, key=lambda c: -c.norm_score)


def build_tree(atlas_path: Path | None = None, catalog: dict | None = None,
               scopes: tuple[str, ...] = ("v1",)) -> dict[str, Area]:
    tax = yaml.safe_load(TAXONOMY.read_text())
    catalog = catalog or load_catalog()
    atlas = load(atlas_path) if atlas_path and (atlas_path.exists() or packed(atlas_path).exists()) else {}
    tree: dict[str, Area] = {}
    for a in tax["areas"]:
        if a.get("scope") not in scopes:
            continue
        area = Area(id=a["id"], name=a["name"])
        for s in a["sub_areas"]:
            if s.get("scope") not in scopes or s["id"] in NOT_ROUTABLE:
                continue
            sub = SubArea(id=s["id"], name=s["name"], definition=s["definition"])
            # Atlas candidates are listed, but only catalog entries carry a run recipe;
            # a record becomes runnable once a catalog entry names its GGUF.
            sub.candidates = _atlas_candidates(atlas, s["id"])
            if not sub.candidates:
                for key in catalog.get("routes", {}).get(s["id"], []):
                    m = catalog["models"][key]
                    sub.candidates.append(Candidate(key=key, name=m["name"], est_mem_gb=m["est_mem_gb"],
                                                    license_id=m.get("license_id"), gguf=m.get("gguf")))
            area.sub_areas[sub.id] = sub
        if area.sub_areas:
            tree[area.id] = area
    return tree


if __name__ == "__main__":
    for area in build_tree().values():
        print(f"{area.id}  ({area.description()})")
        for s in area.sub_areas.values():
            chain = " -> ".join(c.key for c in s.candidates) or "(no runnable model yet)"
            print(f"  {s.id:28s} {chain}")
