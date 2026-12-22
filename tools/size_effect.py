#!/usr/bin/env python3
"""How strongly does each public benchmark reward model size?

Each panel scores the same open models on several benchmarks under one harness, so differences between benchmarks are
not differences between model sets:

  vlm        OpenVLM leaderboard file (VLMEvalKit)
  text       Open LLM Leaderboard v2, unflagged rows from official providers
  embeddings MTEB English v2 tasks, sizes and release dates from an atlas snapshot

For each benchmark: standardized slope (SD of score per tenfold parameters, date held fixed) and the best score at or
below 10B parameters as a percentage of the best above it. Benchmark groups are fixed in GROUPS, written before the
per-benchmark results were seen. Only derived statistics are printed; --save also writes the per-model scores of
each panel, before the coverage filter, as CSV.

Usage: size_effect.py --atlas snapshots/2026-12.2/atlas-2026-12.2.json [--save DIR]
"""
import argparse
import io
import json
import re
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import requests
import yaml

HF = "https://huggingface.co"
LARGE_B = 10.0
MIN_COVERAGE = 0.8
N_BOOT = 2000

GROUPS = {
    "read": ["OCRBench", "TextVQA_VAL", "DocVQA_VAL", "InfoVQA_VAL", "OCRVQA_TESTCORE", "ChartQA_TEST", "COCO_VAL",
             "POPE", "RealWorldQA"],
    "reason": ["MMMU_VAL", "MathVista", "MathVision", "MathVerse", "LogicVista", "WeMath", "DynaMath",
               "BBH", "MATH", "GPQA", "MUSR"],
}
# Everything else is reported as "mixed" and enters no group comparison.


def get(url):
    for attempt in range(4):
        try:
            r = requests.get(url, timeout=300)
            r.raise_for_status()
            return r.content
        except requests.RequestException as e:
            print(f"retry {attempt + 1} {url}: {e}", file=sys.stderr)
            time.sleep(5 * 2 ** attempt)
    raise SystemExit(f"could not fetch {url}")


def group_of(name):
    return next((g for g, names in GROUPS.items() if name in names), "mixed")


def billions(text):
    m = re.search(r"([\d.]+)\s*([BM])", str(text or ""), re.I)
    return float(m.group(1)) * (1.0 if m.group(2).upper() == "B" else 1e-3) if m else np.nan


def number(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return np.nan


def vlm_panel(url):
    rows = {}
    for name, res in json.loads(get(url))["results"].items():
        meta = res.get("META", {})
        if str(meta.get("OpenSource", "")).lower() != "yes":
            continue
        row = {"size": billions(meta.get("Parameters")),
               "date": pd.to_datetime(str(meta.get("Time")), format="%Y/%m/%d", errors="coerce")}
        for bench, val in res.items():
            if isinstance(val, dict) and bench != "META":
                row[bench] = number(val.get("Final Score", val.get("Overall")))
        rows[name] = row
    return pd.DataFrame.from_dict(rows, orient="index")


def text_panel():
    df = pd.read_parquet(io.BytesIO(get(
        f"{HF}/api/datasets/open-llm-leaderboard/contents/parquet/default/train/0.parquet")))
    df = df[~df["Flagged"].fillna(False).astype(bool) & df["Official Providers"].fillna(False).astype(bool)]
    df = df.drop_duplicates("fullname").set_index("fullname")
    out = pd.DataFrame({"size": df["#Params (B)"].where(df["#Params (B)"] > 0),
                        "date": pd.to_datetime(df["Upload To Hub Date"], errors="coerce")})
    for column, bench in {"IFEval Raw": "IFEval", "BBH Raw": "BBH", "MATH Lvl 5 Raw": "MATH", "GPQA Raw": "GPQA",
                          "MUSR Raw": "MUSR", "MMLU-PRO Raw": "MMLU-Pro"}.items():
        out[bench] = df[column]
    return out


def embedding_panel(atlas):
    src = next(s for s in yaml.safe_load(Path("config/sources.yaml").read_text())["sources"]
               if s.get("id") == "mteb_results")
    tasks = {t for t, _ in src["pinned_tasks"]}
    sizes = {r["model_id"]: (r["params_total"] / 1e9, r["release_date"]) for r in atlas["records"]
             if r["params_total"] and r["release_date"] and r["evidence"].get("params_total") == "PUBLISHED"}
    listing = json.loads(get(f"{HF}/api/datasets/mteb/results/tree/main/data"))
    frames = []
    for e in listing:
        if e["path"].endswith(".parquet") and "/train-" in e["path"]:
            df = pd.read_parquet(io.BytesIO(get(f"{HF}/datasets/mteb/results/resolve/main/{e['path']}")),
                                 columns=["model_name", "task_name", "split", "score"])
            frames.append(df[df["task_name"].isin(tasks) & (df["split"] == "test") & df["model_name"].isin(sizes)])
    wide = pd.concat(frames).pivot_table(index="model_name", columns="task_name", values="score", aggfunc="mean")
    wide.insert(0, "size", [sizes[m][0] for m in wide.index])
    wide.insert(1, "date", pd.to_datetime([sizes[m][1] for m in wide.index]))
    return wide


def slopes(y, design):
    sd = y.std(axis=0)
    sd[sd == 0] = np.nan
    return np.linalg.pinv(design)[1] @ ((y - y.mean(axis=0)) / sd)


def report(name, df):
    df = df[df["size"].gt(0) & df["date"].notna()]
    scores = df.drop(columns=["size", "date"])
    counts = scores.notna().sum()
    if counts.empty or counts.max() < 30:
        print(f"## {name}: too few models")
        return
    keep = counts[counts >= MIN_COVERAGE * counts.max()].index
    df = df[scores[keep].notna().all(axis=1)]
    y = df[keep].to_numpy(float)
    size = df["size"].to_numpy(float)
    years = (df["date"] - df["date"].min()).dt.days.to_numpy() / 365.25
    design = np.column_stack([np.ones(len(df)), np.log10(size), years - years.mean()])
    main = slopes(y, design)
    rng = np.random.default_rng(0)
    boot = []
    for _ in range(N_BOOT):
        i = rng.integers(0, len(df), len(df))
        boot.append(slopes(y[i], design[i]))
    boot = np.array(boot)
    big = size > LARGE_B
    print(f"## {name}: {len(df)} models ({big.sum()} above 10B), {len(keep)} benchmarks; "
          f"left out for coverage: {sorted(set(scores.columns) - set(keep))}")
    print("benchmark\tgroup\tslope\tci_low\tci_high\tbest_le10B_pct_of_gt10B")
    for j in np.argsort(main):
        lo, hi = np.nanpercentile(boot[:, j], [2.5, 97.5])
        ratio = 100 * y[~big, j].max() / y[big, j].max() if big.any() else np.nan
        print(f"{keep[j]}\t{group_of(keep[j])}\t{main[j]:.2f}\t{lo:.2f}\t{hi:.2f}\t{ratio:.1f}")
    member = {g: [j for j, b in enumerate(keep) if group_of(b) == g] for g in GROUPS}
    if all(member.values()):
        diff = np.nanmean(boot[:, member["reason"]], axis=1) - np.nanmean(boot[:, member["read"]], axis=1)
        value = main[member["reason"]].mean() - main[member["read"]].mean()
        lo, hi = np.percentile(diff, [2.5, 97.5])
        print(f"reason minus read, mean slope: {value:.2f} [{lo:.2f}, {hi:.2f}]")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--atlas", required=True)
    ap.add_argument("--save", type=Path, help="folder for the per-model score tables, before any filtering")
    args = ap.parse_args()
    atlas = json.loads(Path(args.atlas).read_text())
    openvlm = next(s for s in yaml.safe_load(Path("config/sources.yaml").read_text())["sources"]
                   if s.get("id") == "openvlm")
    for name, load in [("vlm", lambda: vlm_panel(openvlm["data_url"])), ("text", text_panel),
                       ("embeddings", lambda: embedding_panel(atlas))]:
        df = load()
        if args.save:
            args.save.mkdir(parents=True, exist_ok=True)
            df.to_csv(args.save / f"{name}.csv", index_label="model", float_format="%.6g")
        report(name, df)


if __name__ == "__main__":
    main()
