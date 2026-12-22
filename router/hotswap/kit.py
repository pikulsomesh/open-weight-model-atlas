"""Kit definition: which models exist, their routes, sizes and load costs (kit.yaml).

A measured profile (from the hotswap-bench `profile` job) overrides the estimates:
measured_profile.json = {model_key: {mem_gb, load_cold_s, load_warm_s, run_s}}.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field, replace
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
    extra: str | None = None          # kit package group it needs (./kit/atlas-local add <extra>)

    @property
    def hf_id(self) -> str:
        """The model id a user would recognize."""
        return self.opts.get("atlas_model_id") or self.hf or self.name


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
    missing: dict[str, str] = field(default_factory=dict)      # route -> why no model is listed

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


def llama_mem_gb(disk_gb: float, ctx: int) -> float:
    """Resident memory of a llama.cpp model: 1.3 x file size + context. Fitted to the llama.cpp
    models in measured_profile.json (1.9 to 8.3 GB measured, each within 0.4 GB). It is well above
    the file size because llama.cpp keeps a repacked copy of Q4 weights for speed."""
    return round(1.3 * disk_gb + (2.2 if ctx > 4096 else 0.8), 2)


PLANNER_MIN_GB = 11.0


def _plain_entry(c: dict) -> dict:
    """Accepts the short entries of a kit downloaded from the site (My device page)."""
    if "atlas_model_id" in c:
        return c
    return {"atlas_model_id": c["m"], "norm_score": c.get("s"), "evidence": c.get("ev"), "license_tier": c.get("lic"),
            "run": {"runner": c.get("run"), "repo": c.get("repo"), "file": c.get("file"), "quant": c.get("q"),
                    "disk_gb": c.get("disk"), "min_mem_gb": c.get("mem")}}


def load_profile(path: str | Path, budget_gb: float | None = None, base: str | Path | None = None,
                 planner: str = "rules") -> Kit:
    """atlas-kit-profile/0.1 (kit/profile_from_atlas.py) -> Kit.

    Entries the kit cannot start are skipped (listed in `skipped`). Vision models also get their
    image projector. Load-time estimates come from the file size (ASSUMPTION: 0.4 GB/s cold disk
    read, 2.5 GB/s from page cache, +0.5 s start). budget_gb is the memory for models: the launcher
    has already set aside what the system needs, so nothing more is reserved here. The planner model
    counts against the budget only when it is used.
    """
    prof = yaml.safe_load(Path(path).read_text())
    if not isinstance(prof, dict) or prof.get("schema") != "atlas-kit-profile/0.1":
        raise ValueError(f"{path} is not a kit profile. Make one with: ./kit/atlas-local profile")
    basekit = load_kit(base, budget_gb=budget_gb)
    planner_key = "planner_qwen3_4b" if planner == "llm" else None
    models: dict[str, ModelSpec] = {}
    if planner_key:         # 4B, because a 1.5B planner is worse than the rules (docs/hotswap_design.md §8)
        if basekit.budget_gb < PLANNER_MIN_GB:
            raise ValueError(f"The planner model needs a computer with 16 GB of memory: it leaves too little of the "
                             f"{basekit.budget_gb:.1f} GB here for the other models. Start without ATLAS_LOCAL_PLANNER.")
        models[planner_key] = replace(basekit.models["qwen3_4b"], key=planner_key, routes=[], group="planner", ctx=4096,
                                      mem_gb=llama_mem_gb(2.5, 4096))
    small = str(prof.get("compute_tier", "")).endswith(("_8g", "_4g"))
    routes: dict[str, list[str]] = {}
    staged: dict[str, list[str]] = {}
    skipped: list[str] = []
    for route, chain in (prof.get("routes") or {}).items():
        for c in map(_plain_entry, chain):
            run = c.get("run") or {}
            runner, disk = run.get("runner"), float(run.get("disk_gb") or 2.0)
            if runner == "ltx":
                name = "ltx_video"
                staged[name] = basekit.staged[name]
                for k in staged[name]:
                    m = basekit.models[k]
                    m.extra, m.name = run.get("extra"), "LTX-Video 0.9.5"
                    models[k] = m
                routes.setdefault(route, []).append(name)
                continue
            llama = runner == "llama.cpp" and run.get("repo") and run.get("file")
            if not llama and not (runner == "python" and run.get("kind")):
                skipped.append(f"{route}:{c.get('atlas_model_id')}")
                continue
            key = _slug(f"{c['atlas_model_id']}_{run.get('quant') or ''}")
            files = run.get("file")
            media = route.startswith("vision.") or route == "speech.asr"       # needs a projector file
            ctx = 4096 if small or media else 8192
            if key not in models:
                mem = run.get("mem_gb") or (max(llama_mem_gb(disk + (0.6 if media else 0), ctx), float(run.get("min_mem_gb") or 0))
                                            if llama else float(run.get("min_mem_gb") or disk * 1.5))
                models[key] = ModelSpec(
                    key=key, name=c["atlas_model_id"], runtime="llama" if llama else "py", routes=[],
                    group="generation" if route.startswith(("imagegen", "video")) else route.split(".")[0],
                    mem_gb=float(mem), load_cold_s=0.5 + disk / 0.4, load_warm_s=0.5 + disk / 2.5, run_s=15.0, ctx=ctx,
                    kind=run.get("kind"), hf=None if llama else run["repo"], extra=run.get("extra"),
                    gguf={"repos": [run["repo"]], "quant": files if isinstance(files, list) else [files], "mmproj": media} if llama else None,
                    extra_args=["--image-max-tokens", "1024"] if route.startswith("vision.") else [],
                    license=str(c.get("license_id") or "UNVERIFIED"),
                    opts={**(run.get("opts") or {}), "atlas_model_id": c["atlas_model_id"], "scores": {}, "license_tier": c.get("license_tier"), "disk_gb": disk})
            models[key].routes.append(route)
            models[key].opts["scores"][route] = {k: c.get(k) for k in ("norm_score", "evidence", "score_of")}
            routes.setdefault(route, []).append(key)
    kit = Kit(version=f"profile:{Path(path).name}", budget_gb=float(budget_gb or basekit.budget_gb),
              reserve_gb=0.0 if budget_gb else basekit.reserve_gb, embedder=basekit.embedder, planner_key=planner_key,
              models=models, staged=staged, routes=routes, missing=dict(prof.get("missing") or {}))
    kit.skipped = skipped  # type: ignore[attr-defined]
    return kit
