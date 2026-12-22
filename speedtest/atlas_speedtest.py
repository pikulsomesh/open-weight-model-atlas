#!/usr/bin/env python3
"""Open-Weight Model Atlas: speed test for your own computer.

    python3 atlas_speedtest.py                 standard test (three models, 4.0 GB download)
    python3 atlas_speedtest.py --mode quick    one small model, 0.4 GB
    python3 atlas_speedtest.py --mode full     nine files on processor and graphics chip, 20 GB
    python3 atlas_speedtest.py --what          show what the test records about this computer, then stop

What it does: downloads one fixed build of llama.cpp and a few open models, times how fast
they read and write text, prints the result, and saves it as a file next to you.

What it never does: send anything by itself. At the end it shows the whole report and asks
whether to open GitHub's form with the report filled in. You press the final button there.
It does not record your name, computer name, folders, serial numbers, network address or
anything you typed. It needs Python 3.8 or newer and nothing else.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import platform
import re
import shutil
import ssl
import subprocess
import sys
import tarfile
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import webbrowser
import zipfile
from pathlib import Path

SCHEMA = "atlas-speed-report/1"
TEST_VERSION = "1.0"
REPO_URL = "https://github.com/pikulsomesh/open-weight-model-atlas"
FORM = REPO_URL + "/issues/new"
MAX_URL = 7500  # GitHub refuses addresses above about 8,000 characters
REPEATS = 3

# One fixed llama.cpp build for everyone, so that speeds differ by computer and not by version.
# SHA-256 values are the digests GitHub publishes for the release files.
LLAMA_BUILD = "b13588"
LLAMA_URL = "https://github.com/ggml-org/llama.cpp/releases/download/{b}/llama-{b}-bin-{k}"
AMX_LIBRARIES = ("ggml-cpu-sapphirerapids.dll",)  # the only AMX one in this build; see drop_amx
LLAMA_FILES = {  # (system, arch, wants graphics chip) -> (file suffix, sha256)
    ("Darwin", "arm64", True): ("macos-arm64.tar.gz",
        "9859dc6d63643cc77e4b0388290df715e792dd7cdf9773013f4318c158ddb695"),
    ("Darwin", "arm64", False): ("macos-arm64.tar.gz",
        "9859dc6d63643cc77e4b0388290df715e792dd7cdf9773013f4318c158ddb695"),
    ("Linux", "x64", False): ("ubuntu-x64.tar.gz",
        "9e7aa331e8e1e0469a90d60c7edec0ea3f10e8792da900eab0b1b22b49234887"),
    ("Linux", "x64", True): ("ubuntu-vulkan-x64.tar.gz",
        "823eb3a3f38f0c92d9bd6a649573b81e2d2a639ca9e8e4987367a5ffe9d9aa98"),
    ("Linux", "arm64", False): ("ubuntu-arm64.tar.gz",
        "6cf8fc1303a2bfd280db21e71e1de9c6c81365018b2b77611f38abd2e22b97c2"),
    ("Linux", "arm64", True): ("ubuntu-vulkan-arm64.tar.gz",
        "5b11d5b9bce4c135f91341cc5ac2bfd8b9bdbbe06c6451a61ca63e5ae8690ce8"),
    ("Windows", "x64", False): ("win-cpu-x64.zip",
        "086f0bda4243a48d017b2dca8dc11afb40620739853b2077f2704e67d558a9ad"),
    ("Windows", "x64", True): ("win-vulkan-x64.zip",
        "2de2b90df2467e5b2172f8bfb9a125e036e518a6a8dba7521e86e67a15312e6e"),
    ("Windows", "arm64", False): ("win-cpu-arm64.zip",
        "d267109601096db576efc10659f5fb6e34bf944685a05188bb45be97128724e5"),
    ("Windows", "arm64", True): ("win-vulkan-arm64.zip",
        "a7579371ebbc3960ce68f19d0d200120355a6d7da7bb748ee8662c08c375687c"),
}

# The same files the atlas has measured on its own machines. key -> facts used by the report checker too.
MODELS = {
    "qwen3-0.6b:Q4_K_M": {"model_id": "Qwen/Qwen3-0.6B", "params_b": 0.6, "bytes": 396705472,
        "repo": "unsloth/Qwen3-0.6B-GGUF", "revision": "50968a4468ef4233ed78cd7c3de230dd1d61a56b",
        "file": "Qwen3-0.6B-Q4_K_M.gguf",
        "sha256": "ac2d97712095a558e31573f62f466a3f9d93990898b0ec79d7c974c1780d524a"},
    "qwen3-0.6b:Q8_0": {"model_id": "Qwen/Qwen3-0.6B", "params_b": 0.6, "bytes": 639447744,
        "repo": "unsloth/Qwen3-0.6B-GGUF", "revision": "50968a4468ef4233ed78cd7c3de230dd1d61a56b",
        "file": "Qwen3-0.6B-Q8_0.gguf",
        "sha256": "e150ed544dfe6016930c026a93913a5e3184181ebfe6ab2223ae01dd0491784c"},
    "qwen3-1.7b:Q4_K_M": {"model_id": "Qwen/Qwen3-1.7B", "params_b": 1.7, "bytes": 1107409472,
        "repo": "unsloth/Qwen3-1.7B-GGUF", "revision": "d7f544eead698dbd1f15126ef60b45a1e1933222",
        "file": "Qwen3-1.7B-Q4_K_M.gguf",
        "sha256": "b139949c5bd74937ad8ed8c8cf3d9ffb1e99c866c823204dc42c0d91fa181897"},
    "qwen3-1.7b:Q8_0": {"model_id": "Qwen/Qwen3-1.7B", "params_b": 1.7, "bytes": 1834426944,
        "repo": "unsloth/Qwen3-1.7B-GGUF", "revision": "d7f544eead698dbd1f15126ef60b45a1e1933222",
        "file": "Qwen3-1.7B-Q8_0.gguf",
        "sha256": "0becaa825564295d82e9af4d008bca5f8b7f5f73bf1c6a0b58f7c53ef26b47fd"},
    "llama-3.2-3b:Q4_K_M": {"model_id": "meta-llama/Llama-3.2-3B-Instruct", "params_b": 3.2, "bytes": 2019377696,
        "repo": "bartowski/Llama-3.2-3B-Instruct-GGUF", "revision": "5ab33fa94d1d04e903623ae72c95d1696f09f9e8",
        "file": "Llama-3.2-3B-Instruct-Q4_K_M.gguf",
        "sha256": "6c1a2b41161032677be168d354123594c0e6e67d2b9227c84f296ad037c728ff"},
    "gemma-3-4b:Q4_K_M": {"model_id": "google/gemma-3-4b-it", "params_b": 3.9, "bytes": 2489758112,
        "repo": "bartowski/google_gemma-3-4b-it-GGUF", "revision": "71506238f970075ca85125cd749c28b1b0eee84e",
        "file": "google_gemma-3-4b-it-Q4_K_M.gguf",
        "sha256": "4996030242583a40aa151ff93f49ed787ac8c25e4120c3ae4588b2e2a7d1ae94"},
    "qwen3-4b:Q4_K_M": {"model_id": "Qwen/Qwen3-4B", "params_b": 4.0, "bytes": 2497281312,
        "repo": "unsloth/Qwen3-4B-GGUF", "revision": "22c9fc8a8c7700b76a1789366280a6a5a1ad1120",
        "file": "Qwen3-4B-Q4_K_M.gguf",
        "sha256": "f6f851777709861056efcdad3af01da38b31223a3ba26e61a4f8bf3a2195813a"},
    "qwen3-4b:Q8_0": {"model_id": "Qwen/Qwen3-4B", "params_b": 4.0, "bytes": 4280405792,
        "repo": "unsloth/Qwen3-4B-GGUF", "revision": "22c9fc8a8c7700b76a1789366280a6a5a1ad1120",
        "file": "Qwen3-4B-Q8_0.gguf",
        "sha256": "eed555233267a33c7e8ee31682762cc7751b3f6d224039086e0e846f05fffa5d"},
    "qwen3-8b:Q4_K_M": {"model_id": "Qwen/Qwen3-8B", "params_b": 8.2, "bytes": 5027784512,
        "repo": "unsloth/Qwen3-8B-GGUF", "revision": "a6adef130ffb23ddaf1a62fec9dced968c9bc482",
        "file": "Qwen3-8B-Q4_K_M.gguf",
        "sha256": "120307ba529eb2439d6c430d94104dabd578497bc7bfe7e322b5d9933b449bd4"},
}
MODES = {
    "quick": ["qwen3-0.6b:Q4_K_M"],
    "standard": ["qwen3-0.6b:Q4_K_M", "qwen3-1.7b:Q4_K_M", "qwen3-4b:Q4_K_M"],
    "full": list(MODELS),
}
BACKENDS = ("llama_cpp_cpu", "llama_cpp_metal", "llama_cpp_cuda", "llama_cpp_vulkan", "llama_cpp_rocm", "llama_cpp_sycl")


def say(msg: str = "") -> None:
    print(msg, flush=True)


def run(cmd: list, timeout: int = 30) -> str:
    try:
        return subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=timeout,
                              universal_newlines=True, errors="replace").stdout.strip()
    except Exception:  # noqa: BLE001 - a missing tool only means the field stays empty
        return ""


def ask(question: str, assume_yes: bool = False) -> bool:
    if assume_yes:
        return True
    try:
        return input(question + " [y/N] ").strip().lower() in ("y", "yes")
    except EOFError:
        return False


def clean(text: str) -> str:
    """Hardware names only: plain characters, single spaces, 80 at most."""
    return re.sub(r"\s+", " ", re.sub(r"[^A-Za-z0-9 .,()+/_-]", " ", text or "")).strip()[:80]


def to_int(text: str):
    m = re.search(r"\d+", text or "")
    return int(m.group()) if m else None


# --- what this computer is ---------------------------------------------------------------------

def machine_info() -> dict:
    system = platform.system()
    arch = {"amd64": "x86_64", "aarch64": "arm64"}.get(platform.machine().lower(), platform.machine().lower())
    m = {"os": system, "arch": arch, "cpu": "", "cores_physical": None, "cores_logical": os.cpu_count(),
         "ram_gb": None, "ram_free_gb": None, "swap_in_use": None,
         "gpu": None, "gpu_cores": None, "vram_gb": None, "unified_memory": False, "power": None}
    gib = 1024 ** 3
    if system == "Darwin":
        m["os"] = "macOS " + run(["sw_vers", "-productVersion"])
        m["cpu"] = run(["sysctl", "-n", "machdep.cpu.brand_string"])
        m["cores_physical"] = to_int(run(["sysctl", "-n", "hw.physicalcpu"]))
        m["ram_gb"] = (to_int(run(["sysctl", "-n", "hw.memsize"])) or 0) / gib
        vm = run(["vm_stat"])
        page = to_int((re.search(r"page size of (\d+)", vm) or [""])[0]) or 4096
        free = sum(to_int(x) or 0 for x in re.findall(r"Pages (?:free|inactive|speculative):\s+(\d+)", vm))
        m["ram_free_gb"] = free * page / gib if free else None
        sw = re.search(r"used = ([\d.]+)M", run(["sysctl", "-n", "vm.swapusage"]))
        m["swap_in_use"] = float(sw.group(1)) > 0 if sw else None
        batt = run(["pmset", "-g", "batt"])
        m["power"] = "battery" if "Battery Power" in batt else "mains" if "AC Power" in batt else None
        if arch == "arm64":
            m["unified_memory"] = True
            m["gpu"] = m["cpu"] + " GPU"
            try:
                shown = json.loads(run(["system_profiler", "SPDisplaysDataType", "-json"], 60))["SPDisplaysDataType"]
                m["gpu_cores"] = next((to_int(str(d["sppci_cores"])) for d in shown if d.get("sppci_cores")), None)
            except Exception:  # noqa: BLE001
                pass
    elif system == "Linux":
        try:
            rel = dict(l.strip().split("=", 1) for l in open("/etc/os-release", errors="replace") if "=" in l)
            m["os"] = "Linux " + " ".join(rel.get(k, "").strip('"') for k in ("NAME", "VERSION_ID"))
        except OSError:
            pass
        info = {}
        for line in run(["lscpu"]).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                info.setdefault(k.strip(), v.strip())
        m["cpu"] = info.get("Model name", "")
        try:  # small boards name the board, not the processor ("Raspberry Pi 5 Model B Rev 1.0")
            board = open("/proc/device-tree/model", errors="replace").read().strip("\0 \n")
            m["cpu"] = (board + " " + m["cpu"]).strip()
        except OSError:
            pass
        m["cores_physical"] = (to_int(info.get("Core(s) per socket")) or 0) * (to_int(info.get("Socket(s)")) or 1) or None
        try:
            mem = {l.split(":")[0]: to_int(l) for l in open("/proc/meminfo")}
            mem = {k: v for k, v in mem.items() if v is not None}
            m["ram_gb"] = mem["MemTotal"] * 1024 / gib
            m["ram_free_gb"] = mem.get("MemAvailable", 0) * 1024 / gib
            m["swap_in_use"] = mem.get("SwapTotal", 0) - mem.get("SwapFree", 0) > 0
        except (OSError, KeyError):
            pass
        for p in Path("/sys/class/power_supply").glob("*"):
            try:
                if (p / "type").read_text().strip() == "Mains":
                    m["power"] = "mains" if (p / "online").read_text().strip() == "1" else "battery"
            except OSError:
                pass
    elif system == "Windows":
        import ctypes
        import winreg

        m["os"] = "Windows " + ("11" if sys.getwindowsversion().build >= 22000 else platform.release())
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"HARDWARE\DESCRIPTION\System\CentralProcessor\0") as k:
            m["cpu"] = winreg.QueryValueEx(k, "ProcessorNameString")[0]
        m["cores_physical"] = to_int(run(["powershell", "-NoProfile", "-Command",
                                         "(Get-CimInstance Win32_Processor | Measure-Object NumberOfCores -Sum).Sum"], 60))

        class Mem(ctypes.Structure):
            _fields_ = [("size", ctypes.c_ulong), ("load", ctypes.c_ulong)] + [
                (n, ctypes.c_ulonglong) for n in ("total", "avail", "tpage", "apage", "tvirt", "avirt", "ext")]

        mem = Mem()
        mem.size = ctypes.sizeof(Mem)
        if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(mem)):
            m["ram_gb"], m["ram_free_gb"] = mem.total / gib, mem.avail / gib

        class Power(ctypes.Structure):
            _fields_ = [(n, ctypes.c_ubyte) for n in ("ac", "flag", "pct", "saver")] + [
                ("life", ctypes.c_ulong), ("full", ctypes.c_ulong)]

        power = Power()
        if ctypes.windll.kernel32.GetSystemPowerStatus(ctypes.byref(power)):
            m["power"] = {0: "battery", 1: "mains"}.get(power.ac)
    nv = run(["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader,nounits"]).splitlines()
    if nv and "," in nv[0]:
        name, mib = nv[0].rsplit(",", 1)
        m["gpu"], m["vram_gb"] = name, (to_int(mib) or 0) / 1024 or None
    for k in ("os", "cpu", "gpu"):
        m[k] = clean(m[k]) if m[k] else m[k]
    for k in ("ram_gb", "ram_free_gb", "vram_gb"):
        m[k] = round(m[k], 1) if m[k] else None
    return m


# --- downloads -----------------------------------------------------------------------------------

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def fetch(url: str, dest: Path, digest: str, label: str) -> Path:
    """Download to `dest` and accept the file only if its SHA-256 matches the one written above."""
    if dest.exists() and sha256(dest) == digest:
        return dest
    dest.parent.mkdir(parents=True, exist_ok=True)
    part = dest.with_name(dest.name + ".part")
    say(f"Downloading {label}")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "atlas-speedtest"})
        with urllib.request.urlopen(req, timeout=60) as r, open(part, "wb") as f:
            total, done, shown = int(r.headers.get("Content-Length") or 0), 0, 0
            for block in iter(lambda: r.read(1 << 20), b""):
                f.write(block)
                done += len(block)
                if total and done * 10 // total > shown:
                    shown = done * 10 // total
                    print(f"  {shown * 10}%", end="\r" if sys.stdout.isatty() else "\n", flush=True)
    except (urllib.error.URLError, ssl.SSLError) as e:
        # Some Python installers on macOS come without root certificates; the system's curl has them.
        if "CERTIFICATE" not in str(e).upper() or not shutil.which("curl"):
            raise SystemExit(f"Could not download {label}: {e}")
        if subprocess.call(["curl", "-fL", "--retry", "3", "-o", str(part), url]):
            raise SystemExit(f"Could not download {label}.")
    got = sha256(part)
    if got != digest:
        part.unlink()
        raise SystemExit(f"{label}: the downloaded file is not the expected one (SHA-256 {got}). Stopped.")
    part.replace(dest)
    return dest


def get_llama_bench(cache: Path, want_gpu: bool) -> Path:
    system = platform.system()
    arch = "arm64" if platform.machine().lower() in ("arm64", "aarch64") else "x64"
    entry = LLAMA_FILES.get((system, arch, want_gpu)) or LLAMA_FILES.get((system, arch, False))
    if not entry:
        raise SystemExit(f"There is no ready-made llama.cpp for {system} {arch}. Build it yourself and pass "
                         "--llama-bench /path/to/llama-bench")
    kind, digest = entry
    home = cache / f"llama-{LLAMA_BUILD}-{kind.split('.')[0]}"
    name = "llama-bench.exe" if system == "Windows" else "llama-bench"
    found = list(home.rglob(name)) if home.exists() else []
    if not found:
        archive = fetch(LLAMA_URL.format(b=LLAMA_BUILD, k=kind), cache / f"{home.name}.{kind.split('.', 1)[1]}",
                        digest, f"llama.cpp {LLAMA_BUILD} ({kind})")
        home.mkdir(parents=True, exist_ok=True)
        if kind.endswith(".zip"):
            with zipfile.ZipFile(archive) as z:
                z.extractall(home)
        else:
            with tarfile.open(archive) as t:
                t.extractall(home, **({"filter": "data"} if hasattr(tarfile, "data_filter") else {}))
        archive.unlink()
        found = list(home.rglob(name))
    if not found:
        raise SystemExit("llama-bench is missing from the llama.cpp download.")
    if system == "Windows":
        drop_amx(found[0].parent)
    else:
        found[0].chmod(0o755)
    return found[0]


def drop_amx(folder: Path) -> None:
    """Remove the processor libraries that use Intel AMX, so llama.cpp picks the next best one.

    On Windows, llama.cpp allocates the AMX weight buffer with _aligned_malloc but releases it with free()
    (ggml/src/ggml-cpu/amx/amx.cpp, still so in b13588), which stops the program with 0xC0000374.
    """
    for name in AMX_LIBRARIES:
        path = folder / name
        if path.exists():
            path.unlink()


# --- the test ------------------------------------------------------------------------------------

def bench(exe: Path, args: list, timeout: int = 3600):
    """Run llama-bench. Returns (parsed JSON, peak memory in GB or None, its log)."""
    with tempfile.TemporaryFile() as out, tempfile.TemporaryFile() as err:
        p = subprocess.Popen([str(exe), "-o", "json", *args], stdout=out, stderr=err)
        peak, end = None, time.time() + timeout
        try:
            if hasattr(os, "wait4"):  # macOS and Linux report the peak of exactly this process
                while True:
                    pid, status, use = os.wait4(p.pid, os.WNOHANG)
                    if pid:
                        p.returncode = os.WEXITSTATUS(status) if os.WIFEXITED(status) else -os.WTERMSIG(status)
                        peak = use.ru_maxrss * (1 if sys.platform == "darwin" else 1024) / 1024 ** 3
                        break
                    if time.time() > end:
                        raise subprocess.TimeoutExpired("llama-bench", timeout)
                    time.sleep(0.2)
            else:
                p.wait(timeout)
        except BaseException:  # also on Ctrl-C: never leave the test running in the background
            p.kill()
            p.wait()
            raise
        out.seek(0)
        err.seek(0)
        text, log = out.read().decode("utf-8", "replace"), err.read().decode("utf-8", "replace")
    if p.returncode:
        raise RuntimeError(f"llama-bench stopped with code {p.returncode}: {log.strip()[-300:]}")
    return json.loads(text), round(peak, 2) if peak else None, log


def buffers(log: str) -> dict:
    """Memory llama.cpp says it reserved, in MiB, summed over processor and graphics chip."""
    model, last = [], {}
    for where, kind, size in re.findall(r"(\S+)\s+(model|KV|compute) buffer size\s*=\s*([\d.]+) MiB", log):
        if kind == "model":  # the weights are listed in many pieces
            model.append(float(size))
        else:  # the first context is the 512-token test; later ones are smaller
            last.setdefault((where, kind.lower()), float(size))
    found = {"model": round(sum(model), 1)} if model else {}
    for kind in ("kv", "compute"):
        sizes = [v for (_, k), v in last.items() if k == kind]
        if sizes:
            found[kind] = round(sum(sizes), 1)
    return found


def backend_of(row: dict, device: str) -> str:
    if device == "cpu":
        return "llama_cpp_cpu"
    names = str(row.get("backends", "")).lower()
    for key, name in (("cuda", "cuda"), ("metal", "metal"), ("mtl", "metal"), ("rocm", "rocm"), ("hip", "rocm"),
                      ("vulkan", "vulkan"), ("sycl", "sycl")):
        if key in names:
            return "llama_cpp_" + name
    return "llama_cpp_cpu"


def test_model(exe: Path, gguf: Path, key: str, device: str, depth: int, report: dict) -> dict:
    where = ["-ngl", "99" if device == "gpu" else "0"]
    if device == "cpu" and platform.system() == "Darwin":
        where += ["-dev", "none"]  # the only Mac build has Metal in it; elsewhere a processor-only build is used
    base = ["-m", str(gguf), *where]
    tests = ["-p", "0", "-n", "128", "-d", str(depth)] if depth else ["-p", "512", "-n", "128"]
    rows, peak, _ = bench(exe, [*base, *tests, "-r", str(REPEATS)])
    first = rows[0]
    report["engine"].update(llama_cpp_build=first.get("build_number"), commit=str(first.get("build_commit", ""))[:12])
    report["settings"].update({k: first.get(k) for k in ("n_batch", "n_ubatch", "type_k", "type_v")},
                              flash_attn=first.get("flash_attn"))
    if device == "gpu" and not report["machine"]["gpu"]:
        report["machine"]["gpu"] = clean(str(first.get("gpu_info", ""))) or None
    model, quant = key.split(":")
    result = {"model": model, "quant": quant, "device": device, "backend": backend_of(first, device),
              "threads": first.get("n_threads"), "context_before": depth, "tok_s": {}, "peak_mem_gb": peak}
    for r in rows:
        name = f"pp{r['n_prompt']}" if r["n_prompt"] else f"tg{r['n_gen']}"
        result["tok_s"][name] = [round(x, 2) for x in r["samples_ts"]]
    if not depth:  # a separate short run with the log on, so that logging cannot slow the timed run
        try:
            log = bench(exe, [*base, "-p", "512", "-n", "0", "-r", "1", "-v"])[2]
            result["buffers_mib"] = buffers(log)
            mode = re.search(r"load_mode = (\w+)", log)
            if mode:
                report["settings"]["mmap"] = mode.group(1) == "mmap"
        except (RuntimeError, ValueError):
            pass
    return result


def mean(xs: list) -> float:
    return sum(xs) / len(xs)


def show(report: dict) -> None:
    m = report["machine"]
    say()
    say(f"  {m['cpu']}, {m['ram_gb']} GB memory, {m['os']}" + (f", graphics: {m['gpu']}" if m["gpu"] else ""))
    say(f"  {'Model':<14}{'File':<9}{'Runs on':<11}{'Reads':>10}{'Writes':>10}   (tokens per second; a token is about 3/4 of a word)")
    for r in report["results"]:
        reads = f"{mean(r['tok_s']['pp512']):.0f}" if "pp512" in r["tok_s"] else "-"
        after = "  after a 4,096-token text" if r["context_before"] else ""
        say(f"  {r['model']:<14}{r['quant']:<9}{'graphics' if r['device'] == 'gpu' else 'processor':<11}"
            f"{reads:>10}{mean(r['tok_s']['tg128']):>10.1f}{after}")
    say()


def form_url(report: dict) -> str:
    text = json.dumps(report, separators=(",", ":"))
    q = {"template": "speed-report.yml", "title": "[speed] " + (report["machine"]["gpu"] or report["machine"]["cpu"]),
         "report": text}
    return FORM + "?" + urllib.parse.urlencode(q, safe=",:", quote_via=urllib.parse.quote)


def share(report: dict, path: Path) -> None:
    say("Would you like to add this result to the atlas?")
    say("  - This is everything that would be sent:")
    say()
    say(json.dumps(report, indent=1))
    say()
    say("  - It goes to a public form on GitHub, so you need a free GitHub account, and people can see")
    say("    which account posted it. The atlas's own table does not show account names.")
    say("  - Opening the form passes the report above to GitHub. It is posted only when you press the button there.")
    if not ask("Open the form in your browser?"):
        say(f"Nothing was sent. The report stays on this computer: {path}")
        return
    url = form_url(report)
    if len(url) > MAX_URL:
        url = FORM + "?template=speed-report.yml"
        say(f"This report is too long for a prefilled form. Please paste the contents of {path} into the box.")
    if not webbrowser.open(url):
        say("Could not open a browser. Open this address yourself:")
        say(url)


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--mode", choices=list(MODES), default="standard")
    p.add_argument("--what", action="store_true", help="show what is recorded about this computer, then stop")
    p.add_argument("--cpu-only", action="store_true", help="do not use the graphics chip")
    p.add_argument("--yes", action="store_true", help="do not ask before downloading (sharing is always asked)")
    p.add_argument("--no-share", action="store_true", help="do not offer to share the result")
    p.add_argument("--keep", action="store_true", help="keep the downloaded models for another run")
    p.add_argument("--llama-bench", default="", help="use your own llama-bench, for example one built for CUDA")
    p.add_argument("--out", default="", help="where to save the report (default: atlas-speed-report.json here)")
    a = p.parse_args(argv)
    if sys.version_info < (3, 8):
        raise SystemExit("This test needs Python 3.8 or newer.")

    machine = machine_info()
    if a.what:
        say("The test records this about your computer, plus the speeds it measures:")
        say(json.dumps(machine, indent=1))
        return 0
    ram = machine["ram_gb"] or 0
    keys = [k for k in MODES[a.mode] if MODELS[k]["bytes"] / 1e9 + 1.5 <= 0.75 * ram]
    left_out = [k for k in MODES[a.mode] if k not in keys]
    if not keys:
        raise SystemExit(f"This computer has {ram} GB of memory, too little for the smallest test model.")
    gb = sum(MODELS[k]["bytes"] for k in keys) / 1e9
    cache = Path(os.environ.get("ATLAS_SPEEDTEST_HOME") or
                 (Path(os.environ["LOCALAPPDATA"]) if os.environ.get("LOCALAPPDATA") else Path.home() / ".cache")
                 / "atlas-speedtest")
    say(f"Atlas speed test, {a.mode} mode, on: {machine['cpu']}, {ram} GB memory, {machine['os']}")
    say(f"It downloads {len(keys)} model file(s), {gb:.1f} GB in total, to {cache}")
    say("Models are " + ("kept there afterwards." if a.keep else "deleted after they are timed."))
    if left_out:
        say("Left out because they need more memory: " + ", ".join(left_out))
    if machine["power"] == "battery":
        say("You are on battery power, which can slow the test. Plugging in gives a fairer result.")
    say("Close other heavy programs first. Nothing is sent unless you say so at the end.")
    need = (max(MODELS[k]["bytes"] for k in keys) if not a.keep else gb * 1e9) + 1.5e9
    cache.mkdir(parents=True, exist_ok=True)
    if shutil.disk_usage(cache).free < need:
        raise SystemExit(f"Not enough free disk space: this needs about {need / 1e9:.0f} GB.")
    if not ask("Start?", a.yes):
        return 0

    vulkan = machine["gpu"] or list(Path("/dev/dri").glob("renderD*")) or platform.system() == "Windows"
    want_gpu = not a.cpu_only and bool(vulkan if platform.system() != "Darwin" else machine["gpu"])
    programs = {}
    report = {"schema": SCHEMA, "test_version": TEST_VERSION, "mode": a.mode,
              "date": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d"), "machine": machine,
              "engine": {"llama_cpp_build": None, "commit": "", "own_build": bool(a.llama_bench)},
              "settings": {}, "results": []}
    if want_gpu:
        programs["gpu"] = Path(a.llama_bench) if a.llama_bench else get_llama_bench(cache, True)
        if platform.system() != "Darwin":  # is there a graphics chip that this build can use?
            listed = run([str(programs["gpu"]), "--list-devices"], 120)
            if not re.search(r"^\s*(Vulkan|CUDA|ROCm|HIP|SYCL)\d+:", listed, re.M | re.I):
                say("No usable graphics chip was found, so the test uses the processor.")
                del programs["gpu"]
    if "gpu" not in programs or a.mode == "full":
        programs["cpu"] = Path(a.llama_bench) if a.llama_bench else get_llama_bench(cache, False)
    out = Path(a.out or "atlas-speed-report.json").resolve()
    for key in keys:
        spec = MODELS[key]
        name = key.replace(":", " ")
        gguf = fetch(f"https://huggingface.co/{spec['repo']}/resolve/{spec['revision']}/{spec['file']}",
                     cache / spec["file"], spec["sha256"], f"{name} ({spec['bytes'] / 1e9:.1f} GB)")
        for device, exe in programs.items():
            for depth in ([0, 4096] if a.mode == "full" else [0]):
                say(f"Timing {name} on the {'graphics chip' if device == 'gpu' else 'processor'}"
                    + (" with a long text before it" if depth else ""))
                try:
                    report["results"].append(test_model(exe, gguf, key, device, depth, report))
                    out.write_text(json.dumps(report, indent=1) + "\n")
                except (RuntimeError, ValueError, KeyError, IndexError, subprocess.TimeoutExpired) as e:
                    say(f"  This one did not run and is left out: {e}")
        if not a.keep:
            gguf.unlink()
    if not report["results"]:
        raise SystemExit("No test finished, so there is no result.")
    show(report)
    say(f"Saved: {out}")
    if not a.no_share:
        share(report, out)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        say("\nStopped. Nothing was sent.")
        raise SystemExit(130)
