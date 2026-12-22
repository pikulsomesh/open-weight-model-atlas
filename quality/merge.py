"""Merge per-job result JSONs into the pipeline's long benchmark format.

  python -m quality.merge <parts_dir> --out-dir data/measured/quality --run-id N [--smoke]

Writes, per task with at least one row:
  <out>/<task>_<date>_run<id>.csv               long-format rows (pipeline atlas_measured source)
  <out>/anchors/<task>_<date>_run<id>.json      non-model anchors (BM25 first stage, human recordings)
  <out>/items/<task>_<date>_run<id>.jsonl.gz    per-item scores (for paired statistics in the paper)
and summary.md (Markdown table + failures) in the current directory. --smoke writes nothing
under out-dir (rows from limited runs must never reach the atlas), only summary.md.
"""
from __future__ import annotations

import argparse
import csv
import gzip
import json
from collections import defaultdict
from pathlib import Path

from quality.common import LONG_COLS, make_row, today


def fmt(v: float, metric: str) -> str:
    return f"{100 * v:.2f}%" if metric.endswith("wer") else f"{v:.4f}" if v < 10 else f"{v:.2f}"


def join_shards(task: str, rid: str, n: int, shards: dict) -> tuple[list[dict], list[dict], str]:
    """Item shards of one slow model (quality/run_tts.py --item-shard k/n) -> the rows one job would give."""
    missing = sorted(set(range(1, n + 1)) - set(shards))
    if missing:
        return [], [], f"incomplete: shard(s) {missing} of {n} have no result yet"
    if next(iter(shards.values())).get("kind") == "stat":
        from quality.shards import join

        parts = [shards[k] for k in range(1, n + 1)]
        kw, per_item, err = join(parts)
        if err:
            return [], [], err
        p0 = parts[0]
        row = make_row(**kw, machine=p0["machine_id"], url=p0["run_url"], measured_by=p0.get("measured_by"))
        return [row | {"_updated": max(p["_updated"] for p in parts)}], per_item, ""
    if task not in ("tts", "clone"):
        return [], [], f"item shards are not supported for task {task}"
    from quality.run_tts import clone_row_args, tts_row_args

    parts = [shards[k] for k in range(1, n + 1)]
    per_item = sorted((x for p in parts for x in p["per_item"]), key=lambda x: x["idx"])
    if len(per_item) != parts[0]["n_total"] or len({x["idx"] for x in per_item}) != len(per_item):
        return [], [], f"shards cover {len(per_item)} items, expected {parts[0]['n_total']}"
    p0 = parts[0]
    extra = dict(p0["extra"])
    extra.update(failed_sentences=sum(p["extra"].get("failed_sentences", 0) for p in parts),
                 synth_wall_s=round(sum(p["extra"].get("synth_wall_s", 0) for p in parts), 1),
                 audio_s=round(sum(p["extra"].get("audio_s", 0) for p in parts), 1),
                 item_shards=n, shard_runs=sorted({p["run_url"] for p in parts}))
    rows = []
    row_args = clone_row_args if task == "clone" else tts_row_args
    for kw in row_args(model_id=p0["model_id"], record_id=rid, per_item=per_item, settings_wer=p0["settings_wer"],
                       settings_mos=p0["settings_mos"], precision=p0["precision"], extra=extra):
        row = make_row(**kw, machine=p0["machine_id"], url=p0["run_url"], measured_by=p0.get("measured_by"))
        rows.append(row | {"_updated": max(p["_updated"] for p in parts)})
    return rows, per_item, ""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("parts")
    ap.add_argument("--out-dir", default="data/measured/quality")
    ap.add_argument("--run-id", default="local")
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--summary", default="summary.md")
    a = ap.parse_args()
    by_task, anchors, items, errors, jobs = defaultdict(list), defaultdict(list), defaultdict(list), [], []
    partials = defaultdict(dict)  # (task, record_id, n_shards, settings) -> {shard: partial}
    for f in sorted(Path(a.parts).rglob("*.json")):
        try:
            d = json.loads(f.read_text())
        except json.JSONDecodeError:
            continue
        if "task" not in d or "rows" not in d:
            continue
        jobs.append(d)
        by_task[d["task"]] += [r | {"_updated": d.get("updated", 0)} for r in d["rows"]]
        for an in d.get("anchors", []):
            anchors[d["task"]].append(an | {"run_url": d.get("run_url")})
        for rid, per in d.get("items", {}).items():
            items[d["task"]].append({"record_id": rid, "model_id": d["model_id"], **per})
        for e in d.get("errors", []):
            errors.append({"task": d["task"], "model_id": d["model_id"], **e})
        for pt in d.get("partials", []):
            key = (d["task"], pt["record_id"], pt["n_shards"], pt.get("settings_wer") or pt["settings"])
            cur = partials[key].get(pt["shard"])
            if cur is None or d.get("updated", 0) >= cur["_updated"]:
                partials[key][pt["shard"]] = pt | {"_updated": d.get("updated", 0)}
    for (task, rid, n, _), shards in sorted(partials.items()):
        rows, its, err = join_shards(task, rid, n, shards)
        if err:
            errors.append({"task": task, "model_id": next(iter(shards.values()))["model_id"],
                           "where": f"{rid}:item-shards", "error": err})
            continue
        by_task[task] += rows
        items[task].append({"record_id": rid, "model_id": rows[0]["source_model"],
                            rows[0]["metric"]: its})
    out = Path(a.out_dir)
    date = today()
    lines = [f"**{sum(len(v) for v in by_task.values())} quality rows** from {len(jobs)} jobs"
             + (" (SMOKE: limited item counts, not committed)" if a.smoke else ""), ""]
    # rows already committed by an earlier merge (e.g. a collect-only run) are not written twice
    seen = set()
    for f in Path(a.out_dir).glob("*.csv"):
        for r in csv.DictReader(open(f)):
            try:
                seen.add((json.loads(r["extra"]).get("record_id"), r["metric"], r["settings"]))
            except (ValueError, KeyError):
                pass
    for task in list(by_task):  # one row per (record, metric, settings): the newest job wins
        best = {}
        for r in by_task[task]:
            ex = json.loads(r["extra"])
            key = (ex.get("record_id"), r["metric"], r["settings"])
            if key not in best or r.get("_updated", 0) >= best[key].get("_updated", 0):
                best[key] = r
        by_task[task] = [r for k, r in best.items() if k not in seen]
    for task in sorted(by_task):
        rows = sorted(by_task[task], key=lambda r: (r["metric"], r["source_model"], r["extra"]))
        if not a.smoke and rows:
            out.mkdir(parents=True, exist_ok=True)
            with open(out / f"{task}_{date}_run{a.run_id}.csv", "w", newline="") as fh:
                w = csv.DictWriter(fh, fieldnames=LONG_COLS)
                w.writeheader()
                w.writerows({k: r.get(k) for k in LONG_COLS} for r in rows)
            if anchors[task]:
                (out / "anchors").mkdir(exist_ok=True)
                seen, uniq = set(), []
                for an in anchors[task]:
                    key = (an.get("name"), an.get("metric"))
                    if key not in seen:
                        seen.add(key)
                        uniq.append(an)
                (out / "anchors" / f"{task}_{date}_run{a.run_id}.json").write_text(json.dumps(uniq, indent=1))
            if items[task]:
                (out / "items").mkdir(exist_ok=True)
                with gzip.open(out / "items" / f"{task}_{date}_run{a.run_id}.jsonl.gz", "wt") as fh:
                    for it in items[task]:
                        fh.write(json.dumps(it) + "\n")
        lines += [f"### {task}", "", "| model | record | metric | value | 95% CI | n |", "|---|---|---|---|---|---|"]
        for r in rows:
            ex = json.loads(r["extra"])
            ci = ex.get("ci95") or []
            ci_s = f"[{fmt(ci[0], r['metric'])}, {fmt(ci[1], r['metric'])}]" if len(ci) == 2 else ""
            lines.append(f"| {r['source_model']} | {ex.get('record_id', '').split('::')[-1]} | {r['metric']} | "
                         f"{fmt(r['value'], r['metric'])} | {ci_s} | {ex.get('n')} |")
        for an in anchors.get(task, [])[:4]:
            lines.append(f"| _anchor: {an.get('name')}_ | | {an.get('metric')} | {fmt(an['value'], an['metric'])} | | |")
        lines.append("")
    if errors:
        lines += ["### Failures", ""]
        for e in errors:
            lines.append(f"- {e['task']} `{e['model_id']}` ({e['where']}): {e['error'][:300]}")
    Path(a.summary).write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
