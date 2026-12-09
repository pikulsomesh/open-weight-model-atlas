"""Run one retention measurement with llama.cpp's llama-perplexity and write a JSON result.

  eval: accuracy of one GGUF file on one task (HellaSwag, Winogrande or ARC-Challenge),
        with the per-task correctness vector so merge.py can compute paired statistics.
  kld : KL divergence, top-token agreement and PPL ratio of each quant against the
        unquantized reference, on a fixed WikiText-2 slice.

Usage:
  python retention/run_task.py eval --bin DIR --data DIR --repo R --file F --quant Q --task T
         --model-id M --out result.json [--n N]
  python retention/run_task.py kld  --bin DIR --data DIR --repo R --ref-file F --ref-quant Q
         --quants '{"Q4_K_M": "file.gguf"}' --model-id M --out-dir DIR
Parsing relies on the printf formats in llama.cpp tools/perplexity/perplexity.cpp.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
CFG = yaml.safe_load((HERE / "models.yaml").read_text())

HS_LINE = re.compile(r"^(\d+)\t([\d.]+)%\t\[", re.M)                     # hellaswag cumulative
MC_LINE = re.compile(r"^(\d+)\t([\d.]+)$", re.M)                          # multiple choice cumulative
WG_LINE = re.compile(r"^(\d+)\t[\d.]+\t\s*-?[\d.]+\s+-?[\d.]+\s+(\d+)\s+(\d+)$", re.M)  # winogrande
WG_FINAL = re.compile(r"Final Winogrande score\((\d+) tasks\): ([\d.]+) \+/- ([\d.]+)")
MC_FINAL = re.compile(r"Final result: ([\d.]+) \+/- ([\d.]+)")
PPL_FINAL = re.compile(r"Final estimate: PPL = ([\d.]+) \+/- ([\d.]+)")
KLD_PATS = {
    "kld_mean": re.compile(r"Mean\s+KLD:\s+([\d.eE+-]+)\s+±\s+([\d.eE+-]+)"),
    "kld_median": re.compile(r"Median\s+KLD:\s+([\d.eE+-]+)"),
    "kld_p99": re.compile(r"99\.0%\s+KLD:\s+([\d.eE+-]+)"),
    "same_top_p_pct": re.compile(r"Same top p:\s+([\d.]+)\s+±\s+([\d.]+)"),
    "ppl_ratio": re.compile(r"Mean PPL\(Q\)/PPL\(base\)\s+:\s+([\d.]+)\s+±\s+([\d.]+)"),
    "ppl_q": re.compile(r"Mean PPL\(Q\)\s+:\s+([\d.]+)\s+±\s+([\d.]+)"),
    "ppl_base": re.compile(r"Mean PPL\(base\)\s+:\s+([\d.]+)\s+±\s+([\d.]+)"),
}


def cumulative_to_vector(points: list[tuple[int, float]]) -> list[int]:
    """Recover per-task correctness from cumulative accuracy lines (i, pct)."""
    vec, prev = [], 0
    for i, pct in points:
        correct = round(pct / 100.0 * i)
        vec.append(1 if correct > prev else 0)
        prev = correct
    return vec


def parse_eval(task: str, log: str) -> dict:
    if task == "hellaswag":
        pts = [(int(i), float(p)) for i, p in HS_LINE.findall(log)]
        vec = cumulative_to_vector(pts)
    elif task == "winogrande":
        vec = [1 if int(r) == int(ans) else 0 for _, r, ans in WG_LINE.findall(log)]
        fin = WG_FINAL.search(log)
        if fin and int(fin.group(1)) != len(vec):
            vec = []  # format drifted; fall back to the final score only
    else:
        pts = [(int(i), float(p)) for i, p in MC_LINE.findall(log)]
        vec = cumulative_to_vector(pts)
    res: dict = {"n": len(vec), "correct_vector": "".join(map(str, vec))}
    if vec:
        res["acc"] = sum(vec) / len(vec)
    fin = WG_FINAL.search(log) if task == "winogrande" else MC_FINAL.search(log)
    if fin:
        acc = float(fin.groups()[-2]) / 100
        if task == "winogrande":
            res["n"] = res["n"] or int(fin.group(1))
        res.setdefault("acc", acc)
        res["acc_reported"] = acc
    if "acc" not in res:
        raise SystemExit(f"could not parse {task} output; tail:\n{log[-2000:]}")
    return res


def run(cmd: list[str], log_path: Path) -> tuple[str, float]:
    t0 = time.time()
    print("+", " ".join(cmd), flush=True)
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    log_path.write_text(p.stdout)
    if p.returncode != 0:
        print(p.stdout[-3000:], file=sys.stderr)
        raise SystemExit(f"llama-perplexity exited {p.returncode}")
    return p.stdout, time.time() - t0


def download(repo: str, filename: str) -> Path:
    from huggingface_hub import hf_hub_download
    # local_dir (not the HF cache) so unlinking the returned path really frees the disk
    dest = Path(os.environ.get("RUNNER_TEMP", ".")) / "gguf"
    return Path(hf_hub_download(repo, filename, local_dir=dest, token=os.environ.get("HF_TOKEN") or None))


def common_meta(args) -> dict:
    return {"model_id": args.model_id, "variant_repo_id": args.repo,
            "llama_cpp_sha": os.environ.get("LLAMA_SHA", ""),
            "runner": os.environ.get("RUNNER_DESC", os.uname().machine),
            "run_url": os.environ.get("RUN_URL", ""),
            "date": dt.date.today().isoformat(), "threads": os.cpu_count()}


def cmd_eval(args) -> int:
    t = CFG["tasks"][args.task]
    n = args.n or t["n"]
    data = Path(args.data) / t["file"]
    if not data.exists():
        raise SystemExit(f"task data missing: {data}")
    gguf = download(args.dl_repo or args.repo, args.file)
    exe = str(Path(args.bin) / "llama-perplexity")
    ctx = "2048" if args.task == "hellaswag" else "1024"
    cmd = [exe, "-m", str(gguf), "-f", str(data), t["flag"], t["count_flag"], str(n),
           "-c", ctx, "-b", ctx, "-t", str(os.cpu_count()), "-ngl", "0"]
    out = Path(args.out)
    log, secs = run(cmd, out.with_suffix(".log"))
    res = {**common_meta(args), "kind": "eval", "task": args.task, "quant_type": args.quant,
           "variant_file": args.file, "reference": args.reference, "n_requested": n,
           "chance": t["chance"], "seconds": round(secs, 1), "file_bytes": gguf.stat().st_size,
           **parse_eval(args.task, log)}
    out.write_text(json.dumps(res, indent=1))
    print(json.dumps({k: v for k, v in res.items() if k != "correct_vector"}))
    if not args.keep:
        gguf.unlink(missing_ok=True)
    return 0


def parse_kld(log: str) -> dict:
    res = {}
    for k, rx in KLD_PATS.items():
        m = rx.search(log)
        if m:
            res[k] = float(m.group(1))
            if m.lastindex and m.lastindex > 1:
                res[k + "_se"] = float(m.group(2))
    if "kld_mean" not in res:
        raise SystemExit(f"could not parse KLD output; tail:\n{log[-2000:]}")
    return res


def cmd_kld(args) -> int:
    k = CFG["kld"]
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    data = Path(args.data) / k["file"]
    exe = str(Path(args.bin) / "llama-perplexity")
    common = ["-c", str(k["ctx"]), "-b", str(k["ctx"]), "-t", str(os.cpu_count()), "-ngl", "0",
              "--chunks", str(args.chunks or k["chunks"])]
    base_logits = Path(args.work) / "base.kld"
    ref = download(args.ref_repo or args.repo, args.ref_file)
    log, secs = run([exe, "-m", str(ref), "-f", str(data), "--kl-divergence-base", str(base_logits)] + common,
                    out_dir / "reference.log")
    m = PPL_FINAL.search(log)
    (out_dir / "reference.json").write_text(json.dumps({
        **common_meta(args), "kind": "kld_reference", "quant_type": args.ref_quant, "variant_file": args.ref_file,
        "ppl": float(m.group(1)) if m else None, "ppl_se": float(m.group(2)) if m else None,
        "seconds": round(secs, 1)}, indent=1))
    ref.unlink(missing_ok=True)
    failures = 0
    for q, f in json.loads(args.quants).items():
        try:
            g = download(args.repo, f)
            log, secs = run([exe, "-m", str(g), "--kl-divergence-base", str(base_logits), "--kl-divergence"]
                            + common, out_dir / f"{q}.log")
            res = {**common_meta(args), "kind": "kld", "quant_type": q, "variant_file": f,
                   "reference_quant": args.ref_quant, "seconds": round(secs, 1), **parse_kld(log)}
            (out_dir / f"{q}.json").write_text(json.dumps(res, indent=1))
            print(json.dumps(res))
            g.unlink(missing_ok=True)
        except SystemExit as e:  # keep going: one broken quant must not lose the others
            failures += 1
            print(f"KLD {q} failed: {e}", file=sys.stderr)
    base_logits.unlink(missing_ok=True)
    return 1 if failures else 0


def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="mode", required=True)
    for name in ("eval", "kld"):
        s = sub.add_parser(name)
        s.add_argument("--bin", required=True)
        s.add_argument("--data", required=True)
        s.add_argument("--repo", required=True)
        s.add_argument("--model-id", required=True)
    e = sub.choices["eval"]
    e.add_argument("--file", required=True)
    e.add_argument("--dl-repo", default="", help="download from this repo (reference file from another "
                   "publisher's conversion of the same weights); rows keep --repo as variant_repo_id")
    e.add_argument("--quant", required=True)
    e.add_argument("--task", required=True, choices=list(CFG["tasks"]))
    e.add_argument("--reference", type=lambda s: s.lower() == "true", default=False)
    e.add_argument("--n", type=int, default=0)
    e.add_argument("--out", required=True)
    e.add_argument("--keep", action="store_true")
    k = sub.choices["kld"]
    k.add_argument("--ref-file", required=True)
    k.add_argument("--ref-repo", default="", help="repo of the reference file when it differs from --repo")
    k.add_argument("--ref-quant", required=True)
    k.add_argument("--quants", required=True, help="JSON {quant: file}")
    k.add_argument("--out-dir", required=True)
    k.add_argument("--work", default=".")
    k.add_argument("--chunks", type=int, default=0)
    a = ap.parse_args()
    return cmd_eval(a) if a.mode == "eval" else cmd_kld(a)


if __name__ == "__main__":
    raise SystemExit(main())
