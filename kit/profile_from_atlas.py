"""Build a local-kit model profile from the atlas: the best models per task that fit a machine.

For every routable sub-area, keep the top-N distinct models whose atlas record says they fit
the chosen compute tier, under the chosen license filter, at 4 bits or more. Each pick lists
how to run it: a GGUF variant from the atlas when one exists (llama.cpp), else the original repo.

The command below builds a kit profile, which has three more rules (`for_kit`):
  - only models the kit can start: a GGUF file, or a recipe in kit/runners.yaml
  - a GGUF file without its own score is ranked by the score of the original model, and the pick
    says so (score_of: original), because a 4-bit file usually keeps most of the score but not all
  - community fine-tunes and merges of another publisher's model are left out

    python kit/profile_from_atlas.py --tier cpu_4c_16g --license commercial -o kit/profiles/auto.yaml

The engine (router/hotswap) reads the profile: routes -> ordered candidates (fallback chain).
Scores are the atlas's normalized scores (% of the best open model in that sub-area) with their
evidence level; they are copied, not recomputed.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from pipeline.atlas_file import load  # noqa: E402

SUB_AREAS = ["text.chat", "text.reasoning", "text.coding", "text.summarization", "text.long_context",
             "vision.vqa", "vision.ocr_document", "speech.asr", "speech.tts", "imagegen.t2i",
             "imagegen.editing", "video.i2v", "video.t2v", "retrieval.embeddings", "retrieval.reranking",
             "audio.music_gen", "audio.understanding"]
# Tasks the kit's planner can send work to (router/hotswap/planner.py ROUTE_TEXT).
KIT_ROUTES = ["text.chat", "text.reasoning", "text.coding", "text.summarization", "vision.vqa", "vision.ocr_document",
              "speech.asr", "speech.tts", "imagegen.t2i", "video.i2v", "video.t2v"]
LICENSES = {"commercial": {"A", "B"}, "open": {"A"}, "any": {"A", "B", "C", "D", "E"}}
SKIP_NAME = re.compile(r"abliterat|uncensor|nsfw|lewd", re.I)
QUANT_PREF = ["Q4_K_M", "Q4_K_S", "IQ4_XS", "Q5_K_M", "Q4_0", "Q6_K", "Q8_0"]


def score(rec: dict, sub: str):
    ns = (rec.get("norm_score") or {}).get(sub) or {}
    return ns.get("value"), ns.get("evidence_level")


def gguf_variant(records: list[dict], model_id: str, tier: str) -> dict | None:
    vs = [r for r in records if r.get("model_id") == model_id and r.get("format") == "gguf"
          and (r.get("compute_fit") or {}).get(tier) == "fits" and (r.get("quant_bits") or 0) >= 4]
    if not vs:
        return None
    rank = {q: i for i, q in enumerate(QUANT_PREF)}
    vs.sort(key=lambda r: (rank.get(str(r.get("quant_type")).upper(), 99), r.get("min_mem_gb") or 99))
    v = vs[0]
    return {"runner": "llama.cpp", "repo": v["variant_repo_id"], "file": v["variant_file"], "quant": v.get("quant_type"),
            "disk_gb": v.get("disk_gb"), "min_mem_gb": v.get("min_mem_gb"), "_record": v}


# Model families and who releases them. A family name in someone else's model name means a re-tune.
FAMILY_OWNER = {"qwen": "Qwen", "llama": "meta-llama", "gemma": "google", "mistral": "mistralai", "phi-": "microsoft",
                "internvl": "OpenGVLab", "granite": "ibm-granite", "minicpm": "openbmb", "smollm": "HuggingFaceTB"}


def third_party_derivative(model_id: str, base: dict) -> bool:
    """True for merges and re-tunes of another publisher's model: base_model leads to a different
    publisher, or the name carries another publisher's family ("someone/Qwen2.5-7B-Mix")."""
    name = model_id.split("/")[-1].lower()
    if any(f in name and not model_id.startswith(o + "/") for f, o in FAMILY_OWNER.items()):
        return True
    org, m, seen = model_id.split("/")[0], model_id, set()
    while base.get(m) and m not in seen:
        seen.add(m)
        m = base[m]
        if m.split("/")[0] != org:
            return True
    return False


def for_kit(atlas: dict, tier: str, lic: str, top: int) -> dict:
    """Profile for router/hotswap: every listed model can be started by the kit."""
    import yaml
    recipes = yaml.safe_load((ROOT / "kit/runners.yaml").read_text())
    recs, allowed = atlas["records"], LICENSES[lic]
    by_model: dict[str, list[dict]] = {}
    base: dict[str, str | None] = {}
    for r in recs:
        by_model.setdefault(r["model_id"], []).append(r)
        base.setdefault(r["model_id"], r.get("base_model"))
    ggufs = {m: v for m in by_model if (v := gguf_variant(by_model[m], m, tier))}
    checked = ROOT / "kit/checked_files.json"         # written by kit/check_files.py on a GitHub runner
    broken = set(json.loads(checked.read_text())["not_usable"]) if checked.exists() else set()
    routes = {}
    for sub in KIT_ROUTES:
        picks = []
        for m, rs in by_model.items():
            recipe = recipes["models"].get(m)
            if recipe and sub not in recipe["routes"]:
                recipe = None
            if not recipe and (m not in ggufs or sub.split(".")[0] not in ("text", "vision")):
                continue
            if SKIP_NAME.search(m) or m in recipes["skip"] or m in broken or not recipe and third_party_derivative(m, base):
                continue
            orig = max(rs, key=lambda r: (r.get("format") != "gguf", score(r, sub)[0] or -1))
            if orig.get("license_tier") not in allowed:
                continue
            run = {**ggufs[m]} if not recipe else {
                "runner": recipe["runner"], "repo": recipe.get("repos", [m])[0], "file": None,
                "quant": recipe.get("quant_label") or orig.get("quant_type"),
                "disk_gb": recipe.get("disk_gb") or orig.get("disk_gb"),
                "min_mem_gb": recipe.get("mem_gb") or orig.get("min_mem_gb"),
                **{k: recipe[k] for k in ("kind", "extra", "opts", "mem_gb") if k in recipe}}
            if recipe and recipe["runner"] == "llama.cpp":
                run["file"] = recipe["quant"]
            if recipe and (orig.get("compute_fit") or {}).get(tier) not in ("fits", "tight"):
                continue
            own = run.pop("_record", None)
            v, ev = score(own, sub) if own else (None, None)
            of = "this file"
            if v is None:
                v, ev = score(orig, sub)
                own, of = orig, "this file" if recipe and recipe["runner"] != "llama.cpp" else "original"
            if v is None and not (recipe and recipe.get("unscored_fallback")):
                continue
            # PUBLISHED and MEASURED scores first; a PREDICTED score only fills the chain behind them.
            picks.append(((recipe or {}).get("order", 1), v is None, ev == "PREDICTED", -(v or 0), {
                "atlas_model_id": m, "atlas_record": own["id"], "norm_score": None if v is None else round(v, 1),
                "evidence": None if v is None else ev, "score_of": None if v is None else of,
                "license_tier": orig.get("license_tier"), "license_id": orig.get("license_id"),
                "params_b": round((orig.get("params_total") or 0) / 1e9, 2) or None, "run": run}))
        picks.sort(key=lambda p: (*p[:4], p[4]["atlas_model_id"]))
        chosen = [p[4] for p in picks[:top]]
        # Keep a small model in the chain, for when memory is short.
        small = [p[4] for p in picks[top:] if (p[4]["run"].get("disk_gb") or 99) < 1.5]
        if small and all((c["run"].get("disk_gb") or 99) >= 1.5 for c in chosen):
            chosen.append(small[0])
        if chosen:
            routes[sub] = chosen
    missing = {s: recipes["notes"].get(s, "The atlas has no scored model for this task that the kit can run on this machine yet.")
               for s in KIT_ROUTES if s not in routes}
    return {"schema": "atlas-kit-profile/0.1", "generated": str(date.today()),
            "atlas_snapshot": atlas.get("generated_at", "")[:10], "compute_tier": tier, "license_filter": lic,
            "note": "Generated by kit/profile_from_atlas.py. Order = fallback chain. score_of: original means the score is "
                    "for the full-precision model, not this smaller file. Not legal advice.",
            "routes": routes, "missing": missing}


def build(atlas: dict, tier: str, lic: str, top: int, same_as: dict | None = None) -> dict:
    recs = atlas["records"]
    allowed = LICENSES[lic]
    routes = {}
    for sub in SUB_AREAS:
        cands = []
        for r in recs:
            v, ev = score(r, sub)
            if v is None or r.get("license_tier") not in allowed or SKIP_NAME.search(r["model_id"]):
                continue
            if (r.get("compute_fit") or {}).get(tier) != "fits" or (r.get("quant_bits") or 16) < 4:
                continue
            cands.append((v, ev, r))
        cands.sort(key=lambda c: -c[0])
        picks, seen = [], set()
        for v, ev, r in cands:
            me = (same_as or {}).get(r["model_id"], r["model_id"])   # a copy of a picked model is not a second pick
            if me in seen:
                continue
            seen.add(me)
            run = gguf_variant(recs, r["model_id"], tier) or {
                "runner": "auto", "repo": r.get("variant_repo_id") or r["model_id"], "file": r.get("variant_file"),
                "quant": r.get("quant_type"), "disk_gb": r.get("disk_gb"), "min_mem_gb": r.get("min_mem_gb")}
            rec = run.pop("_record", None) or r  # score the variant that will actually run, when scored
            rv, rev = score(rec, sub)
            if rv is None:
                rec, rv, rev = r, v, ev
            picks.append({"atlas_model_id": r["model_id"], "atlas_record": rec["id"], "norm_score": round(rv, 1),
                          "evidence": rev, "license_tier": r.get("license_tier"), "license_id": r.get("license_id"),
                          "params_b": round((r.get("params_total") or 0) / 1e9, 2) or None, "run": run})
            if len(picks) == top:
                break
        if picks:
            routes[sub] = picks
    return {"schema": "atlas-kit-profile/0.1", "generated": str(date.today()),
            "atlas_snapshot": atlas.get("generated_at", "")[:10], "compute_tier": tier, "license_filter": lic,
            "note": "Generated by kit/profile_from_atlas.py. Order = fallback chain. Not legal advice.",
            "routes": routes}


def to_yaml(d: dict) -> str:
    try:
        import yaml
        return yaml.safe_dump(d, sort_keys=False, allow_unicode=True, width=120)
    except ImportError:  # JSON is valid YAML
        return json.dumps(d, indent=2)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--atlas", default=str(ROOT / "site/data/atlas.json"))
    ap.add_argument("--tier", default="cpu_4c_16g", help="atlas compute tier, e.g. cpu_4c_16g, apple_16g, cpu_4c_8g")
    ap.add_argument("--license", default="commercial", choices=sorted(LICENSES))
    ap.add_argument("--top", type=int, default=3)
    ap.add_argument("-o", "--out", default=str(ROOT / "kit/profiles/auto.yaml"))
    a = ap.parse_args()
    prof = for_kit(load(Path(a.atlas)), a.tier, a.license, a.top)
    Path(a.out).write_text(to_yaml(prof))
    n = sum(len(v) for v in prof["routes"].values())
    print(f"wrote {a.out}: {len(prof['routes'])} tasks, {n} candidate models for {a.tier} ({a.license} licenses)")
    for sub, why in prof["missing"].items():
        print(f"  no model for {sub}: {why}")


if __name__ == "__main__":
    main()
