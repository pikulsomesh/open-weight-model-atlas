"""Turn bench/catalog.json (exported by the data pipeline) into GitHub Actions matrices.

One job per model on the x64 runner; the top `--extra-top` models per sub-area by
downloads also run on arm64 Linux and arm64 macOS. Each matrix is capped at 256 jobs
(GitHub's limit), split into chunks `cat0`, `cat1`, ... Models whose sub-area has no
runnable backend are listed under `unsupported` in the plan log (not silently dropped).

Catalog entry: {model_id, sub_area, params_total, hf_downloads, variants: [{record_id,
repo, file, format, quant_type}]}.
"""
from __future__ import annotations

import json
from collections import defaultdict

# sub_area prefix -> (task, preferred backend). "gguf" needs a GGUF variant; "hf" uses the
# original safetensors repo through hf_bench.py.
ROUTES = [
    ("text.", "llm", "gguf"),
    ("retrieval.embeddings", "embed", "gguf|hf"),
    ("retrieval.reranking", "rerank", "gguf|hf"),
    ("speech.asr", "asr", "hf"),
    ("speech.tts", "tts", "hf"),
    ("vision.classification_detection", "vision", "hf"),
    ("vision.segmentation", "vision", "hf"),
    ("vision.vqa", "vlm", "gguf"),
    ("vision.reasoning", "vlm", "gguf"),
    ("vision.ocr_document", "vlm", "gguf"),
    ("multimodal.", "vlm", "gguf"),
    ("imagegen.t2i", "image", "hf"),
    ("video.t2v", "video", "hf"),
    ("video.i2v", "video", "hf"),
    ("audio.music_gen", "music", "hf"),
]
GGUF_PREF = ["bartowski", "unsloth", "ggml-org", "lmstudio-community"]


def route(sub_area: str):
    for prefix, task, backend in ROUTES:
        if sub_area.startswith(prefix):
            return task, backend
    return None, None


def pick_gguf(variants: list[dict]) -> str | None:
    repos = [v["repo"] for v in variants if v.get("format") == "gguf" and v.get("repo")]
    for pref in GGUF_PREF:
        for r in repos:
            if r.split("/")[0] == pref:
                return r
    return repos[0] if repos else None


EDGE_FULL_LADDER_MAX = 4e9  # <=4B: full quant ladder; 4-9B: the quants that fit a 16 GB / 14 GB-disk runner


def build(catalog: list[dict], runners: dict, want_runner, extra_top: int, max_params: float = 1e10,
          min_params: float = 0.0, areas: str = "", offset: int = 0, limit: int = 1024,
          breadth: bool = False, batch: int = 1, only: set | None = None):
    """Return (chunks of <=256 jobs, unsupported). `areas` = comma list of sub-area prefixes;
    `offset`/`limit` select a wave of the sorted job list, so very large catalogs run as
    several consecutive runs of at most 4 x 256 jobs. `breadth` switches to the breadth ladders at
    context depth 0; `batch` > 1 packs that many consecutive same-runner, same-task models into one
    job (one llama.cpp build and one runner start per batch). `only` = model ids to keep (the gap
    queue written by tools/coverage_audit.py); None keeps every model."""
    jobs, unsupported, seen = [], [], set()
    by_area = defaultdict(list)
    for m in catalog:
        if not (min_params < (m.get("params_total") or 0) <= max_params) or m["model_id"] in seen:
            continue
        if areas and not any(m["sub_area"].startswith(a) for a in areas.split(",")):
            continue
        if only is not None and m["model_id"] not in only:
            continue
        seen.add(m["model_id"])
        by_area[m["sub_area"]].append(m)
    for area, ms in by_area.items():
        ms.sort(key=lambda m: -(m.get("hf_downloads") or 0))
        for rank, m in enumerate(ms):
            task, backend = route(area)
            if not task:
                unsupported.append((m["model_id"], area, "no runner for this sub-area"))
                continue
            gguf = pick_gguf(m.get("variants", []))
            if backend == "gguf" and not gguf:
                unsupported.append((m["model_id"], area, "no GGUF variant"))
                continue
            use = "gguf" if (gguf and "gguf" in backend) else "hf"
            params_b = round((m.get("params_total") or 0) / 1e9, 3)
            big = (m.get("params_total") or 0) > EDGE_FULL_LADDER_MAX
            # the 7 GB macOS VM cannot hold 4-9B models; arm64 Linux can
            extra = ["linux-arm64"] if big else ["linux-arm64", "macos-arm64"]
            rs = ["linux-x64"] + (extra if rank < extra_top else [])
            for r in rs:
                if not want_runner(r):
                    continue
                jobs.append({"runner": r, "runs_on": runners[r]["runs_on"], "machine_id": runners[r]["machine_id"],
                             "task": task, "backend": use, "model_id": m["model_id"], "repo": gguf if use == "gguf" else m["model_id"],
                             "params_b": params_b, "sub_area": area, "rank": rank,
                             "ladder": ("breadth9" if big else "breadth") if breadth else ("large9" if big else "catalog"),
                             "depths": "0" if breadth else ""})
    # x64 first so the atlas's main tier fills in early
    jobs.sort(key=lambda j: (j["runner"] != "linux-x64", j["rank"], j["task"]))
    total = len(jobs)
    if batch > 1:
        limit = max(limit, 1024 * batch)
    jobs = jobs[offset:offset + limit]
    print(f"catalog wave: models {offset}..{offset + len(jobs)} of {total}", file=__import__("sys").stderr)
    if batch > 1:  # group by task inside the wave so a batch holds models of one kind
        jobs.sort(key=lambda j: (j["runner"] != "linux-x64", j["task"], j["backend"], j["rank"]))
        # Job outputs are capped at 1 MB, so a batch carries "model_id,repo,params_b" triples and the
        # shared fields once; run_catalog.sh picks the ladder per item from params_b.
        packed, cur = [], []
        for j in jobs + [None]:
            if cur and (j is None or len(cur) == batch or (j["runner"], j["task"], j["backend"]) !=
                        (cur[0]["runner"], cur[0]["task"], cur[0]["backend"])):
                head = cur[0]
                packed.append({**{k: head[k] for k in ("runner", "runs_on", "machine_id", "task", "backend", "depths")},
                               "model_id": f"{len(cur)} models from {head['model_id']}", "repo": "", "params_b": 0,
                               "ladder": "breadth" if breadth else "catalog",
                               "items": ";".join(f"{x['model_id']},{x['repo']},{x['params_b']}" for x in cur)})
                cur = []
            if j is not None:
                cur.append(j)
        jobs = packed
    # spread over 4 chunks when it fits, so each chunk's max-parallel cap adds up to the run's share
    size = min(256, max(1, -(-len(jobs) // 4)))
    chunks = [jobs[i:i + size] for i in range(0, len(jobs), size)]
    return chunks, unsupported


def load(path: str) -> list[dict]:
    data = json.load(open(path))
    return data["models"] if isinstance(data, dict) else data
