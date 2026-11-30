"""Turn bench/models.yaml + workflow inputs into GitHub Actions matrices (JSON on stdout,
or `key=value` lines appended to $GITHUB_OUTPUT).

Filters: --models (comma ids or "all"), --runners (comma runner keys or "all"),
--tasks (comma of llm,embed,ternary,asr,tts). A commit message containing e.g.
"[bench models=qwen3-0.6b runners=linux-x64 tasks=llm]" can set the same filters on push.
"""
from __future__ import annotations

import argparse
import json
import os
import re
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
    p.add_argument("--tasks", default="llm,embed,ternary,asr,tts")
    p.add_argument("--commit-message", default="")
    a = p.parse_args()
    f = parse_commit_filters(a.commit_message)
    models = f.get("models", a.models or "all")
    runners_sel = f.get("runners", a.runners or "all")
    tasks = set(f.get("tasks", a.tasks or "llm,embed,ternary,asr,tts").split(","))

    cfg = yaml.safe_load(open(HERE / "models.yaml"))
    runners = cfg["runners"]
    want_runner = (lambda r: True) if runners_sel == "all" else (lambda r: r in runners_sel.split(","))
    want_model = (lambda m: True) if models == "all" else (lambda m: m in models.split(","))

    def job(runner: str, **kw) -> dict:
        return {"runner": runner, "runs_on": runners[runner]["runs_on"],
                "machine_id": runners[runner]["machine_id"], **kw}

    llm = [job(r, model=m["id"])
           for m in cfg["llm"] if "llm" in tasks and want_model(m["id"])
           for r in m.get("runners", cfg["defaults"]["runners"]) if want_runner(r)]
    llm += [job(r, model=m["id"]) for m in cfg.get("embed", []) if "embed" in tasks and want_model(m["id"])
            for r in cfg["defaults"]["runners"] if want_runner(r)]
    ternary = [job(r, model=t["id"]) for t in cfg.get("ternary", [])
               if "ternary" in tasks and want_model(t["id"])
               for r in ("linux-x64", "linux-arm64") if want_runner(r)]
    speech = lambda task: [job(r) for r in runners if task in tasks and want_runner(r)]  # noqa: E731
    out = {"llm": llm, "ternary": ternary, "asr": speech("asr"), "tts": speech("tts")}
    lines = [f"{k}={json.dumps({'include': v})}" for k, v in out.items()]
    lines += [f"has_{k}={'true' if v else 'false'}" for k, v in out.items()]
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as fh:
            fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
