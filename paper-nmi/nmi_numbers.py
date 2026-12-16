"""Numbers of the NMI paper that the data-paper build does not already produce.

Reads only files committed in the repository:
  bench/hotswap/results/run48169792433/summary.json, plans_mnms.json   (hot-swap router benchmark)
  bench/hotswap/results/sim_measured.json                               (trace simulation from measured swap costs)
  router/hotswap/kit.yaml, config/pipeline.yaml                         (router reserve; the Atlas's own CPU reserve)
Writes paper-nmi/generated/numbers_nmi.tex with \\AtlasSet{nmi.*} lines. No number is typed into the text.

Usage: python3 paper-nmi/nmi_numbers.py
"""
import json
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
RUN = ROOT / "bench/hotswap/results/run48169792433"
vals = {}


def put(k, v, fmt="{}"):
    vals[k] = fmt.format(v)


S = json.loads((RUN / "summary.json").read_text())["configs"]
PK = "cost+warm / mem=packet / plan=rules"
CONF = {"none": "cost+warm / mem=none / plan=rules", "last": "cost+warm / mem=last / plan=rules",
        "full": "cost+warm / mem=full / plan=rules", "packet": PK}
for name, key in CONF.items():
    c = S[key]
    p = c["probe_acc"]
    put(f"nmi.hs.probe.{name}", p["mean"], "{:.2f}")
    put(f"nmi.hs.probe.{name}.lo", p["ci95"][0], "{:.2f}")
    put(f"nmi.hs.probe.{name}.hi", p["ci95"][1], "{:.2f}")
    put(f"nmi.hs.errors.{name}", c["errors"])
    for chk in ("breed_ok", "style_ok", "code_ok", "video_ok"):
        if chk in c["checks"]:
            m = c["checks"][chk]
            short = chk.replace("_ok", "")
            put(f"nmi.hs.{short}.{name}", round(m["mean"] * m["n"]))
            put(f"nmi.hs.{short}.{name}.n", m["n"])
            put(f"nmi.hs.{short}.{name}.pct", 100 * m["mean"], "{:.0f}")
put("nmi.hs.probe.n", S[PK]["probe_acc"]["n"])
put("nmi.hs.sessions", S[PK]["n_sessions"])
put("nmi.hs.turns", S[PK]["n_turns"])
# recall against the number of model loads between the planted fact and the probe
sw = S[PK]["probe_by_swaps"]
hi = max(sw, key=int)
put("nmi.hs.swaps.max", hi)
put("nmi.hs.swaps.max.acc", sw[hi]["mean"], "{:.2f}")
put("nmi.hs.swaps.max.n", sw[hi]["n"])
# task quality inside sessions
ck = S[PK]["checks"]
put("nmi.hs.asr.wer", 100 * ck["asr_wer"]["mean"], "{:.1f}")
put("nmi.hs.asr.n", ck["asr_wer"]["n"])
put("nmi.hs.tts.wer", 100 * ck["tts_wer"]["mean"], "{:.1f}")
put("nmi.hs.tts.n", ck["tts_wer"]["n"])
put("nmi.hs.anls", ck["anls"]["mean"], "{:.2f}")
put("nmi.hs.anls.n", ck["anls"]["n"])
# weakest template (document question answering)
bt = S[PK]["by_template"]
worst = min(bt, key=lambda t: bt[t]["probe_acc"]["mean"])
put("nmi.hs.template.worst", worst)
put("nmi.hs.template.worst.acc", bt[worst]["probe_acc"]["mean"], "{:.2f}")
put("nmi.hs.template.worst.n", bt[worst]["probe_acc"]["n"])
# memory: peak resident set over every configuration
put("nmi.hs.rss.max", max(c["memory"]["peak_rss_max_gb"] for c in S.values()), "{:.1f}")
put("nmi.hs.rss.median", S[PK]["memory"]["peak_rss_median_gb"], "{:.1f}")
# memory at the VM limit: summed RSS of the process tree (double-counts shared pages), least available memory,
# and the Atlas's own fit rule for a 16 GB CPU machine (RAM minus an OS reserve)
put("nmi.hs.rss.peak", max(c["memory"]["peak_rss_max_gb"] for c in S.values()), "{:.2f}")
put("nmi.hs.avail.min", min(c["memory"]["available_min_gb"] for c in S.values()), "{:.1f}")
KIT = yaml.safe_load((ROOT / "router/hotswap/kit.yaml").read_text())
PIPE = yaml.safe_load((ROOT / "config/pipeline.yaml").read_text())
SIM = json.loads((ROOT / "bench/hotswap/results/sim_measured.json").read_text())
budget = KIT["budget_gb"]
atlas_res = PIPE["fit_fallback"]["by_class"]["cpu"]["reserve_gb"]
r16 = next(r for r in SIM["rows"] if r["budget_gb"] == budget)
resident = budget - KIT["reserve_gb"] - r16["usable_gb"]          # planner + embedder, as the simulator counts it
PROF = json.loads((RUN / "profile.json").read_text())["models"]
put("nmi.hs.kit.reserve", KIT["reserve_gb"], "{:.1f}")
put("nmi.hs.atlas.reserve", atlas_res, "{:.0f}")
put("nmi.hs.atlas.usable", budget - atlas_res, "{:.0f}")
put("nmi.hs.atlas.spec", budget - atlas_res - resident, "{:.1f}")   # room left for a specialist under the Atlas rule
put("nmi.hs.resident.gb", resident, "{:.1f}")
put("nmi.hs.ltxte.gb", PROF["ltx_te"]["mem_gb"], "{:.1f}")
# effective cold load = raw process start + the extra first-request time of memory-mapped weights (what the
# simulator charges); warm = files in the page cache
kit_models = [k for k in PROF]
put("nmi.hs.cold.min", min(PROF[k]["load_cold_s"] for k in kit_models), "{:.0f}")
put("nmi.hs.cold.max", max(PROF[k]["load_cold_s"] for k in kit_models), "{:.0f}")
put("nmi.hs.warm.min", min(PROF[k]["load_warm_s"] for k in kit_models), "{:.1f}")
put("nmi.hs.warm.max", max(PROF[k]["load_warm_s"] for k in kit_models), "{:.1f}")
# measured loads per residency configuration (packet hand-over, rule planner)
for name, key in (("cold", "cold+none"), ("lru1", "lru1+none"), ("cost", "cost+none"), ("warm", "cost+warm"),
                  ("preload", "cost+preload")):
    put(f"nmi.hs.loads.{name}", S[f"{key} / mem=packet / plan=rules"]["latency"]["n_loads"])
# simulated loads at 16 GB, each eviction policy without and with preloading the next model
s16 = {(r["policy"], r["prefetch"]): r for r in SIM["rows"] if r["budget_gb"] == budget}
PRE = ("lru1", "lru", "cost", "belady")
for pol in ("cold",) + PRE:
    put(f"nmi.hs.sim.{pol}.none", s16[(pol, "none")]["n_loads"])
for pol in PRE:
    put(f"nmi.hs.sim.{pol}.pre", s16[(pol, "preload")]["n_loads"])
nop = [s16[(p, "none")]["n_loads"] for p in PRE]
pre = [s16[(p, "preload")]["n_loads"] for p in PRE]
put("nmi.hs.sim.none.min", min(nop))
put("nmi.hs.sim.none.max", max(nop))
put("nmi.hs.sim.pre.min", min(pre))
put("nmi.hs.sim.pre.max", max(pre))
pt = [s16[(p, "preload")]["total_s"] for p in PRE]
put("nmi.hs.sim.pre.time.spread", 100 * (max(pt) / min(pt) - 1), "{:.0f}")
# simulated vs measured loads, the configurations that ran on both
pairs = [(s16[(p, f)]["n_loads"], S[f"{p}+{f} / mem=packet / plan=rules"]["latency"]["n_loads"])
         for p, f in (("cold", "none"), ("lru1", "none"), ("cost", "none"), ("cost", "warm"), ("cost", "preload"))]
put("nmi.hs.sim.err.max", 100 * max(abs(a - b) / b for a, b in pairs), "{:.0f}")
# style recognized across the packet runs that differ only in residency policy (same hand-over, same planner)
PKR = [v for k, v in S.items() if k.endswith("/ mem=packet / plan=rules")]
st_ = [v["checks"]["style_ok"]["mean"] for v in PKR]
put("nmi.hs.style.packet.min", 100 * min(st_), "{:.0f}")
put("nmi.hs.style.packet.max", 100 * max(st_), "{:.0f}")
put("nmi.hs.packet.runs", len(PKR))
put("nmi.hs.templates", len({json.loads(x)["template"] for x in (RUN / "sessions.jsonl").read_text().splitlines() if x.strip()}))
# LLM planner end to end on the session benchmark
L = S["cost+warm / mem=packet / plan=llm"]
put("nmi.hs.llm.route", 100 * L["route_exact"]["mean"], "{:.0f}")
put("nmi.hs.llm.probe", L["probe_acc"]["mean"], "{:.2f}")
put("nmi.hs.machines", len(json.loads((RUN / "summary.json").read_text())["machines"]))

M = json.loads((RUN / "plans_mnms.json").read_text())
put("nmi.mnms.n", M["n"])
for name, p in M["planners"].items():
    put(f"nmi.mnms.{name}.exact", 100 * p["exact_seq"], "{:.1f}")
    put(f"nmi.mnms.{name}.exact.lo", 100 * p["exact_seq_ci95"][0], "{:.0f}")
    put(f"nmi.mnms.{name}.exact.hi", 100 * p["exact_seq_ci95"][1], "{:.0f}")
    put(f"nmi.mnms.{name}.f1", p["tool_f1"], "{:.2f}")
    if p.get("median_ms") is not None:
        put(f"nmi.mnms.{name}.s", p["median_ms"] / 1000, "{:.0f}" if p["median_ms"] >= 1000 else "{:.3f}")

out = HERE / "generated"
out.mkdir(exist_ok=True)
(out / "numbers_nmi.tex").write_text(
    "% Generated by paper-nmi/nmi_numbers.py. Do not edit.\n"
    + "\n".join(f"\\AtlasSet{{{k}}}{{{v}}}" for k, v in sorted(vals.items())) + "\n")
print(f"{len(vals)} keys -> {out / 'numbers_nmi.tex'}")
