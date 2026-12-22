"""Small per-task files for the home page, so a visitor never downloads a full task file.

data/atlas/text__chat.json is ~40 MB (1.6 MB compressed); the list and the top-3 cards use a
small part of it. This writes, next to the output of tools/split_atlas.py (which stays as is):

  data/atlas/head.json              index.json without its per-model list
  data/atlas/lite/<task>.json       one row per model, per file picked for a device, and per cell
  data/atlas/lite/<task>.ctx.json   every quantized file of tasks with a context-length filter,
                                    loaded only when the visitor changes that filter

site/lite.js turns the rows back into {records, cells} in the shape of the full files, with
fewer fields. Repeated strings are stored once in "s" and referred to by position. The full
record of one model (sources, raw scores, run command, clauses) comes from its own file.

    python tools/build_lite.py [split directory]      (default site/data/atlas)
"""
import json
import re
import sys
from pathlib import Path

# Same rule as CTX_TASKS in site/app.js.
CTX_TASKS = re.compile(r"^(text\.|vision\.vqa$|vision\.reasoning$|multimodal\.generalist$)")
MODEL_COLS = ["model_id", "role", "area", "sub_area", "family", "base_model", "release_date", "params_total",
              "params_active", "license_tier", "license_id", "license_treatment_note", "gated_access",
              "context_length", "same_as"]
FILE_COLS = ["quant_method", "quant_type", "bits_per_weight", "quant_bits", "disk_gb", "min_mem_gb", "format",
             "variant_repo_id", "variant_file"]
FEAS = ["no", "fits", "tight"]


NO_REASON = ["memory", "format", "low_bit_only"]  # site/lite.js reads the position


class Strings:
    """Every distinct string once; rows hold its position."""

    def __init__(self) -> None:
        self.values: list[str] = []
        self.pos: dict[str, int] = {}

    def add(self, v):
        if not isinstance(v, str):
            return int(v) if isinstance(v, float) and v.is_integer() else v
        if v not in self.pos:
            self.pos[v] = len(self.values)
            self.values.append(v)
        return self.pos[v]


def trim(row: list) -> list:
    while row and row[-1] is None:
        row.pop()
    return row


def measured(values) -> bool:
    return any(v.get("evidence_level") == "MEASURED" for v in (values or {}).values())


def representative(recs: list[dict]) -> dict:
    """The record that stands for the model: same order of preference as modelInfo() in app.js."""
    return (next((r for r in recs if r.get("quant_method") == "none"), None)
            or next((r for r in recs if r.get("quant_method") != "torch_dynamic"), None) or recs[0])


def speed_row(st: Strings, s: dict | None) -> list | None:
    if not s:
        return None
    row = [s["value"], st.add(s["metric"]), st.add(s["evidence_level"]), s.get("std")]
    return row + [s["low"], s["high"]] if s.get("low") is not None else row  # likely range of a PREDICTED speed


def file_row(st: Strings, rec: dict, sub: str) -> list:
    ns = (rec.get("norm_score") or {}).get(sub) or {}
    own_repo = rec.get("variant_repo_id") == rec["model_id"]  # 0 = the model's own repository
    vals = [0 if c == "variant_repo_id" and own_repo else rec.get(c) for c in FILE_COLS]
    cols = [v if v == 0 else st.add(v) for v in vals]
    return trim([rec["id"].split("::", 1)[1], *cols, st.add(ns.get("evidence_level")), ns.get("value")])


def lite(task: dict) -> tuple[dict, dict | None]:
    sub, st = task["sub_area"], Strings()
    st.add(sub)  # position 0 is never a repository, so 0 can mean "own repository"
    by_model: dict[str, list[dict]] = {}
    for r in task["records"]:
        by_model.setdefault(r["model_id"], []).append(r)
    cells_of: dict[str, list[dict]] = {}
    for c in task["cells"]:
        cells_of.setdefault(c["model_id"], []).append(c)
    # Models in the order the page met them in the full file, so equal scores keep the same order.
    by_model = {m: by_model[m] for m in dict.fromkeys([*cells_of, *by_model]) if m in by_model}
    tiers = list(dict.fromkeys(c["compute_tier"] for c in task["cells"]))
    models, ctx_models = [], []
    for mid, recs in by_model.items():
        rep, cells = representative(recs), cells_of.get(mid, [])
        # same_as (tools/build_lineage.py): the listed model this one is a copy of
        head = {**rep, "same_as": (task.get("lineage") or {}).get(mid, {}).get("same_as")}
        # score_variant_id: set only when the score belongs to another file than the one picked.
        picked = {c.get(k) for c in cells for k in ("best_variant_id", "score_variant_id")} - {None}
        files = [rep] + [r for r in recs if r["id"] in picked and r is not rep]
        pos = {r["id"]: i for i, r in enumerate(files)}
        scores = [((r.get("norm_score") or {}).get(sub) or {}).get("value") for r in recs]
        best = max((s for s in scores if s is not None), default=None)
        flags = (1 if any(measured(r.get("speed")) for r in recs) else 0) + (2 if any(measured(r.get("raw_scores")) for r in recs) else 0)
        rows = []
        for c in cells:
            fits = c.get("best_variant_id") and c["feasibility"] in FEAS[1:]
            if not fits:  # no file for this device; -1 - tier marks "memory need unknown", + 100 per NO_REASON step
                t = tiers.index(c["compute_tier"])
                rows.append(-1 - t if c["feasibility"] == "unknown" else t + 100 * NO_REASON.index(c.get("no_reason") or "memory"))
                continue
            rows.append(trim([tiers.index(c["compute_tier"]), FEAS.index(c["feasibility"]), pos[c["best_variant_id"]],
                              st.add(c.get("quant_label")), c.get("norm_score"), speed_row(st, c.get("speed")),
                              st.add(c.get("evidence_level")), pos.get(c.get("score_variant_id"))]))
        models.append([[mid, *(st.add(head.get(k)) for k in MODEL_COLS[1:])], best, flags, [file_row(st, r, sub) for r in files], rows])
    out = {"sub_area": sub, "tiers": tiers, "s": st.values, "models": models}
    if not CTX_TASKS.match(sub):
        return out, None
    cs = Strings()
    cs.add(sub)
    for mid, recs in by_model.items():
        cells = [c for c in cells_of.get(mid, []) if c.get("best_variant_id") and c["feasibility"] != "no"]
        need = list(dict.fromkeys(i for c in cells for i in [c["best_variant_id"], *(c.get("alternatives") or [])]))
        if not need:
            continue
        pos, by_id = {v: i for i, v in enumerate(need)}, {r["id"]: r for r in recs}
        files = [[file_row(cs, by_id[i], sub), by_id[i].get("context_length"),
                  [speed_row(cs, (by_id[i].get("speed") or {}).get(t)) for t in tiers]] for i in need]
        ctx_models.append([mid, files, [[tiers.index(c["compute_tier"]), *(pos[i] for i in c.get("alternatives") or [])] for c in cells]])
    return out, {"sub_area": sub, "tiers": tiers, "s": cs.values, "models": ctx_models}


def main(split_dir: str = "site/data/atlas") -> None:
    src = Path(split_dir)
    out = src / "lite"
    out.mkdir(exist_ok=True)
    index = json.loads((src / "index.json").read_text())
    index.pop("models", None)
    dump = lambda p, d: p.write_text(json.dumps(d, separators=(",", ":"), ensure_ascii=False), encoding="utf-8")
    dump(src / "head.json", index)
    before = after = 0
    for sub in index["sub_areas"].values():
        path = src / sub["file"]
        base, ctx = lite(json.loads(path.read_text()))
        dump(out / sub["file"], base)
        if ctx:
            dump(out / sub["file"].replace(".json", ".ctx.json"), ctx)
        before += path.stat().st_size
        after += (out / sub["file"]).stat().st_size
    print(f"lite files: {before / 1e6:.0f} MB of task files -> {after / 1e6:.1f} MB")


if __name__ == "__main__":
    main(*sys.argv[1:])
