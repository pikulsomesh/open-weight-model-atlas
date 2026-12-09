"""Turn bench/models.yaml + workflow inputs into GitHub Actions matrices (JSON on stdout,
or `key=value` lines appended to $GITHUB_OUTPUT).

Filters: --models (comma ids or "all"), --runners (comma runner keys or "all"),
--tasks (comma of llm,embed,rerank,ternary,asr,tts,vision,vlm,image). A commit message containing e.g.
"[bench models=qwen3-0.6b runners=linux-x64 tasks=llm]" can set the same filters on push.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent


def parse_commit_filters(msg: str) -> dict:
    m = re.search(r"\[bench([^\]]*)\]", msg or "")
    return dict(kv.split("=", 1) for kv in m.group(1).split() if "=" in kv) if m else {}


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--models", default="all")
    p.add_argument("--runners", default="all")
    p.add_argument("--tasks", default="llm,embed,rerank,ternary,asr,tts,vision,vlm,image")
    p.add_argument("--commit-message", default="")
    p.add_argument("--catalog", default="", help="bench/catalog.json path; adds the catalog sweep")
    p.add_argument("--extra-top", type=int, default=5, help="top-N per sub-area also on arm64/macOS")
    a = p.parse_args()
    f = parse_commit_filters(a.commit_message)
    models = f.get("models", a.models or "all")
    runners_sel = f.get("runners", a.runners or "all")
    tasks = set(f.get("tasks", a.tasks or "llm,embed,rerank,ternary,asr,tts,vision,vlm,image").split(","))
    catalog = f.get("catalog", a.catalog)

    cfg = yaml.safe_load(open(HERE / "models.yaml"))
    runners = cfg["runners"]
    want_runner = (lambda r: True) if runners_sel == "all" else (lambda r: r in runners_sel.split(","))
    want_model = (lambda m: True) if models == "all" else (lambda m: m in models.split(","))

    def job(runner: str, **kw) -> dict:
        return {"runner": runner, "runs_on": runners[runner]["runs_on"],
                "machine_id": runners[runner]["machine_id"], **kw}

    # replicas=N repeats each llm job on N fresh runners: GitHub's x64 pool mixes CPU SKUs, so this
    # samples the between-host spread that the 3 in-job repeats cannot see. quants= narrows the ladder.
    reps, quants = int(f.get("replicas", 1)), f.get("quants", "")
    llm = [job(r, model=m["id"], rep=str(k), quants=quants)
           for m in cfg["llm"] if "llm" in tasks and want_model(m["id"])
           for r in m.get("runners", cfg["defaults"]["runners"]) if want_runner(r)
           for k in range(reps)]
    for t in ("embed", "rerank"):
        llm += [job(r, model=m["id"], rep="0", quants="") for m in cfg.get(t, []) if t in tasks and want_model(m["id"])
                for r in cfg["defaults"]["runners"] if want_runner(r)]
    # vision (one job per runner), vlm and image (one job per model x runner) share one job type
    modal = [job(r, task="vision", model="all") for r in runners if "vision" in tasks and want_runner(r)]
    for t in ("vlm", "image"):
        modal += [job(r, task=t, model=m["id"]) for m in cfg.get(t, []) if t in tasks and want_model(m["id"])
                  for r in m.get("runners", cfg["defaults"]["runners"]) if want_runner(r)]
    ternary = [job(r, model=t["id"]) for t in cfg.get("ternary", [])
               if "ternary" in tasks and want_model(t["id"])
               for r in ("linux-x64", "linux-arm64") if want_runner(r)]
    speech = lambda task: [job(r) for r in runners if task in tasks and want_runner(r)]  # noqa: E731
    # ASR is split per backend and model group so each job stays well under the time limit.
    groups = {"small": "whisper-tiny.en,whisper-base.en,whisper-small.en",
              "large": "whisper-large-v3-turbo,distil-large-v3"}
    asr = [job(r, backend=b, group=g, models=ms) for r in runners if "asr" in tasks and want_runner(r)
           for b in f.get("asr_backends", "whisper_cpp,faster_whisper").split(",") for g, ms in groups.items()]
    out = {"llm": llm, "ternary": ternary, "asr": asr, "tts": speech("tts"), "modal": modal}
    for i in range(4):
        out[f"cat{i}"] = []
    if catalog and "catalog" in tasks and Path(catalog).exists():
        from catalog_matrix import build, load

        # queue=1 (or queue=<path>) keeps only the models in the coverage audit's gap queue
        qpath = f.get("queue", "")
        qpath = str(HERE / "queue" / "speed_gaps.txt") if qpath == "1" else qpath
        only = {l.strip() for l in open(qpath) if l.strip()} if qpath else None

        chunks, unsupported = build(load(catalog), runners, want_runner, int(f.get("extra_top", a.extra_top)),
                                    max_params=float(f.get("max_b", 10)) * 1e9,
                                    min_params=float(f.get("min_b", 0)) * 1e9,
                                    areas=f.get("areas", ""), offset=int(f.get("offset", 0)),
                                    breadth=f.get("breadth", "") == "1", batch=int(f.get("batch", 1)), only=only)
        if f.get("split_variants", "") == "1":
            # one job per PyTorch variant (FP32, INT8-DYNAMIC) for single-model hf jobs: large ASR models
            # ran 3 timed passes of a 600 s clip + 200 WER utterances per variant and overran 5 h with both
            vs = ["FP32", "INT8-DYNAMIC"]
            chunks = [[j | {"variants": v} for j in c for v in (vs if j["backend"] == "hf" and not j.get("items") else [""])]
                      for c in chunks]
        if f.get("hf_variants", ""):
            # e.g. hf_variants=W4-RTN: every PyTorch job (batched ones too) runs only these variants
            chunks = [[j | {"variants": f["hf_variants"]} if j["backend"] == "hf" else j for j in c] for c in chunks]
            chunks = [c for c in ([j for j in c if j["backend"] == "hf"] for c in chunks) if c]
        skip = os.environ.get("SKIP_JOBS_FILE", "")
        if skip and Path(skip).exists():  # jobs that already succeeded in the run named by skip_run=
            done = {l.strip() for l in open(skip) if l.strip()}
            flat = [j for c in chunks for j in c if f"{j['task']} {j['model_id']} ({j['runner']})" not in done]
            print(f"skip_run: {sum(map(len, chunks)) - len(flat)} catalog jobs already done", file=sys.stderr)
            size = min(256, max(1, -(-len(flat) // 4)))  # spread over 4 chunks, as catalog_matrix does
            chunks = [flat[i:i + size] for i in range(0, len(flat), size)]
        for i, c in enumerate(chunks[:4]):
            out[f"cat{i}"] = c
        print(f"catalog: {sum(map(len, chunks))} jobs in {len(chunks)} chunk(s); {len(unsupported)} models unsupported",
              file=sys.stderr)
        for u in unsupported:
            print("  unsupported:", *u, file=sys.stderr)
        if len(chunks) > 4:
            print(f"::warning::catalog needs {len(chunks)} chunks; only the first 4 run", file=sys.stderr)
    lines = [f"{k}={json.dumps({'include': v})}" for k, v in out.items()]
    lines += [f"has_{k}={'true' if v else 'false'}" for k, v in out.items()]
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as fh:
            fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
