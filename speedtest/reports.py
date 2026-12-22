"""Accepted speed reports: storage, and the tables made from them.

data/user_speeds/reports.jsonl holds one accepted report per line, as sent, plus `issue` (the
GitHub issue it came from) and `evidence_level` USER-REPORTED. These numbers are never MEASURED:
nobody from the atlas saw the runs. pipeline/ and paper/ do not read this file.
"""
from __future__ import annotations

import json
import statistics
from pathlib import Path

try:
    from speedtest.atlas_speedtest import MODELS
except ImportError:
    from atlas_speedtest import MODELS

ROOT = Path(__file__).resolve().parent.parent
STORE = ROOT / "data" / "user_speeds" / "reports.jsonl"
LEVEL = "USER-REPORTED"


def load(path: Path = STORE) -> list[dict]:
    return [json.loads(l) for l in path.read_text().splitlines() if l.strip()] if path.exists() else []


def add(report: dict, issue: int, path: Path = STORE, replaces: tuple = ()) -> list[dict]:
    """Store a report. `replaces`: issues from the same sender; one for the same computer gives way,
    so that a person who repeats the test still counts once."""
    same = lambda o: (o["issue"] in replaces and all(  # noqa: E731
        o["machine"][k] == report["machine"][k] for k in ("cpu", "gpu", "ram_gb")))
    kept = [o for o in load(path) if o["issue"] != issue and not same(o)]
    kept.append({"issue": issue, "evidence_level": LEVEL, **report})
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(o, separators=(",", ":")) + "\n" for o in kept))
    return kept


def rows(reports: list[dict]) -> list[dict]:
    """One flat row per speed, with the column names of bench/results where one exists."""
    out = []
    for o in reports:
        m = o["machine"]
        for x in o["results"]:
            spec = MODELS[f"{x['model']}:{x['quant']}"]
            for test, samples in x["tok_s"].items():
                depth = x["context_before"]
                n = int(test[2:])
                out.append({
                    "report": o["issue"], "date": o["date"], "evidence_level": LEVEL,
                    "os": m["os"], "arch": m["arch"], "cpu_model": m["cpu"], "cores_physical": m["cores_physical"],
                    "cores_logical": m["cores_logical"], "ram_gb": m["ram_gb"], "ram_free_gb": m["ram_free_gb"],
                    "swap_in_use": m["swap_in_use"], "gpu": m["gpu"], "gpu_cores": m["gpu_cores"],
                    "vram_gb": m["vram_gb"], "unified_memory": m["unified_memory"], "power": m["power"],
                    "backend": x["backend"], "llama_cpp_build": o["engine"]["llama_cpp_build"],
                    "llama_cpp_commit": o["engine"]["commit"], "threads": x["threads"],
                    "n_gpu_layers": 99 if x["device"] == "gpu" else 0,
                    "model_id": spec["model_id"], "variant_repo": spec["repo"], "variant_file": spec["file"],
                    "quant": x["quant"], "file_size_bytes": spec["bytes"], "params_b": spec["params_b"],
                    "test": test + (f"@d{depth}" if depth else ""), "context_depth": depth, "metric": "tok_s",
                    "value_mean": round(statistics.fmean(samples), 3), "value_std": round(statistics.stdev(samples), 3),
                    "n_repeats": len(samples), "values_raw": ";".join(map(str, samples)),
                    # llama-bench opens a context of exactly the tokens it needs.
                    "n_ctx": depth + n, "peak_mem_gb": x.get("peak_mem_gb"),
                    "peak_mem_method": "peak resident memory of the llama-bench process (wait4 ru_maxrss)"
                                       if x.get("peak_mem_gb") else "",
                    **{f"buffer_{k}_mib": x.get("buffers_mib", {}).get(k) for k in ("model", "kv", "compute")},
                    **{k: o["settings"].get(k) for k in ("n_batch", "n_ubatch", "type_k", "type_v", "flash_attn", "mmap")},
                })
    return out


def site_table(reports: list[dict]) -> dict:
    """Median over reports per hardware, model and backend, for site/speeds.html."""
    groups: dict = {}
    for o in reports:
        m = o["machine"]
        for x in o["results"]:
            on_gpu = x["device"] == "gpu"
            k = (m["cpu"], m["gpu"] if on_gpu else None, m["ram_gb"], x["backend"], x["model"], x["quant"])
            g = groups.setdefault(k, {"n": set(), "read": [], "write": [], "late": [], "latest": ""})
            g["n"].add(o["issue"])
            g["latest"] = max(g["latest"], o["date"])
            if x["context_before"]:
                g["late"].append(statistics.median(x["tok_s"]["tg128"]))
            else:
                g["read"].append(statistics.median(x["tok_s"]["pp512"]))
                g["write"].append(statistics.median(x["tok_s"]["tg128"]))
    med = lambda v: round(statistics.median(v), 1) if v else None  # noqa: E731
    out = []
    for (cpu, gpu, ram, backend, model, quant), g in groups.items():
        spec = MODELS[f"{model}:{quant}"]
        out.append({"cpu": cpu, "gpu": gpu, "ram": ram, "backend": backend, "model": spec["model_id"], "quant": quant,
                    "gb": round(spec["bytes"] / 1e9, 1), "read": med(g["read"]), "write": med(g["write"]),
                    "write_after_4096": med(g["late"]), "range": [min(g["write"]), max(g["write"])] if len(g["write"]) > 1 else None,
                    "reports": len(g["n"]), "latest": g["latest"]})
    out.sort(key=lambda r: (r["gpu"] or r["cpu"], r["cpu"], r["ram"], r["backend"], r["gb"]))
    return {"evidence_level": LEVEL, "reports": len(reports), "rows": out}
