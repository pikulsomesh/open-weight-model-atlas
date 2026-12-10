"""Kit definition: which models exist, their routes, sizes and load costs (kit.yaml).

A measured profile (from the hotswap-bench `profile` job) overrides the estimates:
measured_profile.json = {model_key: {mem_gb, load_cold_s, load_warm_s, run_s}}.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

import yaml

HERE = Path(__file__).parent


@dataclass
class ModelSpec:
    key: str
    name: str
    runtime: str                      # llama | py | mock
    routes: list[str]
    group: str
    mem_gb: float
    load_cold_s: float
    load_warm_s: float
    run_s: float
    ctx: int = 4096
    kind: str | None = None           # py worker kind
    hf: str | None = None
    gguf: dict | None = None
    opts: dict = field(default_factory=dict)
    extra_args: list[str] = field(default_factory=list)
    stage_of: str | None = None
    license: str = "UNVERIFIED"
    measured: bool = False


@dataclass
class Kit:
    version: str
    budget_gb: float
    reserve_gb: float
    embedder: dict
    planner_key: str | None
    models: dict[str, ModelSpec]
    staged: dict[str, list[str]]      # pseudo-model -> stage keys
    routes: dict[str, list[str]]      # route -> chain of model keys or staged names

    @property
    def usable_gb(self) -> float:
        """Budget for swappable models: total - reserve - resident layer."""
        res = self.embedder.get("est_mem_gb", 0.0)
        if self.planner_key:
            res += self.models[self.planner_key].mem_gb
        return self.budget_gb - self.reserve_gb - res

    def stages(self, key: str) -> list[ModelSpec]:
        """A chain entry resolved to the model processes it needs, in order."""
        if key in self.staged:
            return [self.models[k] for k in self.staged[key]]
        return [self.models[key]]

    def chain(self, route: str) -> list[str]:
        return list(self.routes.get(route, []))

    def all_routes(self) -> list[str]:
        return sorted(self.routes)


def load_kit(path: str | Path | None = None, profile: str | Path | None = None,
             budget_gb: float | None = None) -> Kit:
    path = Path(path) if path else HERE / "kit.yaml"
    raw = yaml.safe_load(path.read_text())
    prof = {}
    ppath = Path(profile) if profile else path.with_name("measured_profile.json")
    if ppath.exists():
        prof = json.loads(ppath.read_text())
    models = {}
    for k, m in raw["models"].items():
        p = prof.get(k, {})
        models[k] = ModelSpec(
            key=k, name=m["name"], runtime=m["runtime"], routes=list(m.get("routes", [])),
            group=m.get("group", "other"),
            mem_gb=float(p.get("mem_gb", m["est_mem_gb"])),
            load_cold_s=float(p.get("load_cold_s", m["est_load_s"]["cold"])),
            load_warm_s=float(p.get("load_warm_s", m["est_load_s"]["warm"])),
            run_s=float(p.get("run_s", m.get("est_run_s", 5.0))),
            ctx=int(m.get("ctx", 4096)), kind=m.get("kind"), hf=m.get("hf"), gguf=m.get("gguf"),
            opts=dict(m.get("opts", {})), extra_args=list(m.get("extra_args", [])),
            stage_of=m.get("stage_of"), license=m.get("license", "UNVERIFIED"), measured=bool(p))
    staged = {k: list(v["stages"]) for k, v in (raw.get("staged") or {}).items()}
    res = raw.get("resident", {})
    return Kit(version=raw["version"], budget_gb=float(budget_gb or raw["budget_gb"]),
               reserve_gb=float(raw["reserve_gb"]), embedder=dict(res.get("embedder", {})),
               planner_key=res.get("planner"), models=models, staged=staged,
               routes={r: list(c) for r, c in raw["routes"].items()})


def _slug(s: str) -> str:
    import re
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")


def load_profile(path: str | Path, budget_gb: float | None = None, base: str | Path | None = None) -> Kit:
    """atlas-kit-profile/0.1 (kit/profile_from_atlas.py) -> Kit.

    Only llama.cpp entries are runnable in v0; other runners are skipped (listed in `skipped`).
    Vision routes get the multimodal projector from the same repo. Load-time estimates come from
    the file size (ASSUMPTION: 0.4 GB/s cold disk read, 2.5 GB/s from page cache, +0.5 s start)
    until the profile job measures them. The resident layer (embedder, planner) comes from kit.yaml.
    """
    prof = yaml.safe_load(Path(path).read_text())
    if prof.get("schema") != "atlas-kit-profile/0.1":
        raise ValueError(f"{path}: not an atlas-kit-profile/0.1 file")
    basekit = load_kit(base, budget_gb=budget_gb)
    models: dict[str, ModelSpec] = {}
    if basekit.planner_key:
        models[basekit.planner_key] = basekit.models[basekit.planner_key]
    routes: dict[str, list[str]] = {}
    skipped: list[str] = []
    for route, chain in (prof.get("routes") or {}).items():
        for c in chain:
            run = c.get("run") or {}
            if run.get("runner") != "llama.cpp" or not run.get("repo") or not run.get("file"):
                skipped.append(f"{route}:{c.get('atlas_model_id')}")
                continue
            key = _slug(f"{c['atlas_model_id']}_{run.get('quant', '')}")
            disk = float(run.get("disk_gb") or 2.0)
            vision = route.startswith("vision.")
            if key not in models:
                models[key] = ModelSpec(
                    key=key, name=c["atlas_model_id"], runtime="llama", routes=[], group=route.split(".")[0],
                    mem_gb=float(run.get("min_mem_gb") or disk * 1.2), load_cold_s=0.5 + disk / 0.4,
                    load_warm_s=0.5 + disk / 2.5, run_s=15.0, ctx=8192 if not vision else 4096,
                    gguf={"repos": [run["repo"]], "quant": [run["file"]], "mmproj": vision},
                    extra_args=["--image-max-tokens", "1024"] if vision else [],
                    license=str(c.get("license_id") or "UNVERIFIED"),
                    opts={"atlas_record": c.get("atlas_record"), "norm_score": c.get("norm_score"),
                          "evidence": c.get("evidence"), "license_tier": c.get("license_tier"), "disk_gb": disk})
            models[key].routes.append(route)
            routes.setdefault(route, []).append(key)
    kit = Kit(version=f"profile:{Path(path).name}", budget_gb=float(budget_gb or basekit.budget_gb),
              reserve_gb=basekit.reserve_gb, embedder=basekit.embedder, planner_key=basekit.planner_key,
              models=models, staged={}, routes=routes)
    kit.skipped = skipped  # type: ignore[attr-defined]
    return kit
