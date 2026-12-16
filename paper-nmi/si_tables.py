"""Supplementary Information tables, figures and numbers of the NMI paper.

Inputs
  bench/hotswap/results/run48169792433/{summary,profile,plans_mnms}.json, sessions.jsonl, scores.jsonl  (router runs)
  bench/hotswap/results/sim_measured.json                                                          (trace simulation)
  router/hotswap/kit.yaml                                                                          (the default kit)
  paper-dmlr/generated/{nmi_reach_grid,nmi_tenure}.json, numbers.tex   (written by paper-dmlr/build_generated.sh)
Outputs (paper-nmi/generated/)
  numbers_si.tex (si.* keys), si_*.tex tables, fig_si_router.pdf, fig_si_tenure.pdf

Usage: python3 paper-nmi/si_tables.py
"""
import json
import math
import re
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
GEN = ROOT / "paper-dmlr" / "generated"
OUT = HERE / "generated"
OUT.mkdir(exist_ok=True)
RUN = ROOT / "bench/hotswap/results/run48169792433"
sys.path.insert(0, str(ROOT / "paper"))
import style as st  # noqa: E402

st.apply()
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

NUM = {}


def put(k, v, fmt="{}"):
    NUM[k] = fmt.format(v) if not isinstance(v, str) else v


def tex(s):
    return str(s).replace("&", r"\&").replace("_", r"\_").replace("%", r"\%").replace("#", r"\#")


def wilson(k, n, z=1.96):
    if n == 0:
        return (float("nan"),) * 2
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


def table(name, cols, header, rows, note=None):
    body = [r"\begin{tabular}{@{}" + cols + "@{}}", r"\toprule", header + r" \\", r"\midrule"]
    for r in rows:
        body.append(r if r.startswith("\\") else r + r" \\")
    body += [r"\bottomrule", r"\end{tabular}"]
    (OUT / f"{name}.tex").write_text("\n".join(body) + "\n")


# ---------------------------------------------------------------------------------------------------------------
# Router: kit, templates, configurations, checks, probes, simulation, planners
# ---------------------------------------------------------------------------------------------------------------
summary = json.loads((RUN / "summary.json").read_text())
CFG = summary["configs"]
prof = json.loads((RUN / "profile.json").read_text())
kit = yaml.safe_load((ROOT / "router/hotswap/kit.yaml").read_text())
sessions = [json.loads(x) for x in (RUN / "sessions.jsonl").read_text().splitlines() if x.strip()]
scores = [json.loads(x) for x in (RUN / "scores.jsonl").read_text().splitlines() if x.strip()]
mnms = json.loads((RUN / "plans_mnms.json").read_text())
sim = json.loads((ROOT / "bench/hotswap/results/sim_measured.json").read_text())

ROUTE = {"text.chat": "chat", "text.summarization": "summarization", "text.reasoning": "reasoning",
         "text.coding": "coding", "vision.vqa": "visual QA", "vision.ocr_document": "document QA",
         "vision.caption": "captioning", "speech.asr": "speech recognition", "speech.tts": "text-to-speech",
         "imagegen.t2i": "text-to-image", "video.i2v": "image-to-video", "video.t2v": "text-to-video"}
LIC = {"apache-2.0": "Apache-2.0", "sai-nc-community": "SAI NC Community", "ltxv-open-weights": "LTXV Open Weights",
       "UNVERIFIED": "not verified"}
ORDER = ["qwen25_1p5b_planner", "qwen3_4b", "qwen25_coder_7b", "internvl3_2b", "qwen3_asr_0p6b", "kokoro_82m",
         "sd_turbo", "ltx_te", "ltx_dit"]
rows = []
for k in ORDER:
    m = kit["models"][k]
    p = prof["models"][k]
    routes = ", ".join(ROUTE.get(r, r) for r in m.get("routes") or [])
    if k.startswith("ltx"):
        routes = "image-/text-to-video, stage " + ("1" if k == "ltx_te" else "2")
    if k == "qwen25_1p5b_planner":
        routes = "planner (resident)"
    quant = m.get("gguf", {}).get("quant") if m.get("gguf") else m.get("dtype", "")
    if isinstance(quant, list):
        quant = quant[0]
    rt = {"llama": "llama-server", "py": "Python"}.get(m.get("runtime"), m.get("runtime"))
    name = re.sub(r"\s*\(.*\)", "", m["name"]).replace(", stage 1 of 2", "").replace(", stage 2 of 2", "")
    rows.append(f"{tex(name)} & {tex(routes)} & {rt} & {tex(str(quant or 'BF16/FP32').upper().replace('_', '-'))} & "
                f"{LIC.get(m.get('license'), tex(m.get('license')))} & {p['load_cold_s']:.1f} & {p['load_warm_s']:.1f} & "
                f"{p['run_s']:.1f} & {p['mem_gb']:.1f}")
table("si_hs_kit", "llllrrrrr",
      r"Model & Serves & Runtime & Weights & License (card) & Cold (s) & Warm (s) & Run (s) & RSS (GB)", rows)
mm = [prof["models"][k]["mem_gb"] for k in ORDER]
put("si.hs.kit.n", len(ORDER) - 1)
put("si.hs.prof.cpu", prof["machine"]["cpu"].replace(" Processor", ""))
put("si.hs.prof.cold.min", min(prof["models"][k]["load_cold_s"] for k in ORDER), "{:.1f}")
put("si.hs.prof.cold.max", max(prof["models"][k]["load_cold_s"] for k in ORDER), "{:.1f}")
put("si.hs.prof.coldraw.min", min(prof["models"][k]["load_cold_raw_s"] for k in ORDER), "{:.1f}")
put("si.hs.prof.coldraw.max", max(prof["models"][k]["load_cold_raw_s"] for k in ORDER), "{:.1f}")
put("si.hs.prof.warm.min", min(prof["models"][k]["load_warm_s"] for k in ORDER), "{:.1f}")
put("si.hs.prof.warm.max", max(prof["models"][k]["load_warm_s"] for k in ORDER), "{:.1f}")
put("si.hs.prof.mem.min", min(mm), "{:.1f}")
put("si.hs.prof.mem.max", max(mm), "{:.1f}")
put("si.hs.kit.reserve", kit["reserve_gb"], "{:.1f}")
put("si.hs.prof.reps", len({r["rep"] for r in prof["models"]["qwen3_4b"]["rows"]}))

# templates
CHECK = {"contains_all": "terms present", "clip_subject": "CLIP subject", "clip_style": "CLIP style",
         "clip_breed": "CLIP breed", "clip_text": "CLIP text", "video": "video made, motion, similarity",
         "probe": "probe exact", "mentions_any": "object recall", "tts_roundtrip": "round-trip WER",
         "yesno": "probe yes/no", "wer": "WER", "faithful": "summary support", "code_returns": "code executes",
         "anls": "ANLS"}
FACT = {"T1": "subject, style", "T2": "objects in photo", "T3": "first words of memo", "T4": "pet name, breed",
        "T5": "style", "T6": "answer read from page"}
DESC = {"T1": "idea $\\to$ image $\\to$ video", "T2": "photo $\\to$ describe $\\to$ speak $\\to$ animate",
        "T3": "voice memo $\\to$ summary $\\to$ speech", "T4": "named pet across modalities",
        "T5": "one request, three models", "T6": "document $\\to$ explanation"}
seen, cnt = {}, Counter()
for s in sessions:
    cnt[s["template"]] += 1
    seen.setdefault(s["template"], s)
rows = []
gold_of = {}
for t, s in seen.items():
    steps = []
    for i, tu in enumerate(s["turns"]):
        steps.append(" + ".join(ROUTE.get(g, g) for g in tu["gold"]))
    for s2 in sessions:
        if s2["template"] == t:
            for i, tu in enumerate(s2["turns"]):
                gold_of[(s2["id"], i)] = tu["gold"]
    checks = sorted({CHECK.get(c["type"], c["type"]) for tu in s["turns"] for c in tu["checks"]})
    rows.append(f"{t} {DESC[t]} & {cnt[t]} & {len(s['turns'])} & {tex(' $\\to$ '.join(steps)).replace(chr(92)+'$', '$')} & "
                f"{FACT[t]} & {tex(', '.join(checks))}")
table("si_hs_templates", "lrrp{5.6cm}p{2.3cm}p{3.6cm}",
      r"Template & Sessions & Turns & Gold routes per turn & Planted fact & Automatic checks", rows)
put("si.hs.templates", len(seen))

# configurations
LBL = {"policy": {"cold": "unload", "cost": "cost-aware", "lru1": "keep last"},
       "prefetch": {"none": "--", "warm": "warm", "preload": "preload"}}
rows = []
order = ["cost+warm / mem=none / plan=rules", "cost+warm / mem=last / plan=rules", "cost+warm / mem=full / plan=rules",
         "cost+warm / mem=packet / plan=rules", "cost+warm / mem=packet / plan=llm", "cold+none / mem=packet / plan=rules",
         "lru1+none / mem=packet / plan=rules", "cost+none / mem=packet / plan=rules", "cost+preload / mem=packet / plan=rules"]
for c in order:
    v = CFG[c]
    pol, rest = c.split(" / ", 1)
    p_, f_ = pol.split("+")
    mem = rest.split(" / ")[0].split("=")[1]
    pl = rest.split(" / ")[1].split("=")[1]
    pa = v["probe_acc"]
    lat, mem_ = v["latency"], v["memory"]
    rows.append(f"{LBL['policy'][p_]} & {LBL['prefetch'][f_]} & {mem} & {'rules' if pl == 'rules' else '1.5B LLM'} & "
                f"{pa['mean']:.2f} ({pa['ci95'][0]:.2f}--{pa['ci95'][1]:.2f}) & {v['route_exact']['mean']:.2f} & "
                f"{lat['n_loads']} & {lat['resident_hit_rate']:.2f} & {lat['load_share']:.2f} & "
                f"{lat['turn_total_median_s']:.0f} & {lat['turn_total_p90_s']:.0f} & {mem_['peak_rss_median_gb']:.1f} & "
                f"{mem_['peak_rss_max_gb']:.1f} & {mem_['available_min_gb']:.1f} & {v['errors']}")
    if c == order[4]:
        rows.append(r"\midrule")
table("si_hs_configs", "llllcrrrrrrrrrr",
      r"Residency & Prefetch & Hand-over & Planner & Probe (95\% CI) & Route & Loads & Hit & Load share & "
      r"Turn med.\ (s) & Turn p90 (s) & RSS med. & RSS max & Avail.\ min & Err.", rows)
put("si.hs.cfg.n", len(order))
put("si.hs.errors", sum(CFG[c]["errors"] for c in order))
put("si.hs.turns.scored", len(scores))

# checks per hand-over strategy
CK = [("contains_all", "Prompt has subject and style", "{:.2f}"), ("clip_subject", "CLIP subject score", "{:.1f}"),
      ("style_ok", "Style recognized", "{:.2f}"), ("breed_ok", "Breed in image", "{:.2f}"),
      ("video_ok", "Video produced", "{:.2f}"), ("video_src_sim", "Video--source similarity", "{:.2f}"),
      ("video_motion", "Video motion", "{:.2f}"), ("mentions_any", "Object recall", "{:.2f}"),
      ("asr_wer", "Transcription WER", "{:.3f}"), ("summary_support", "Summary support", "{:.2f}"),
      ("tts_wer", "Round-trip WER", "{:.3f}"), ("code_ok", "Code returns name", "{:.2f}"),
      ("anls", "Document ANLS", "{:.2f}"), ("clip_text", "CLIP text score", "{:.1f}"), ("probe", "Probe", "{:.2f}")]
MEMS = ["none", "last", "full", "packet"]
rows = []
for key, lab, fmt in CK:
    cells, n = [], None
    for m in MEMS:
        ch = CFG[f"cost+warm / mem={m} / plan=rules"]["checks"].get(key)
        cells.append(fmt.format(ch["mean"]) if ch else "--")
        n = ch["n"] if ch else n
    ch = CFG["cost+warm / mem=packet / plan=llm"]["checks"].get(key)
    cells.append(fmt.format(ch["mean"]) if ch else "--")
    rows.append(f"{lab} & {n} & " + " & ".join(cells))
table("si_hs_checks", "lrrrrrr", r"Check & $n$ & none & last & full & packet & packet, LLM planner", rows)

# probe accuracy per template and hand-over
rows = []
for t in sorted(seen):
    cells = []
    for m in MEMS:
        b = CFG[f"cost+warm / mem={m} / plan=rules"]["by_template"][t]["probe_acc"]
        cells.append(f"{b['mean']:.2f}")
    n = CFG["cost+warm / mem=packet / plan=rules"]["by_template"][t]["probe_acc"]["n"]
    rows.append(f"{t} {DESC[t]} & {n} & " + " & ".join(cells))
table("si_hs_probe_tpl", "lrrrrr", r"Template & $n$ & none & last & full & packet", rows)
pbs = CFG["cost+warm / mem=packet / plan=rules"]["probe_by_swaps"]
for k, v in pbs.items():
    put(f"si.hs.swaps.{k}.acc", v["mean"], "{:.2f}")
    put(f"si.hs.swaps.{k}.n", v["n"])

# probe accuracy by loads between fact and probe, split by template: the load count is set by the template,
# so the curve compares templates as much as distances (packet, cost-aware, warm prefetch, rule planner)
_sess = defaultdict(list)
for r in scores:
    c = r["config"]
    if (c["policy"], c["prefetch"], c["memory"], c["planner"]) == ("cost", "warm", "packet", "rules"):
        _sess[r["session"]].append(r)
_sw = defaultdict(list)
for turns in _sess.values():
    turns.sort(key=lambda r: r["turn"])
    for i, t in enumerate(turns):
        if t["probe"] and t["checks"].get("probe") is not None:
            k = sum(sum(1 for h in u["latency"]["hits"] if not h) for u in turns[1:i])
            _sw[(k, t["template"])].append(t["checks"]["probe"])
rows = [f"{k} & {t} {DESC[t]} & {len(v)} & {sum(v) / len(v):.2f}" for (k, t), v in sorted(_sw.items())]
table("si_hs_swaps_tpl", "rlrr", r"Loads between fact and probe & Template & Probes & Accuracy", rows)

# per-turn table joins: gold route of each scored turn
per_route = defaultdict(lambda: defaultdict(list))
for r in scores:
    g = gold_of.get((r["session"], r["turn"]))
    if not g:
        continue
    c = r["config"]
    key = f"{c['policy']}+{c['prefetch']}/{c['memory']}/{c['planner']}"
    rt = "+".join(g) if len(g) > 1 else g[0]
    per_route[key][rt].append(r)
cpus = Counter(r["machine"]["cpu"] for r in scores)
rows = [f"{tex(k.replace(' Processor', ''))} & {v}" for k, v in cpus.most_common()]
table("si_hs_cpus", "lr", r"CPU model of the runner & Scored turns", rows)
put("si.hs.cpus", len(cpus))
over = [r for r in scores if (r["peak_rss_gb"] or 0) > 16.0]
put("si.hs.rss.over16.n", len(over))
put("si.hs.rss.over16.max", max([r["peak_rss_gb"] for r in over] or [0]), "{:.2f}")
put("si.hs.avail.min", min(r["available_min_gb"] for r in scores if r["available_min_gb"] is not None), "{:.1f}")

# simulation at 16 GB, every policy
POL = {"cold": "unload after use", "lru1": "keep last", "lru": "LRU", "group": "one per group",
       "cost": "cost-aware", "belady": "oracle (Belady)"}
rows = []
s16 = [r for r in sim["rows"] if r["budget_gb"] == 16.0]
for pol in ["cold", "lru1", "lru", "group", "cost", "belady"]:
    for pf in ["none", "warm", "preload"]:
        r = next((x for x in s16 if x["policy"] == pol and x["prefetch"] == pf), None)
        if r is None:
            continue
        rows.append(f"{POL[pol]} & {pf if pf != 'none' else '--'} & {r['n_loads']} & {r['hit_rate']:.2f} & "
                    f"{r['load_s']:,.0f} & {r['preload_wait_s']:,.0f} & {r['total_s']:,.0f} & {r['session_median_s']:.0f}")
table("si_hs_sim16", "llrrrrrr",
      r"Policy & Prefetch & Loads & Hit rate & Load (s) & Preload wait (s) & Total (s) & Session med.\ (s)", rows)
budgets = sorted({r["budget_gb"] for r in sim["rows"]})
rows = []
for b in budgets:
    cells = []
    for pol in ["cold", "lru1", "cost", "belady"]:
        r = next(x for x in sim["rows"] if x["budget_gb"] == b and x["policy"] == pol and x["prefetch"] == ("preload" if pol in ("cost", "belady") else "none"))
        cells.append(f"{r['total_s']:,.0f}")
    r0 = next(x for x in sim["rows"] if x["budget_gb"] == b and x["policy"] == "cost" and x["prefetch"] == "preload")
    rows.append(f"{b:.0f} & {r0['usable_gb']:.1f} & {r0['failed_steps']} & " + " & ".join(cells))
table("si_hs_simbudget", "rrrrrrr",
      r"Budget (GB) & Usable (GB) & Failed steps & unload & keep last & cost-aware+preload & oracle+preload", rows)
put("si.hs.sim.sessions", sim["sessions"])
put("si.hs.sim.budgets", ", ".join(f"{b:.0f}" for b in budgets))
c16 = {(r["policy"], r["prefetch"]): r for r in s16}
put("si.hs.sim.cost.pre.total", c16[("cost", "preload")]["total_s"], "{:,.0f}")
put("si.hs.sim.belady.pre.total", c16[("belady", "preload")]["total_s"], "{:,.0f}")
put("si.hs.sim.cold.total", c16[("cold", "none")]["total_s"], "{:,.0f}")
put("si.hs.sim.cold.load", c16[("cold", "none")]["load_s"], "{:,.0f}")
put("si.hs.sim.cost.pre.load", c16[("cost", "preload")]["load_s"], "{:,.0f}")
put("si.hs.sim.gap.pct", 100 * (c16[("cost", "preload")]["total_s"] / c16[("belady", "preload")]["total_s"] - 1), "{:.1f}")
put("si.hs.sim.save.pct", 100 * (1 - c16[("cost", "preload")]["total_s"] / c16[("cold", "none")]["total_s"]), "{:.0f}")
put("si.hs.sim.loadsave.pct", 100 * (1 - c16[("cost", "preload")]["load_s"] / c16[("cold", "none")]["load_s"]), "{:.0f}")
f12 = next(x for x in sim["rows"] if x["budget_gb"] == 12.0 and x["policy"] == "cost" and x["prefetch"] == "preload")
put("si.hs.sim.fail12", f12["failed_steps"])

# planners on m&m's
PN = {"rules": "Rules (cue words)", "embed": "Embedding router (MiniLM-L6)", "llm": "Qwen2.5-1.5B, JSON schema"}
rows = []
lens = Counter()
for k in ("rules", "embed", "llm"):
    p = mnms["planners"][k]
    bl = p["by_len"]
    ms = p["median_ms"]
    rows.append(f"{PN[k]} & {100 * p['exact_seq']:.1f} ({100 * p['exact_seq_ci95'][0]:.0f}--{100 * p['exact_seq_ci95'][1]:.0f}) & "
                f"{p['tool_f1']:.2f} ({p['tool_f1_ci95'][0]:.2f}--{p['tool_f1_ci95'][1]:.2f}) & "
                f"{100 * bl['1']:.0f} & {100 * bl['2']:.0f} & {100 * bl['3']:.0f} & "
                + (f"{ms / 1000:.1f}\\,s" if ms >= 1000 else f"{ms:.1f}\\,ms"))
table("si_hs_mnms", "lrrrrrr",
      r"Planner & Exact plan, \% (95\% CI) & Tool F1 (95\% CI) & 1 tool & 2 tools & 3 tools & Median time", rows)
put("si.mnms.dataset", tex(mnms["dataset"]))
put("si.mnms.split", tex(mnms["split"]))
put("si.mnms.embed.exact", 100 * mnms["planners"]["embed"]["exact_seq"], "{:.1f}")
put("si.mnms.embed.f1", mnms["planners"]["embed"]["tool_f1"], "{:.2f}")
put("si.mnms.llm.len3", 100 * mnms["planners"]["llm"]["by_len"]["3"], "{:.0f}")
put("si.mnms.rules.len3", 100 * mnms["planners"]["rules"]["by_len"]["3"], "{:.0f}")
put("si.mnms.llm.fallbacks", mnms["planners"]["llm"]["fallbacks"])

# figure: memory and time per turn by route; probe by template; simulated time by budget
fig = plt.figure(figsize=(7.2, 5.6), constrained_layout=True)
gs = fig.add_gridspec(2, 3)
axA = fig.add_subplot(gs[0, :2])
axB = fig.add_subplot(gs[0, 2])
axC = fig.add_subplot(gs[1, :2])
axD = fig.add_subplot(gs[1, 2])
base = per_route["cost+warm/packet/rules"]
rts = sorted(base, key=lambda r: -statistics.median([x["peak_rss_gb"] for x in base[r] if x["peak_rss_gb"] is not None] or [0]))
lab = [" + ".join(ROUTE.get(z, z) for z in r.split("+")) if "+" in r else ROUTE.get(r, r) for r in rts]
lab = [x if len(x) < 26 else "visual QA + image + speech" for x in lab]
allc = defaultdict(list)
for key, d in per_route.items():
    for r, xs in d.items():
        allc[r] += [x["peak_rss_gb"] for x in xs if x["peak_rss_gb"] is not None]
pos = np.arange(len(rts))
axA.boxplot([allc[r] for r in rts], positions=pos, widths=0.55, vert=False, showfliers=True,
            flierprops=dict(marker="o", ms=2, mfc=st.GRAY, mec="none"),
            medianprops=dict(color=st.RED, lw=1.5), boxprops=dict(color=st.GRAY_DARK), whiskerprops=dict(color=st.GRAY_DARK),
            capprops=dict(color=st.GRAY_DARK))
axA.axvline(16, color=st.GRAY, ls="--", lw=0.9)
axA.text(15.9, -0.6, "16 GB", ha="right", va="bottom", fontsize=8, color=st.GRAY_DARK)
axA.set_yticks(pos, lab)
axA.invert_yaxis()
axA.set_xlabel("Peak resident memory per turn (GB)")
# B: load vs run time per route (baseline config, medians)
ld = [statistics.median(x["latency"]["load_s"] for x in base[r]) for r in rts]
rn = [statistics.median(x["latency"]["run_s"] for x in base[r]) for r in rts]
axB.barh(pos, ld, color=st.BLUE, height=0.6, label="load")
axB.barh(pos, rn, left=ld, color=st.RED, height=0.6, label="run")
axB.set_yticks(pos, [""] * len(pos))
axB.invert_yaxis()
axB.set_xlabel("Median turn time (s)")
axB.legend(frameon=False, loc="lower right")
# C: probe by template and hand-over
w = 0.2
cols = {"none": st.GRAY_LIGHT, "last": st.GRAY, "full": st.BLUE, "packet": st.RED}
tpl = sorted(seen)
for i, m in enumerate(MEMS):
    ys, lo, hi = [], [], []
    for t in tpl:
        b = CFG[f"cost+warm / mem={m} / plan=rules"]["by_template"][t]["probe_acc"]
        ys.append(b["mean"])
        lo.append(max(0, b["mean"] - b["ci95"][0]))
        hi.append(max(0, b["ci95"][1] - b["mean"]))
    x = np.arange(len(tpl)) + (i - 1.5) * w
    axC.bar(x, ys, width=w, color=cols[m], label=m, edgecolor="white", lw=0.3)
    axC.errorbar(x, ys, yerr=[lo, hi], fmt="none", ecolor=st.INK, lw=0.6, capsize=1.2)
axC.set_xticks(np.arange(len(tpl)), tpl)
axC.set_xlabel("Session template")
axC.set_ylabel("Probe accuracy")
axC.set_ylim(0, 1.32)
axC.set_yticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
axC.legend(frameon=False, ncol=4, loc="upper center", fontsize=8, title="Hand-over", title_fontsize=8, handlelength=1.2)
# D: simulated total time against budget
for pol, pf, col, mk in (("cold", "none", st.GRAY, "o"), ("lru1", "none", st.BLUE_LIGHT, "s"),
                         ("cost", "preload", st.RED, "D"), ("belady", "preload", st.INK, "x")):
    xs = [b for b in budgets if b >= 16]
    ys = [next(r for r in sim["rows"] if r["budget_gb"] == b and r["policy"] == pol and r["prefetch"] == pf)["total_s"] / 60
          for b in xs]
    axD.plot(xs, ys, marker=mk, color=col, ms=4, lw=1.2, label=f"{POL[pol]}{' + preload' if pf == 'preload' else ''}")
axD.set_xticks([16, 24, 32])
axD.set_xlabel("Memory budget (GB)")
axD.set_ylabel("Simulated time (min)")
axD.legend(frameon=False, fontsize=6.5, loc="upper center", bbox_to_anchor=(0.45, -0.22))
st.panel_labels([axA, axB, axC, axD])
fig.savefig(OUT / "fig_si_router.pdf", bbox_inches="tight", pad_inches=0.02)
fig.savefig(OUT / "fig_si_router.png", dpi=150, bbox_inches="tight", pad_inches=0.02)
plt.close(fig)

# ---------------------------------------------------------------------------------------------------------------
# Reach on every device tier (overall and commercially usable), and leader tenure per metric
# ---------------------------------------------------------------------------------------------------------------
grid = json.loads((GEN / "nmi_reach_grid.json").read_text())
TIERS = [("sbc_4g", "Board 4"), ("sbc_8g", "Board 8"), ("phone_8g", "Phone 8"), ("jetson_8g", "Jetson 8"),
         ("cpu_4c_8g", "CPU 8"), ("apple_8g", "Apple 8"), ("gpu_8g", "GPU 8"), ("cpu_4c_16g", "CPU 16"),
         ("apple_16g", "Apple 16"), ("gpu_16g", "GPU 16")]
sys.path.insert(0, str(HERE))
TASK = {"chat": "chat", "coding": "coding", "long_context": "long context", "reasoning": "reasoning",
        "summarization": "summarization", "asr": "speech recognition", "tts": "text-to-speech",
        "s2s": "speech-to-speech", "voice_cloning": "voice cloning", "vqa": "visual QA",
        "ocr_document": "OCR / documents", "classification_detection": "classify / detect",
        "segmentation": "segmentation", "t2i": "text-to-image", "editing": "image editing", "t2v": "text-to-video",
        "i2v": "image-to-video", "understanding": "understanding", "embeddings": "embeddings",
        "reranking": "reranking", "music_gen": "music generation", "generalist": "any-to-any"}
AREA = {"text": "Text", "speech": "Speech", "vision": "Vision", "imagegen": "Image gen.", "retrieval": "Retrieval",
        "video": "Video", "audio": "Audio", "multimodal": "Multimodal"}
AO = list(AREA)
tasks = sorted({k.split("|")[0] for k in grid["overall"]}, key=lambda t: (AO.index(t.split(".")[0]), t))


def cell(g, t, tier):
    v = g.get(f"{t}|{tier}")
    return "--" if v is None else f"{v:.0f}"


for fr in ("overall", "commercial"):
    rows = []
    for t in tasks:
        a, s = t.split(".", 1)
        nm = f"{AREA[a]}: {TASK.get(s, s)}"
        rows.append(f"{nm} & " + " & ".join(cell(grid[fr], t, ti) for ti, _ in TIERS))
    table(f"si_reach_{fr}", "l" + "r" * len(TIERS), "Task & " + " & ".join(l for _, l in TIERS), rows)
put("si.reach.tasks", len(tasks))

ten = json.loads((GEN / "nmi_tenure.json").read_text())
months = ten.get("months", [])
put("si.ten.months", len(months))
if months:
    put("si.ten.first", months[0][:7])
    put("si.ten.last", months[-1][:7])
trows = []
nm = {}
for r in ten.get("rows", []):
    a, s = r["sub"].split(".", 1)
    lab = f"{AREA.get(a, a)}: {TASK.get(s, s)}"
    nm[r["metric"]] = lab
    f, o = r["fit"], r["open"]
    if not f:
        continue
    last = len(months) - 1

    def short(m):
        m = m.split("/")[-1]
        return tex(m if len(m) <= 30 else m[:28] + "..")
    trows.append(dict(metric=r["metric"], lab=lab, n=r["n"], big=r["big"],
                      fit_n=len(f), fit_cur=short(f[-1]["model"]), fit_since=last - f[-1]["start"],
                      open_n=len(o), open_cur=short(o[-1]["model"]) if o else "--",
                      open_since=(last - o[-1]["start"]) if o else None, same=bool(o) and o[-1]["model"] == f[-1]["model"],
                      fit=f, open=o))
trows.sort(key=lambda x: (-x["fit_since"], x["lab"]))
rows = []
for x in trows:
    rows.append(f"{tex(x['lab'])} ({tex(x['metric'])}) & {x['n']} & {x['fit_n']} & {x['fit_cur']} & {x['fit_since']} & "
                f"{x['open_n']} & {'same' if x['same'] else x['open_cur']} & {x['open_since'] if x['open_since'] is not None else '--'}")
table("si_tenure", "lrrlrrlr",
      r"Task (metric) & $n$ & Fit leaders & Current fitting leader & Months & Open leaders & Current open leader & Months",
      rows)
put("si.ten.metrics", len(trows))
put("si.ten.same", sum(1 for x in trows if x["same"]))
put("si.ten.single", sum(1 for x in trows if x["fit_n"] == 1))

# Kaplan-Meier of a fitting leader's spell (completed spells are events, current spells are censored)
def km(done, cur):
    t = sorted(set(done))
    s, out, at = 1.0, [(0, 1.0)], None
    for u in t:
        n_at = sum(1 for x in done if x >= u) + sum(1 for x in cur if x >= u)
        d = sum(1 for x in done if x == u)
        s *= 1 - d / n_at
        out.append((u, s))
    return out


kmf = km(ten["fit"]["done"], ten["fit"]["current"])
kmo = km(ten["open"]["done"], ten["open"]["current"])


def kmmed(c):
    return next((u for u, s in c if s <= 0.5), None)


put("si.ten.km.fit.median", kmmed(kmf) if kmmed(kmf) is not None else "not reached")
put("si.ten.km.open.median", kmmed(kmo) if kmmed(kmo) is not None else "not reached")
s12 = [s for u, s in kmf if u <= 12][-1]
put("si.ten.km.fit.s12", 100 * s12, "{:.0f}")
s12o = [s for u, s in kmo if u <= 12][-1]
put("si.ten.km.open.s12", 100 * s12o, "{:.0f}")

fig = plt.figure(figsize=(7.2, 6.2), constrained_layout=True)
gs = fig.add_gridspec(1, 3, width_ratios=[2.4, 0.05, 1])
axA = fig.add_subplot(gs[0, 0])
axB = fig.add_subplot(gs[0, 2])
for i, x in enumerate(trows):
    for j, sp in enumerate(x["fit"]):
        e = sp["end"] if sp["end"] is not None else len(months)
        axA.barh(i, e - sp["start"], left=sp["start"], height=0.62, color=(st.RED if j % 2 == 0 else st.RED_LIGHT),
                 edgecolor="white", lw=0.4)
    for sp in x["open"][1:]:
        axA.plot(sp["start"], i - 0.42, marker="v", ms=3, color=st.BLUE, ls="none")
axA.set_yticks(range(len(trows)), [f"{x['lab']} ({x['metric']})" if len(x['lab']) < 30 else x['lab'] for x in trows],
               fontsize=6.5)
axA.invert_yaxis()
ticks = [k for k, m in enumerate(months) if m[5:7] in ("01", "07")]
axA.set_xticks(ticks, [months[k][:7] for k in ticks], fontsize=8)
axA.set_xlim(0, len(months))
axA.set_xlabel("Month end")
axA.plot([], [], marker="v", color=st.BLUE, ls="none", ms=4, label="new best open model")
axA.barh([], [], color=st.RED, label="best model that fits 16 GB (alternating spells)")
axA.legend(frameon=False, fontsize=7, loc="upper center", bbox_to_anchor=(0.5, 1.06), ncol=2)
for c, col, labl in ((kmf, st.RED, "fits 16 GB"), (kmo, st.BLUE, "best open")):
    xs, ys = [0], [1.0]
    for u, s in c[1:]:
        xs += [u, u]
        ys += [ys[-1], s]
    xs.append(max(ten["fit"]["current"] + ten["fit"]["done"]))
    ys.append(ys[-1])
    axB.plot(xs, ys, color=col, lw=1.5, label=labl)
axB.set_xlabel("Months as leader")
axB.set_ylabel("Share of leaders still on top")
axB.set_ylim(0, 1.02)
axB.axhline(0.5, color=st.GRAY, ls="--", lw=0.8)
axB.legend(frameon=False, fontsize=8)
st.panel_labels([axA, axB])
fig.savefig(OUT / "fig_si_tenure.pdf", bbox_inches="tight", pad_inches=0.02)
fig.savefig(OUT / "fig_si_tenure.png", dpi=150, bbox_inches="tight", pad_inches=0.02)
plt.close(fig)

(OUT / "numbers_si.tex").write_text("".join(f"\\AtlasSet{{{k}}}{{{v}}}\n" for k, v in sorted(NUM.items())))
print(f"{len(NUM)} numbers; tables and figures in {OUT}")
