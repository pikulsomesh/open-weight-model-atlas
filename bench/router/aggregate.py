"""Combine routing, quality, latency and cross-modal results into report.md + summary.json."""
from __future__ import annotations

import argparse
import json
import math
import random
import re
import statistics
from pathlib import Path

import yaml



def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)


def paired_boot(a: list[int], b: list[int], iters: int = 10000, seed: int = 0) -> tuple[float, float, float]:
    rng = random.Random(seed)
    n = len(a)
    diffs = []
    for _ in range(iters):
        idx = [rng.randrange(n) for _ in range(n)]
        diffs.append(sum(a[i] - b[i] for i in idx) / n)
    diffs.sort()
    return (sum(x - y for x, y in zip(a, b)) / n, diffs[int(0.025 * iters)], diffs[int(0.975 * iters)])


def med(xs):
    xs = [x for x in xs if x is not None]
    return statistics.median(xs) if xs else None


def q(xs, p):
    xs = sorted(x for x in xs if x is not None)
    return xs[min(len(xs) - 1, int(p * len(xs)))] if xs else None


def f(x, d=2):
    return "n/a" if x is None else f"{x:.{d}f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", type=Path, default=Path("bench/router/results"))
    args = ap.parse_args()
    R = args.results
    cat = yaml.safe_load((Path(__file__).resolve().parents[2] / "router" / "catalog.yaml").read_text())
    md, summary = ["# Router pilot results", ""], {}

    # ---- routing
    routing = json.loads((R / "routing.json").read_text()) if (R / "routing.json").exists() else None
    configs = []
    if routing:
        meta = routing.get("meta", {})
        md += ["## Routing accuracy", "", f"Machine: {routing['machine'].get('cpu')} ({routing['machine'].get('cpu_count')} vCPU)", "",
               "*blind*: router sees only the prompt and picks one of 15 sub-areas. *area_known*: modality is given "
               "(as a front end knows from attachments) and the router picks the sub-area inside it.", "",
               "| Router | Mode | Setting | Hand-written (n=63) | GSM8K | HumanEval | Median ms/decision |", "|---|---|---|---|---|---|---|"]
        summary["routing"] = {}
        groups = {}
        for d in routing["decisions"]:
            groups.setdefault((d["backend"], d["mode"], d["setting"]), []).append(d)
        for key, ds in sorted(groups.items()):
            cells = []
            for t in ("prompts", "gsm8k", "humaneval"):
                sub = [d for d in ds if d["task"] == t]
                k, n = sum(d["correct"] for d in sub), len(sub)
                lo, hi = wilson(k, n)
                cells.append(f"{k/n:.2f} ({lo:.2f}–{hi:.2f})" if n else "n/a")
                summary["routing"]["/".join(key) + "/" + t] = {"n": n, "acc": k / n if n else None, "ci": [lo, hi]}
            md.append(f"| {' | '.join(key)} | {' | '.join(cells)} | {f(med(d['latency_ms'] for d in ds), 1)} |")
            configs.append(key)
        loads = {k: v for k, v in meta.items() if k.endswith("load_s")}
        if loads:
            md += ["", "Router load times (s): " + ", ".join(f"{k.removesuffix('_load_s')} {v:.2f}" for k, v in loads.items()) + "."]
        if meta.get("format_probe"):
            md += ["", "Julia-1 prompt-format probe on the hand-written set, blind (best row is used for all Julia-1 rows; "
                   "GSM8K/HumanEval were not used to pick it):", "",
                   "| Option wording | Instruction | Mode | Accuracy |", "|---|---|---|---|"]
            md += [f"| {p['style']} | {p['instruction']} | {p['mode']} | {p['acc']:.3f} |" for p in meta["format_probe"]]
            summary["julia_format"] = meta.get("chosen_format")
        jul = [k for k in configs if k[0] == "julia" and k[2] == "blind"]
        if jul:
            best = max(jul, key=lambda k: sum(d["correct"] for d in groups[k] if d["task"] == "prompts"))
            conf = {}
            for d in groups[best]:
                if d["task"] == "prompts" and not d["correct"]:
                    conf.setdefault(f"{d['label']} → {d['sub_area']}", []).append(d["id"])
            md += ["", f"Misroutes on the hand-written set ({'/'.join(best)}):", ""]
            md += [f"- {k}: {', '.join(v)}" for k, v in sorted(conf.items())]
        md.append("")

    # ---- quality
    qual = {}
    for p in sorted(R.glob("quality_*.json")):
        j = json.loads(p.read_text())
        qual[(j["model"], j["task"])] = j
    if qual:
        md += ["## Task quality per model", "", "| Model | Task | n | Accuracy (95% CI) | Resident GB | Wall min |", "|---|---|---|---|---|---|"]
        summary["quality"] = {}
        for (m, t), j in sorted(qual.items()):
            k = sum(i["correct"] for i in j["items"])
            lo, hi = wilson(k, j["n"])
            md.append(f"| {m} | {t} | {j['n']} | {j['accuracy']:.3f} ({lo:.3f}–{hi:.3f}) | {f(j.get('rss_gb'))} | {j['wall_s']/60:.0f} |")
            summary["quality"][f"{m}/{t}"] = {"n": j["n"], "acc": j["accuracy"], "ci": [lo, hi], "rss_gb": j.get("rss_gb")}
        md.append("")

        # ---- system comparison: routed specialists vs one model for everything
        tasks = sorted({t for _, t in qual})
        correct = {(m, t): {i["id"]: int(i["correct"]) for i in j["items"]} for (m, t), j in qual.items()}
        ids = {t: sorted(set.intersection(*[set(correct[(m, tt)]) for (m, tt) in correct if tt == t])) for t in tasks}
        label_of = {"gsm8k": "text.reasoning", "humaneval": "text.coding"}

        def system(pick):
            out = []
            for t in tasks:
                for i in ids[t]:
                    m = pick(t, i)
                    out.append(correct.get((m, t), {}).get(i, 0) if m else 0)
            return out

        first = lambda sub: (cat["routes"].get(sub) or [None])[0]
        systems = {
            "oracle-routed specialists (1.5B each)": system(lambda t, i: first(label_of[t])),
            "generalist 1.5B (same size)": system(lambda t, i: cat["baselines"]["generalist_small"]),
            "generalist 7B (always loaded)": system(lambda t, i: cat["baselines"]["generalist_large"]),
        }
        omni = cat["baselines"].get("generalist_omni")
        if omni and all((omni, t) in correct for t in tasks):
            systems["any-to-any generalist Omni-7B (always loaded)"] = system(lambda t, i: omni)
        first7 = lambda sub: (cat.get("routes_7b", {}).get(sub) or [None])[0]
        have7 = all((first7(label_of[t]), t) in correct for t in tasks)
        if have7:
            systems["oracle-routed specialists (7B each)"] = system(lambda t, i: first7(label_of[t]))
        for key in configs:
            dec = {d["id"]: d["sub_area"] for d in routing["decisions"]
                   if (d["backend"], d["mode"], d["setting"]) == key}
            systems[f"{'/'.join(key)}-routed specialists"] = system(lambda t, i, dec=dec: first(dec.get(i, "")))
            if have7 and key[0] in ("embed-trained", "julia", "keyword"):
                systems[f"{'/'.join(key)}-routed specialists (7B each)"] = system(lambda t, i, dec=dec: first7(dec.get(i, "")))
        n = len(next(iter(systems.values())))
        md += ["## System comparison on the mixed set (GSM8K + HumanEval items pooled)", "",
               f"n = {n} items. Routed systems use the first model in the sub-area's chain; a prompt routed to a sub-area "
               "with no text model counts as wrong.", "",
               "| System | Accuracy (95% CI) | Δ vs 7B generalist (95% paired bootstrap CI) |", "|---|---|---|"]
        big = systems["generalist 7B (always loaded)"]
        summary["systems"] = {}
        for name, s in systems.items():
            lo, hi = wilson(sum(s), len(s))
            dlt = paired_boot(s, big) if s is not big else (0.0, 0.0, 0.0)
            md.append(f"| {name} | {sum(s)/len(s):.3f} ({lo:.3f}–{hi:.3f}) | {dlt[0]:+.3f} ({dlt[1]:+.3f} to {dlt[2]:+.3f}) |")
            sid = re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")
            summary["systems"][name] = {"id": sid, "acc": sum(s) / len(s), "ci": [lo, hi], "delta_vs_7b": dlt, "n": len(s)}
        md.append("")

    # ---- latency
    lat = json.loads((R / "latency.json").read_text()) if (R / "latency.json").exists() else None
    if lat:
        md += ["## Load and swap latency", "", f"Machine: {lat['machine'].get('cpu')} ({lat['machine'].get('cpu_count')} vCPU, "
               f"{lat['machine'].get('ram_gb')} GB)", "",
               "| Model | GGUF GB | Cold load s (median) | Warm load s | TTFT s (warm) | Decode tok/s | Resident GB |",
               "|---|---|---|---|---|---|---|"]
        summary["latency_models"] = {}
        for k, v in lat["models"].items():
            c = [r for r in v["runs"] if r["cold"]]
            w = [r for r in v["runs"] if not r["cold"]]
            row = {"file_gb": v["file_gb"], "cold_load_s": med(r["load_s"] for r in c), "warm_load_s": med(r["load_s"] for r in w),
                   "ttft_s": med(r["ttft_s"] for r in w), "decode_tok_s": med(r["decode_tok_s"] for r in w),
                   "rss_gb": med(r["rss_gb"] for r in w), "cache_dropped": all(r["cache_dropped"] for r in c)}
            summary["latency_models"][k] = row
            md.append(f"| {k} | {f(row['file_gb'])} | {f(row['cold_load_s'])} | {f(row['warm_load_s'])} | {f(row['ttft_s'])} | "
                      f"{f(row['decode_tok_s'], 1)} | {f(row['rss_gb'])} |")
        if lat.get("julia"):
            md += ["", f"Julia-1 load in a fresh process: cold {f(med(lat['julia']['cold_load_s']))} s, "
                   f"warm {f(med(lat['julia']['warm_load_s']))} s (median of 3)."]
        md += ["", "Mixed 12-request session (interleaved chat / reasoning / coding / summarization, 256 max new tokens):", "",
               "| Strategy | First token from submit, median s (p90) | Full answer, median s (p90) | Max model GB resident |", "|---|---|---|---|"]
        summary["session"] = {}
        for strat in ["big_resident", "ondemand_warm", "ondemand_cold", "lru1"]:
            rs = [r for r in lat["session"] if r["strategy"] == strat]
            if not rs:
                continue
            row = {"first_token_med": med(r["first_token_from_submit_s"] for r in rs), "first_token_p90": q([r["first_token_from_submit_s"] for r in rs], .9),
                   "total_med": med(r["total_s"] for r in rs), "total_p90": q([r["total_s"] for r in rs], .9),
                   "max_rss_gb": max((r["model_rss_gb"] or 0) for r in rs)}
            summary["session"][strat] = row
            md.append(f"| {strat} | {f(row['first_token_med'])} ({f(row['first_token_p90'])}) | {f(row['total_med'])} ({f(row['total_p90'])}) | {f(row['max_rss_gb'])} |")
        md.append("")

    # ---- cross-modal arm
    cm = {}
    for p in sorted(R.glob("crossmodal_*.json")):
        j = json.loads(p.read_text())
        cm.setdefault(j["task"], {})[j["model"]] = j
    if cm:
        md += ["## Cross-modal arm: specialists vs any-to-any generalist", "",
               "ASR = LibriSpeech test-clean, corpus WER (lower is better). DocVQA = validation, ANLS (higher is better). "
               "95% CIs by bootstrap over items (2,000 resamples).", "",
               "| Task | Model | Role | n | Metric (95% CI) | Δ vs generalist (95% paired CI) | Resident GB | Errors |",
               "|---|---|---|---|---|---|---|---|"]
        summary["crossmodal"] = {}
        omni = cat["baselines"].get("generalist_omni")
        rng = random.Random(0)
        for task, models in sorted(cm.items()):
            def stat(j, idx):
                its = j["items"]
                if j["metric"] == "wer":
                    return sum(its[i]["edits"] for i in idx) / max(sum(its[i]["ref_words"] for i in idx), 1)
                return sum(its[i]["score"] for i in idx) / len(idx)
            g = models.get(omni)
            for mname, j in sorted(models.items()):
                n = len(j["items"])
                boots, dboots = [], []
                common = g is not None and len(g["items"]) == n and [a["id"] for a in g["items"]] == [a["id"] for a in j["items"]]
                for _ in range(2000):
                    idx = [rng.randrange(n) for _ in range(n)]
                    boots.append(stat(j, idx))
                    if common and mname != omni:
                        dboots.append(stat(j, idx) - stat(g, idx))
                boots.sort(); dboots.sort()
                ci = (boots[int(.025 * len(boots))], boots[int(.975 * len(boots))])
                d = None
                if dboots:
                    d = (j["value"] - g["value"], dboots[int(.025 * len(dboots))], dboots[int(.975 * len(dboots))])
                role = cat["models"][mname].get("role", "")
                md.append(f"| {task} | {mname} | {role} | {n} | {j['metric']} {j['value']:.3f} ({ci[0]:.3f}–{ci[1]:.3f}) | "
                          f"{'n/a' if d is None else f'{d[0]:+.3f} ({d[1]:+.3f} to {d[2]:+.3f})'} | {f(j.get('rss_gb'))} | {j.get('errors', 0)} |")
                summary["crossmodal"][f"{mname}/{task}"] = {"metric": j["metric"], "value": j["value"], "ci": ci, "n": n,
                                                             "delta_vs_generalist": d, "rss_gb": j.get("rss_gb"), "role": role}
        md.append("")

    (R / "report.md").write_text("\n".join(md))
    (R / "summary.json").write_text(json.dumps(summary, indent=2, default=str))
    print("\n".join(md))


if __name__ == "__main__":
    main()

