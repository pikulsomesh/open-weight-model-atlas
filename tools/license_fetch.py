"""Fetch raw license evidence for the Phase 4 license audit (runs in GitHub Actions).

Standalone on purpose: it does not need the Phase 3 pipeline outputs, so the audit can
start before that pipeline is merged. It only collects evidence. Decisions live in
curated/license_audit/ (human/assistant-reviewed) and are not made here.

Steps
  1. List the most downloaded Hub models for every v1 pipeline tag (plus classic vision).
  2. Attribute each model to a root model by walking cardData.base_model, then to a family
     slug with the same rule as pipeline/classify.py:family_of (author + name up to the
     first size/variant token).
  3. Rank families by summed 30-day downloads (root repos + derivatives). Selection =
     top N per area (so small areas are not crowded out by text) + fill to --top overall +
     explicit includes from curated/license_audit/includes.yaml.
  4. For the top original repos of each selected family, save card license fields, the
     README "License" section, and the verbatim text of LICENSE* / USE_POLICY* / NOTICE*
     files in the repo root (deduplicated by sha256).

Output (data/license_raw/): families.json, repos.jsonl, texts/<sha12>.txt, run_meta.json.
Not legal advice. HF metadata is evidence level PUBLISHED.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import time
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

import requests
import yaml

HF = "https://huggingface.co"
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "license_raw"
INCLUDES = ROOT / "curated" / "license_audit" / "includes.yaml"

# pipeline_tag -> area (v1 areas from config/taxonomy.yaml, plus classic vision which the
# owner put in v1 scope on 2026-11-30).
TAG_AREA = {
    "text-generation": "text", "text2text-generation": "text", "summarization": "text",
    "image-text-to-text": "vision_language", "visual-question-answering": "vision_language",
    "image-to-text": "vision_language", "document-question-answering": "vision_language",
    "video-text-to-text": "vision_language",
    "automatic-speech-recognition": "speech", "text-to-speech": "speech", "text-to-audio": "speech",
    "audio-to-audio": "speech", "any-to-any": "speech",
    "text-to-image": "image_generation", "image-to-image": "image_generation",
    "feature-extraction": "retrieval", "sentence-similarity": "retrieval", "text-ranking": "retrieval",
    "image-classification": "classic_vision", "object-detection": "classic_vision",
    "image-segmentation": "classic_vision", "zero-shot-image-classification": "classic_vision",
    "zero-shot-object-detection": "classic_vision", "mask-generation": "classic_vision",
    "depth-estimation": "classic_vision",
}
# Same constants as pipeline/classify.py (Phase 3 branch) so family slugs match.
SIZE_STOP = re.compile(r"^(\d+(\.\d+)?[bmk]|a\d+(\.\d+)?b|\d+x\d+(\.\d+)?b)$", re.I)
VARIANT_WORDS = {"instruct", "chat", "it", "base", "hf", "sft", "dpo", "preview", "thinking",
                 "reasoning", "fp8", "bf16", "gguf", "awq", "gptq", "mlx", "pt", "v0", "latest"}
FIXTURE = re.compile(r"^(trl-internal-testing|hf-internal-testing|hf-tiny-model-private|katuni4ka|optimum-internal-testing|peft-internal-testing|yujiepan)/|tiny-random|tiny-.*forcausallm", re.I)
REPACKAGERS = {"unsloth", "bartowski", "lmstudio-community", "thebloke", "mlx-community", "mradermacher",
               "ggml-org", "second-state", "quantfactory", "qdrant", "xenova", "onnx-community",
               "systran", "comfy-org", "mobiuslabsgmbh", "redhatai", "neuralmagic", "nm-testing", "cortexso"}
REPACK_NAME = re.compile(r"gguf|mlx|awq|gptq|exl2|onnx|int4|int8|4bit|8bit|bnb|fp8|nvfp4|ct2|coreml|openvino", re.I)
LIC_FILE = re.compile(r"(licen[cs]e|use[_-]?policy|usage[_-]?policy|notice|acceptable[_-]use|terms|copying)(?!.*\.(py|json|ya?ml|safetensors|bin)$)", re.I)
EXPAND = ["downloads", "likes", "cardData", "gated", "pipeline_tag", "tags", "createdAt", "author", "safetensors"]


def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9._-]+", "-", s.lower()).strip("-")


def family_of(model_id: str) -> str:
    if "/" not in model_id:
        return slug(model_id)
    author, name = model_id.split("/", 1)
    parts = re.split(r"[-_]", name)
    keep: list[str] = []
    for p in parts:
        if keep and (SIZE_STOP.match(p) or p.lower() in VARIANT_WORDS):
            break
        keep.append(p)
    return f"{slug(author)}/{slug('-'.join(keep) or name)}"


class Hub:
    def __init__(self, token: str | None):
        self.s = requests.Session()
        self.s.headers["User-Agent"] = "open-weight-model-atlas-license-audit/0.1"
        if token:
            self.s.headers["Authorization"] = f"Bearer {token}"
        self.calls = 0

    def get(self, url: str, params=None, raw: bool = False):
        for attempt in range(5):
            self.calls += 1
            try:
                r = self.s.get(url, params=params, timeout=60)
            except requests.RequestException as e:
                print(f"  net error {e!r} on {url}", file=sys.stderr)
                time.sleep(2 ** attempt)
                continue
            if r.status_code == 429:
                wait = int(r.headers.get("Retry-After", "0") or 0) or 10 * (attempt + 1)
                print(f"  429, sleeping {wait}s", file=sys.stderr)
                time.sleep(wait)
                continue
            if r.status_code >= 500:
                time.sleep(2 ** attempt)
                continue
            if r.status_code != 200:
                return None, r.status_code
            return (r.content if raw else r.json()), 200
        return None, -1


SIZE_IN_NAME = re.compile(r"(?<![a-z0-9.])(\d+(?:\.\d+)?)([bm])(?![a-z0-9])", re.I)


def params_of(m: dict) -> float | None:
    """Total parameters: safetensors metadata (PUBLISHED), else the size token in the repo
    name (e.g. 1.5B, 82M), else None."""
    st = m.get("safetensors") or {}
    if isinstance(st, dict) and st.get("total"):
        return float(st["total"])
    name = (m.get("id") or m.get("modelId") or "").split("/")[-1]
    hit = SIZE_IN_NAME.findall(name.replace("_", "-"))
    if hit:
        v, unit = hit[-1]
        return float(v) * (1e9 if unit.lower() == "b" else 1e6)
    return None


def as_list(x) -> list:
    if x is None:
        return []
    return x if isinstance(x, list) else [x]


def readme_license_section(md: str) -> str | None:
    body = re.sub(r"^---\n.*?\n---\n", "", md, flags=re.S)
    m = re.search(r"^(#{1,4})\s*[^\n]*\b(licen[cs]e|terms of use|usage terms)\b[^\n]*$", body, re.I | re.M)
    if not m:
        return None
    level = len(m.group(1))
    rest = body[m.end():]
    nxt = re.search(rf"^#{{1,{level}}}\s", rest, re.M)
    sec = rest[: nxt.start()] if nxt else rest
    return sec.strip()[:5000] or None


def readme_license_mentions(md: str, limit: int = 12) -> list[str]:
    body = re.sub(r"^---\n.*?\n---\n", "", md, flags=re.S)
    out = []
    for line in body.splitlines():
        if re.search(r"licen[cs]e|commercial|non-commercial|research only|research purposes", line, re.I):
            out.append(line.strip()[:400])
            if len(out) >= limit:
                break
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--per-tag", type=int, default=400, help="models listed per pipeline tag")
    ap.add_argument("--per-area", type=int, default=15, help="guaranteed families per area")
    ap.add_argument("--top", type=int, default=250, help="families selected overall")
    ap.add_argument("--edge-max-params", type=float, default=9.5e9,
                    help="only select families with at least one member at or below this size (0 = off)")
    ap.add_argument("--repos-per-family", type=int, default=4)
    args = ap.parse_args()

    hub = Hub(os.environ.get("HF_TOKEN") or None)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "texts").mkdir(exist_ok=True)

    # 1. list
    models: dict[str, dict] = {}
    for tag, area in TAG_AREA.items():
        params = [("pipeline_tag", tag), ("sort", "downloads"), ("direction", "-1"),
                  ("limit", str(args.per_tag))] + [("expand[]", e) for e in EXPAND]
        data, code = hub.get(f"{HF}/api/models", params=params)
        print(f"list {tag}: {code} {len(data or [])}")
        for m in data or []:
            mid = m.get("id") or m.get("modelId")
            if not mid or mid in models:
                continue
            cd = m.get("cardData") or {}
            models[mid] = {
                "model_id": mid, "pipeline_tag": m.get("pipeline_tag") or tag, "area": area,
                "downloads": m.get("downloads") or 0, "likes": m.get("likes") or 0,
                "gated": m.get("gated") or False, "created_at": m.get("createdAt"),
                "license_tag": cd.get("license"), "license_name": cd.get("license_name"),
                "license_link": cd.get("license_link"), "params": params_of(m),
                "base_model": [b for b in as_list(cd.get("base_model")) if isinstance(b, str)],
                "tags": [t for t in (m.get("tags") or []) if t.startswith(("license:", "base_model:")) or t in ("gguf", "mlx", "onnx")],
            }

    includes = (yaml.safe_load(INCLUDES.read_text()) or {}).get("include", []) if INCLUDES.exists() else []
    for inc in includes:
        mid = inc["model_id"]
        if mid in models:
            continue
        data, code = hub.get(f"{HF}/api/models/{mid}", params=[("expand[]", e) for e in EXPAND])
        if not data:
            print(f"include {mid}: {code}")
            continue
        cd = data.get("cardData") or {}
        tag = data.get("pipeline_tag") or inc.get("pipeline_tag") or "text-generation"
        models[mid] = {
            "model_id": mid, "pipeline_tag": tag, "area": TAG_AREA.get(tag, "text"),
            "downloads": data.get("downloads") or 0, "likes": data.get("likes") or 0,
            "gated": data.get("gated") or False, "created_at": data.get("createdAt"),
            "license_tag": cd.get("license"), "license_name": cd.get("license_name"),
            "license_link": cd.get("license_link"), "params": params_of(data),
            "base_model": [b for b in as_list(cd.get("base_model")) if isinstance(b, str)],
            "tags": [t for t in (data.get("tags") or []) if t.startswith(("license:", "base_model:")) or t in ("gguf", "mlx", "onnx")],
        }

    # 2. families. Every repo is its own family (family_of(model_id)), EXCEPT repackages
    # (quantized / format conversions), whose downloads count towards the parent's family.
    # Community fine-tunes of text/VLM models by another org stay their own family but are
    # not eligible for selection (they inherit the parent license; listed for reference).
    for fx in [m for m in models if FIXTURE.search(m)]:
        del models[fx]

    def relation(m: dict) -> tuple[str | None, str | None]:
        for t in m["tags"]:
            if t.startswith("base_model:") and t.count(":") >= 2:
                _, rel, parent = t.split(":", 2)
                if rel in ("quantized", "finetune", "adapter", "merge"):
                    return rel, parent
        return (None, m["base_model"][0]) if m["base_model"] else (None, None)

    def is_repackage(mid: str, m: dict) -> bool:
        rel, parent = relation(m)
        if rel == "quantized":
            par = models.get(parent or "")
            if par is not None and m["downloads"] > 2 * par["downloads"] \
                    and not REPACK_NAME.search(mid.split("/", 1)[1]):
                return False  # e.g. all-MiniLM-L6-v2 tagged as a quantization of its base
            return True
        if mid.split("/")[0].lower() in REPACKAGERS:
            return True
        return bool(parent) and bool(REPACK_NAME.search(mid.split("/", 1)[1]))

    def family_for(mid: str) -> tuple[str, str]:
        """(family slug, kind) where kind is original | repackage | community_finetune."""
        m = models.get(mid)
        if m is None:
            return family_of(mid), "original"
        if is_repackage(mid, m):
            cur, seen = mid, {mid}
            for _ in range(5):
                _, parent = relation(models.get(cur, {"tags": [], "base_model": []}))
                if not parent or parent in seen:
                    break
                seen.add(parent)
                cur = parent
                if cur not in models or not is_repackage(cur, models[cur]):
                    break
            return family_of(cur), "repackage"
        rel, parent = relation(m)
        if parent and parent.split("/")[0].lower() != mid.split("/")[0].lower() \
                and m["area"] in ("text", "vision_language") and rel in ("finetune", "adapter", "merge", None):
            return family_of(mid), "community_finetune"
        return family_of(mid), "original"

    fams: dict[str, dict] = defaultdict(lambda: {"downloads": 0, "root_repos": {}, "derivatives": 0,
                                                 "derivative_downloads": 0, "areas": defaultdict(int),
                                                 "root_license_tags": defaultdict(int),
                                                 "derivative_license_tags": defaultdict(int),
                                                 "pipeline_tags": defaultdict(int), "top_derivatives": [],
                                                 "kinds": set(), "params": []})
    for mid, m in models.items():
        fam, kind = family_for(mid)
        f = fams[fam]
        f["downloads"] += m["downloads"]
        f["areas"][m["area"]] += m["downloads"]
        f["pipeline_tags"][m["pipeline_tag"]] += 1
        lt = str(m["license_tag"]) if m["license_tag"] is not None else "(none)"
        if kind == "repackage":
            f["derivatives"] += 1
            f["derivative_downloads"] += m["downloads"]
            f["derivative_license_tags"][lt] += 1
            f["top_derivatives"].append((m["downloads"], mid, lt))
        else:
            f["kinds"].add(kind)
            f["root_repos"][mid] = m["downloads"]
            if m.get("params"):
                f["params"].append(m["params"])
            f["root_license_tags"][lt] += 1

    def eligible(f: dict) -> bool:
        ok = bool(f["root_repos"]) and "original" in f["kinds"]
        if args.edge_max_params:
            ok = ok and bool(f["params"]) and min(f["params"]) <= args.edge_max_params
        return ok

    ranked = sorted(fams.items(), key=lambda kv: -kv[1]["downloads"])
    for name, f in ranked:
        f["primary_area"] = max(f["areas"].items(), key=lambda kv: kv[1])[0]

    chosen: list[str] = []
    reason: dict[str, str] = {}
    by_area: dict[str, int] = defaultdict(int)
    for name, f in ranked:
        a = f["primary_area"]
        if by_area[a] < args.per_area and eligible(f):
            chosen.append(name)
            reason[name] = f"top {args.per_area} in area {a}"
            by_area[a] += 1
    for name, f in ranked:
        if len(chosen) >= args.top:
            break
        if name not in reason and eligible(f):
            chosen.append(name)
            reason[name] = "top overall"
    for inc in includes:
        fam = family_for(inc["model_id"])[0]
        if fam not in reason and fam in fams:
            chosen.append(fam)
            reason[fam] = f"explicit include: {inc.get('why', '')}"
    print(f"families: {len(fams)} total, {len(chosen)} chosen, per area {dict(by_area)}")

    # 3. evidence per chosen family
    text_index: dict[str, dict] = {}
    repo_lines = []
    fam_out = []
    for rank, name in enumerate(chosen, 1):
        f = fams[name]
        reps = sorted(f["root_repos"].items(), key=lambda kv: -kv[1])[: args.repos_per_family]
        for mid, _dl in reps:
            info, code = hub.get(f"{HF}/api/models/{mid}", params={"blobs": "false"})
            rec = {"family": name, "model_id": mid, "info_status": code,
                   **{k: models[mid][k] for k in ("downloads", "gated", "license_tag", "license_name",
                                                   "license_link", "pipeline_tag", "base_model", "created_at")},
                   "files": []}
            siblings = [s.get("rfilename", "") for s in (info or {}).get("siblings", [])]
            rec["license_files_in_root"] = [p for p in siblings if "/" not in p and LIC_FILE.search(p)]
            for p in rec["license_files_in_root"][:6]:
                body, c = hub.get(f"{HF}/{mid}/resolve/main/{p}", raw=True)
                entry = {"path": p, "status": c, "url": f"{HF}/{mid}/blob/main/{p}"}
                if body is not None:
                    text = body.decode("utf-8", "replace")
                    sha = hashlib.sha256(body).hexdigest()[:12]
                    entry["sha12"] = sha
                    entry["chars"] = len(text)
                    entry["first_line"] = next((l.strip() for l in text.splitlines() if l.strip()), "")[:200]
                    if sha not in text_index:
                        (OUT / "texts" / f"{sha}.txt").write_text(text[:200000])
                        text_index[sha] = {"first_line": entry["first_line"], "chars": len(text), "seen_in": []}
                    text_index[sha]["seen_in"].append(f"{mid}/{p}")
                rec["files"].append(entry)
            readme, c = hub.get(f"{HF}/{mid}/resolve/main/README.md", raw=True)
            rec["readme_status"] = c
            if readme is not None:
                md = readme.decode("utf-8", "replace")
                rec["readme_license_section"] = readme_license_section(md)
                rec["readme_license_mentions"] = readme_license_mentions(md)
            repo_lines.append(json.dumps(rec, ensure_ascii=False))
        fam_out.append({
            "rank": rank, "family": name, "selected_because": reason[name],
            "primary_area": f["primary_area"], "downloads_30d_total": f["downloads"],
            "kinds": sorted(f["kinds"]),
            "min_params": min(f["params"]) if f["params"] else None,
            "max_params": max(f["params"]) if f["params"] else None,
            "edge_member": bool(f["params"]) and min(f["params"]) <= 4e9,
            "fits_16gb_member": bool(f["params"]) and min(f["params"]) <= 9.5e9,
            "areas": dict(f["areas"]), "pipeline_tags": dict(f["pipeline_tags"]),
            "root_repos": [m for m, _ in sorted(f["root_repos"].items(), key=lambda kv: -kv[1])][:15],
            "root_license_tags": dict(f["root_license_tags"]),
            "derivatives_listed": f["derivatives"], "derivative_downloads": f["derivative_downloads"],
            "derivative_license_tags": dict(f["derivative_license_tags"]),
            "top_derivatives": [{"model_id": m, "downloads": d, "license_tag": lt}
                                for d, m, lt in sorted(f["top_derivatives"], reverse=True)[:8]],
        })
        if rank % 10 == 0:
            print(f"  evidence: {rank}/{len(chosen)} families, {hub.calls} calls")

    (OUT / "families.json").write_text(json.dumps(fam_out, indent=1, ensure_ascii=False) + "\n")
    (OUT / "repos.jsonl").write_text("\n".join(repo_lines) + "\n")
    (OUT / "texts" / "index.json").write_text(json.dumps(text_index, indent=1, ensure_ascii=False) + "\n")
    # Full family ranking (names + downloads only) so later audits can extend the list.
    (OUT / "family_ranking.csv").write_text(
        "rank,family,primary_area,downloads_30d_total,root_repos,derivatives_listed,kinds,min_params\n" +
        "\n".join(f"{i},{n},{f['primary_area']},{f['downloads']},{len(f['root_repos'])},{f['derivatives']},{'|'.join(sorted(f['kinds']))},{min(f['params']) if f['params'] else ''}"
                  for i, (n, f) in enumerate(ranked[:1500], 1)) + "\n")
    meta = {"run_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "models_listed": len(models), "families_total": len(fams), "families_chosen": len(chosen),
            "per_area_selected": dict(by_area), "unique_license_texts": len(text_index),
            "hub_calls": hub.calls, "token": bool(os.environ.get("HF_TOKEN")),
            "args": vars(args), "evidence_level": "PUBLISHED (Hub metadata and repo files)"}
    (OUT / "run_meta.json").write_text(json.dumps(meta, indent=1) + "\n")
    print(json.dumps(meta, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
