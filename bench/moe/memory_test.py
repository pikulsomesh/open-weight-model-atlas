#!/usr/bin/env python3
"""Time models whose file is larger than the memory they may use (Linux, llama.cpp, weights read from disk).

Each case runs llama-server inside a systemd scope with a hard memory limit. The limit counts the cached
file pages too, so the kernel must drop and re-read weights exactly as on a machine with that much memory.
Real prompts are used, because random tokens would not exercise the experts as real text does.

Usage: sudo is needed for the memory limit and for dropping the page cache.
  python bench/moe/memory_test.py --server <llama-server> --group small --out out.json
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import re
import shutil
import statistics as st
import subprocess
import sys
import time
import urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import layout  # noqa: E402

# model, memory limits in GiB (None = the whole machine), dense = control without experts
GROUPS = {
    "small": [("LiquidAI/LFM2.5-8B-A1B", [None, 4.5, 3.5, 2.5], False), ("Qwen/Qwen3-8B", [None, 3.5, 2.5], True)],
    "oss": [("openai/gpt-oss-20b", [None, 9, 7], False)],
    "qwen30": [("Qwen/Qwen3-30B-A3B-Instruct-2507", [None, 12, 10], False)],
    "qwen35": [("Qwen/Qwen3.6-35B-A3B", [None, 12], False)],
}
PROMPTS = [
    "Explain in simple words why the sky is blue.",
    "Write a short email asking a landlord to repair a leaking kitchen tap.",
    "Write a Python function that returns the n-th Fibonacci number, then explain how it works.",
    "Summarize the main causes of the First World War in one paragraph.",
    "A shop sells pens at 3 for 2 euros. How much do 12 pens cost? Show the steps.",
]
PORT = 8099


def sh(cmd, **k):
    return subprocess.run(cmd, shell=isinstance(cmd, str), check=False, capture_output=True, text=True, **k)


def disk_read_bytes(dev: str) -> int:
    for line in open("/proc/diskstats"):
        p = line.split()
        if p[2] == dev:
            return int(p[5]) * 512
    raise SystemExit(f"device {dev} not in /proc/diskstats")


def post(path, body, timeout):
    req = urllib.request.Request(f"http://127.0.0.1:{PORT}{path}", json.dumps(body).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def fio(folder: pathlib.Path) -> dict:
    out = {}
    f = folder / "fio.bin"
    for name, args in {"seq_1m": "--rw=read --bs=1M --iodepth=8", "rand_128k": "--rw=randread --bs=128k --iodepth=4"}.items():
        r = sh(f"fio --name={name} --filename={f} --size=6G --direct=1 --ioengine=libaio {args} --runtime=30 --time_based --output-format=json")
        try:
            out[name + "_mb_s"] = round(json.loads(r.stdout)["jobs"][0]["read"]["bw_bytes"] / 1e6)
        except (json.JSONDecodeError, KeyError):
            print("fio failed", r.stderr[-300:])
    f.unlink(missing_ok=True)
    return out


def run_case(server, files, limit, dev, budget_s, n_predict):
    sh("sync; echo 3 | sudo tee /proc/sys/vm/drop_caches")
    props = [] if limit is None else ["-p", f"MemoryMax={int(limit * 2**30)}", "-p", "MemorySwapMax=0"]
    log = open("server.log", "w")
    # --no-repack keeps weights as file pages; repacked copies would need memory for the whole file.
    cmd = ["sudo", "systemd-run", "--scope", "--quiet", "--unit", "moe-case", *props, "--uid", str(os.getuid()), server, "-m", str(files[0]),
           "-c", "4096", "-np", "1", "-t", str(os.cpu_count()), "--no-repack", "--no-warmup", "--port", str(PORT), "--jinja"]
    res = {"mem_limit_gib": limit, "status": "ok", "replies": []}
    t0 = time.time()
    p = subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT)
    try:
        while True:
            if p.poll() is not None:
                return res | {"status": f"server stopped (exit {p.returncode})", "log": open("server.log").read()[-1500:]}
            if time.time() - t0 > 900:
                return res | {"status": "load took over 15 min"}
            try:
                urllib.request.urlopen(f"http://127.0.0.1:{PORT}/health", timeout=5)
                break
            except OSError:
                time.sleep(1)
        res["load_s"] = round(time.time() - t0, 1)
        t1 = time.time()
        for i, prompt in enumerate(PROMPTS):
            if i >= 3 and time.time() - t1 > budget_s:
                res["note"] = f"stopped after {i} of {len(PROMPTS)} prompts (time budget)"
                break
            b0, w0 = disk_read_bytes(dev), time.time()
            try:
                text = post("/apply-template", {"messages": [{"role": "user", "content": prompt}]}, 60)["prompt"]
                r = post("/completion", {"prompt": text, "n_predict": n_predict, "temperature": 0, "ignore_eos": True, "cache_prompt": False}, 1500)
            except (OSError, TimeoutError) as e:
                return res | {"status": f"request failed: {e}", "log": open("server.log").read()[-1500:]}
            t = r["timings"]
            tokens = t["prompt_n"] + t["predicted_n"]
            res["replies"].append({"prompt_n": t["prompt_n"], "prompt_tok_s": round(t["prompt_per_second"], 3), "gen_n": t["predicted_n"],
                                   "gen_tok_s": round(t["predicted_per_second"], 3), "wall_s": round(time.time() - w0, 1),
                                   "disk_mb_per_token": round((disk_read_bytes(dev) - b0) / 1e6 / tokens, 1), "text": r["content"][:160]})
        cg = pathlib.Path("/sys/fs/cgroup/system.slice/moe-case.scope/memory.peak")
        res["mem_peak_gb"] = round(int(cg.read_text()) / 1e9, 2) if cg.exists() else None
        # The first reply starts from a cold cache and is reported apart.
        g = [x["gen_tok_s"] for x in res["replies"][1:]]
        res |= {"first_gen_tok_s": res["replies"][0]["gen_tok_s"], "gen_tok_s": round(st.mean(g), 3), "gen_tok_s_std": round(st.stdev(g), 3) if len(g) > 1 else None,
                "n_repeats": len(g), "prompt_tok_s": round(st.mean(x["prompt_tok_s"] for x in res["replies"][1:]), 3),
                "disk_mb_per_token": round(st.mean(x["disk_mb_per_token"] for x in res["replies"][1:]), 1)}
        return res
    finally:
        sh("sudo systemctl stop moe-case.scope")
        try:
            p.wait(60)
        except subprocess.TimeoutExpired:
            p.kill()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--server", required=True)
    ap.add_argument("--group", choices=GROUPS, required=True)
    ap.add_argument("--work", default="moe_models")
    ap.add_argument("--out", default="moe_memory.json")
    ap.add_argument("--n-predict", type=int, default=64)
    ap.add_argument("--budget-s", type=int, default=900, help="stop adding prompts (after three) once a case has run this long")
    a = ap.parse_args()
    work = pathlib.Path(a.work)
    work.mkdir(exist_ok=True)
    src = sh(["findmnt", "-no", "SOURCE", "-T", str(work)]).stdout.strip()
    dev = os.path.basename(os.path.realpath(src))
    mem = {l.split(":")[0]: int(l.split()[1]) * 1024 for l in open("/proc/meminfo") if l.startswith(("MemTotal", "MemAvailable"))}
    cpu = re.search(r"Model name:\s*(.*)", sh("lscpu").stdout)
    out = {"measured_on": time.strftime("%Y-%m-%d"), "evidence_level": "MEASURED", "run_id": os.environ.get("GITHUB_RUN_ID"), "llama_sha": os.environ.get("LLAMA_SHA"),
           "machine": {"cpu": cpu and cpu.group(1), "cores": os.cpu_count(), "mem_total_gb": round(mem["MemTotal"] / 1e9, 2),
                       "mem_available_gb": round(mem["MemAvailable"] / 1e9, 2), "disk_dev": dev, "disk_free_gb": round(shutil.disk_usage(work).free / 1e9)},
           "context": 4096, "gen_tokens": a.n_predict, "cases": []}
    out["machine"] |= fio(work)
    print(json.dumps(out["machine"]), flush=True)
    from huggingface_hub import hf_hub_download
    for mid, limits, dense in GROUPS[a.group]:
        if dense:
            repo = f"{mid}-GGUF"
            pick = layout.pick_file([s["rfilename"] for s in layout.get_json(f"{layout.HF}/api/models/{repo}")["siblings"]])
            lay = {"repo": repo, "files": pick[1], "quant": pick[0]}
        else:
            lay = layout.layout(mid)
            if lay["status"] != "ok":
                out["cases"].append(lay)
                print(json.dumps(lay), flush=True)
                continue
        files = [pathlib.Path(hf_hub_download(lay["repo"], f, revision=lay.get("revision"), local_dir=work)).resolve() for f in lay["files"]]
        size = sum(f.stat().st_size for f in files)
        for lim in limits:
            r = {"model_id": mid, "dense": dense, "repo": lay["repo"], "file": lay["files"][0], "quant": lay["quant"], "file_gb": round(size / 1e9, 2),
                 "expert_gb": round(lay["expert_bytes"] / 1e9, 2) if not dense else 0} | run_case(os.path.abspath(a.server), files, lim, dev, a.budget_s, a.n_predict)
            out["cases"].append(r)
            print("CASE " + json.dumps(r), flush=True)
            json.dump(out, open(a.out, "w"), indent=1)
        for f in files:
            f.unlink()
    json.dump(out, open(a.out, "w"), indent=1)
    if not any(c.get("gen_tok_s") for c in out["cases"]):
        sys.exit("no case produced a speed")


if __name__ == "__main__":
    main()
