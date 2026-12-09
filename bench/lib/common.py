"""Shared helpers for the speed harness: hardware logging, HF file resolution, CSV output.

Protocol: docs/project-knowledge/06_speed_protocol.md. Every row written here is
MEASURED evidence; `measured_by` says whether the project (GitHub-hosted runner or the
maintainer's machine) or a community member produced it.
"""
from __future__ import annotations

import csv
import datetime as dt
import json
import os
import platform
import re
import shutil
import statistics
import subprocess
from pathlib import Path

BENCH_DIR = Path(__file__).resolve().parent.parent

# One row per (model variant, backend, test). Order is the CSV column order.
CSV_COLUMNS = [
    "run_id", "date_utc", "evidence_level", "measured_by", "machine_id", "tier_id",
    "os", "arch", "cpu_model", "cores_logical", "cores_physical", "ram_gb",
    "mem_bw_gbps", "cpu_flags", "accelerator",
    "task", "backend", "backend_version", "threads", "n_gpu_layers",
    "model_id", "variant_repo", "variant_file", "quant", "file_size_bytes", "params_b",
    "test", "context_depth", "metric", "value_mean", "value_std", "n_repeats", "values_raw",
    "status", "notes",
]

# Machine label -> atlas compute tier id (config/compute_tiers.yaml). Labels the
# atlas has no tier for map to "" and are kept as extra data points.
# Keys are reference_machines ids in config/compute_tiers.yaml.
MACHINE_TIERS = {
    "gh_ubuntu_x64_4c": "cpu_4c_16g",
    "gh_ubuntu_arm64_4c": "cpu_4c_16g",
    "gh_macos_arm64": "",  # 3 vCPU M1 / 7 GB VM: below apple_16g, reported as its own data point
    "maintainer_mac_mini_m2_16g": "apple_16g",
}


def _run(cmd: list[str]) -> str:
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=30).stdout.strip()
    except Exception:  # noqa: BLE001 - best-effort logging only
        return ""


def sysinfo() -> dict:
    """Hardware/OS facts, read from inside the job (runner pools mix CPU models)."""
    info: dict = {"os": f"{platform.system()} {platform.release()}", "arch": platform.machine()}
    if platform.system() == "Linux":
        lscpu = _run(["lscpu"])
        fields = dict(
            (k.strip(), v.strip()) for k, v in
            (line.split(":", 1) for line in lscpu.splitlines() if ":" in line)
        )
        info["cpu_model"] = fields.get("Model name", platform.processor())
        logical = os.cpu_count() or 0
        threads_per_core = int(fields.get("Thread(s) per core", "1") or 1)
        info["cores_logical"] = logical
        info["cores_physical"] = logical // max(threads_per_core, 1)
        with open("/proc/meminfo") as f:
            kb = int(next(l for l in f if l.startswith("MemTotal")).split()[1])
        info["ram_gb"] = round(kb / 1024**2, 1)
        flags = fields.get("Flags", "")
        keep = ["avx2", "avx512f", "avx512_vnni", "avx_vnni", "amx_tile", "f16c", "fma",
                "asimd", "asimddp", "sve", "sve2", "i8mm", "bf16"]
        info["cpu_flags"] = " ".join(f for f in keep if re.search(rf"\b{f}\b", flags))
        os_release = _run(["sh", "-c", ". /etc/os-release && echo $PRETTY_NAME"])
        if os_release:
            info["os"] = f"{os_release} (kernel {platform.release()})"
    elif platform.system() == "Darwin":
        info["cpu_model"] = _run(["sysctl", "-n", "machdep.cpu.brand_string"])
        info["cores_logical"] = int(_run(["sysctl", "-n", "hw.logicalcpu"]) or 0)
        info["cores_physical"] = int(_run(["sysctl", "-n", "hw.physicalcpu"]) or 0)
        info["ram_gb"] = round(int(_run(["sysctl", "-n", "hw.memsize"]) or 0) / 1024**3, 1)
        info["cpu_flags"] = ""
        info["os"] = f"macOS {_run(['sw_vers', '-productVersion'])}"
    else:
        info.update(cpu_model=platform.processor(), cores_logical=os.cpu_count(),
                    cores_physical=os.cpu_count(), ram_gb="", cpu_flags="")
    img = os.environ.get("ImageOS"), os.environ.get("ImageVersion")
    if any(img):
        info["os"] += f" [runner image {img[0]} {img[1]}]"
    info["disk_free_gb"] = round(shutil.disk_usage(Path.home()).free / 1024**3, 1)
    return info


def measure_bandwidth(threads: int | None = None) -> float | None:
    """STREAM-style triad (bench/tools/stream_triad.c). Returns best GB/s, or None."""
    src = BENCH_DIR / "tools" / "stream_triad.c"
    exe = Path(os.environ.get("ATLAS_BENCH_CACHE", Path.home() / ".cache/atlas-bench")) / "stream_triad"
    exe.parent.mkdir(parents=True, exist_ok=True)
    cc = shutil.which("cc") or shutil.which("gcc") or shutil.which("clang")
    if not cc:
        return None
    if not exe.exists():
        r = subprocess.run([cc, "-O3", "-o", str(exe), str(src), "-lpthread"], capture_output=True, text=True)
        if r.returncode != 0:
            print(r.stderr)
            return None
    out = _run([str(exe), str(threads or os.cpu_count() or 1)])
    m = re.search(r"best_triad_gbps=([\d.]+)", out)
    return float(m.group(1)) if m else None


def base_row(args, info: dict, mem_bw: float | None) -> dict:
    return {
        "run_id": args.run_id,
        "date_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "evidence_level": "MEASURED",
        "measured_by": args.measured_by,
        "machine_id": args.machine_id,
        "tier_id": args.tier_id if args.tier_id is not None else MACHINE_TIERS.get(args.machine_id, ""),
        "os": info.get("os", ""), "arch": info.get("arch", ""),
        "cpu_model": info.get("cpu_model", ""),
        "cores_logical": info.get("cores_logical", ""), "cores_physical": info.get("cores_physical", ""),
        "ram_gb": info.get("ram_gb", ""),
        "mem_bw_gbps": round(mem_bw, 1) if mem_bw else "",
        "cpu_flags": info.get("cpu_flags", ""),
        "accelerator": args.accelerator,
    }


def stats(values: list[float]) -> tuple[float, float]:
    mean = statistics.fmean(values)
    std = statistics.stdev(values) if len(values) > 1 else 0.0
    return mean, std


class CsvSink:
    def __init__(self, path: str | Path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        new = not self.path.exists()
        self.f = open(self.path, "a", newline="")
        self.w = csv.DictWriter(self.f, fieldnames=CSV_COLUMNS, extrasaction="ignore")
        if new:
            self.w.writeheader()

    def write(self, row: dict) -> None:
        self.w.writerow({k: row.get(k, "") for k in CSV_COLUMNS})
        self.f.flush()
        print("ROW", json.dumps({k: row.get(k, "") for k in ("model_id", "quant", "backend", "test", "value_mean", "value_std", "status", "notes")}))


def hf_retry(fn, *a, tries: int = 6, **kw):
    """Call a huggingface_hub function, backing off on HTTP 429/5xx. Many parallel jobs
    share one token, and the Hub rate-limits API calls per account."""
    import random
    import time

    for i in range(tries):
        try:
            return fn(*a, **kw)
        except Exception as e:  # noqa: BLE001
            msg = str(e)
            retry = any(c in msg for c in ("429", "Too Many Requests", "502", "503", "504", "timed out"))
            if not retry or i == tries - 1:
                raise
            wait = min(300, 15 * 2 ** i) * (0.5 + random.random())
            print(f"HF rate limit/server error, retrying in {wait:.0f}s: {msg[:120]}", flush=True)
            time.sleep(wait)


_INFO_CACHE: dict = {}


def repo_files(repo: str, repo_type: str = "model") -> list[tuple[str, int | None]]:
    """(filename, size) for every file in a repo; one API call per repo per process."""
    key = (repo, repo_type)
    if key not in _INFO_CACHE:
        from huggingface_hub import HfApi

        api = HfApi()
        fn = api.model_info if repo_type == "model" else api.dataset_info
        info = hf_retry(fn, repo, files_metadata=True)
        _INFO_CACHE[key] = [(s.rfilename, s.size) for s in info.siblings]
    return _INFO_CACHE[key]


def resolve_hf_file(repo: str, pattern: str, repo_type: str = "model") -> tuple[str | None, int | None]:
    """Find the single file in `repo` whose name ends with `-<pattern>.gguf` (case-insensitive),
    or matches `pattern` exactly when it contains a slash or a dot. Split GGUFs are skipped."""
    try:
        files = repo_files(repo, repo_type)
    except Exception as e:  # noqa: BLE001
        print(f"resolve: cannot read {repo}: {e}")
        return None, None
    if "/" in pattern or pattern.endswith((".gguf", ".bin", ".onnx")):
        hits = [f for f in files if f[0] == pattern]
    else:
        rx = re.compile(rf"[-_.]{re.escape(pattern)}\.gguf$", re.IGNORECASE)
        hits = [f for f in files if rx.search(f[0]) and not re.search(r"-\d{5}-of-\d{5}", f[0])]
        hits.sort(key=lambda f: ("/" in f[0], len(f[0])))  # prefer top-level, shortest name
    return hits[0] if hits else (None, None)


def hf_download(repo: str, filename: str, repo_type: str = "model") -> Path:
    from huggingface_hub import hf_hub_download

    return Path(hf_retry(hf_hub_download, repo, filename, repo_type=repo_type))


def add_common_args(p) -> None:
    p.add_argument("--run-id", default=os.environ.get("GITHUB_RUN_ID", "local"))
    p.add_argument("--measured-by", default="community", choices=["project", "community"],
                   help="project = GitHub-hosted runner or the maintainer's machine; community otherwise")
    p.add_argument("--machine-id", required=True,
                   help='reference machine id from config/compute_tiers.yaml (e.g. gh_ubuntu_x64_4c, '
                        'maintainer_mac_mini_m2_16g) or, for community runs, a short slug such as '
                        '"rtx4090_ryzen7950x_64g"')
    p.add_argument("--tier-id", default=None, help="atlas compute tier id, if the machine matches one")
    p.add_argument("--accelerator", default="none", help='e.g. "none", "Apple M2 GPU (10-core)", "RTX 4090"')
    p.add_argument("--out", required=True, help="CSV file to append to")
    p.add_argument("--repeats", type=int, default=3)
    p.add_argument("--no-bandwidth", action="store_true", help="skip the STREAM triad")
