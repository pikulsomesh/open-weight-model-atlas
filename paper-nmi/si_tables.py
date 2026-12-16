"""Supplementary Information tables, figures and numbers of the NMI paper.

Inputs
  bench/hotswap/results/run48169792433/{summary,profile,plans_mnms}.json, sessions.jsonl, scores.jsonl  (router runs)
  bench/hotswap/results/sim_measured.json                                                          (trace simulation)
  router/hotswap/kit.yaml                                                                          (the default kit)
  paper-nmi/generated/{nmi_reach_grid,nmi_tenure}.json   (the --nmi-rules run of paper-dmlr/dmlr_figures.py: reach per tier
                                                          and the replay under the NMI fit and credit rules; build_all.sh)
  paper-dmlr/generated/numbers.tex, numbers_dmlr.tex, nmi_fresh.json   (written by paper-dmlr/build_generated.sh)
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
grid = json.loads((OUT / "nmi_reach_grid.json").read_text())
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

ten = json.loads((OUT / "nmi_tenure.json").read_text())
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
put("si.ten.metrics", len(trows))
put("si.ten.same", sum(1 for x in trows if x["same"]))
put("si.ten.single", sum(1 for x in trows if x["fit_n"] == 1))

# ---------------------------------------------------------------------------------------------------------------
# Kaplan-Meier of leader spells (completed spells are events, running spells are censored), overall and stratified
# by whether the metric's source is still adding scores at the snapshot (item 8 of the round-2 review)
# ---------------------------------------------------------------------------------------------------------------
LAST = len(months) - 1
# A metric's source is ACTIVE if a model released in the six months before the replay's last month end
# (2026-12-01) carries a measured or published score on it, any size; otherwise FROZEN. Sensitivity: 12 months.
ACTIVE_FROM = {"6": "2026-06-01", "12": "2025-12-01"}
MONTHNAME = {"01": "January", "02": "February", "03": "March", "04": "April", "05": "May", "06": "June",
             "07": "July", "08": "August", "09": "September", "10": "October", "11": "November", "12": "December"}


def human(d):
    return f"{int(d[8:10])} {MONTHNAME[d[5:7]]} {d[:4]}"


def spells(r, who, drop_lt=False):
    """(months as leader, ended?) per spell; drop_lt leaves out spells running from the first replay month,
    whose start is left-truncated."""
    out = []
    for sp in r[who]:
        if drop_lt and sp["start"] == 0:
            continue
        end = sp["end"] if sp["end"] is not None else LAST
        out.append((end - sp["start"], sp["end"] is not None))
    return out


def km(sp):
    s, out = 1.0, [(0, 1.0)]
    for u in sorted({d for d, e in sp if e}):
        n_at = sum(1 for d, _ in sp if d >= u)
        d_ = sum(1 for d, e in sp if e and d == u)
        s *= 1 - d_ / n_at
        out.append((u, s))
    return out


def kmmed(c):
    return next((u for u, s in c if s <= 0.5), None)


def s_at(c, t=12):
    return [s for u, s in c if u <= t][-1]


def logrank(a, b):
    """Two-sample log-rank test (Mantel-Haenszel variance); returns chi-square (1 df) and p."""
    allsp = [(d, e, 0) for d, e in a] + [(d, e, 1) for d, e in b]
    o = ex = v = 0.0
    for u in sorted({d for d, e, _ in allsp if e}):
        n = sum(1 for d, _, _ in allsp if d >= u)
        n1 = sum(1 for d, _, g in allsp if d >= u and g == 0)
        dd = sum(1 for d, e, _ in allsp if e and d == u)
        o += sum(1 for d, e, g in allsp if e and d == u and g == 0)
        ex += dd * n1 / n
        if n > 1:
            v += dd * (n1 / n) * (1 - n1 / n) * (n - dd) / (n - 1)
    if v == 0:
        return 0.0, 1.0
    chi = (o - ex) ** 2 / v
    return chi, math.erfc(math.sqrt(chi / 2))


def perm_p(per_metric, n_active, chi_obs, n_perm=10000, seed=0):
    """Permutation p: the active/frozen labels are shuffled across metrics (spells of one metric stay together)."""
    rng = np.random.default_rng(seed)
    hit = 0
    for _ in range(n_perm):
        idx = rng.permutation(len(per_metric))
        a = [x for i in idx[:n_active] for x in per_metric[i]]
        b = [x for i in idx[n_active:] for x in per_metric[i]]
        hit += logrank(a, b)[0] >= chi_obs - 1e-12
    return (hit + 1) / (n_perm + 1)


def fmt_p(p):
    if p >= 0.01:
        return f"{p:.2f}"
    if p >= 0.001:
        return f"{p:.3f}"
    return f"{p:.1g}" if p >= 0.0001 else "0.0001"   # one significant digit below 0.001 (never prints 0.000)


def fmt_med(c):
    m_ = kmmed(c)
    return "not reached" if m_ is None else str(m_)


trs = [r for r in ten["rows"] if r["fit"]]
kmf = km([x for r in trs for x in spells(r, "fit")])
kmo = km([x for r in trs for x in spells(r, "open")])
put("si.ten.km.fit.median", fmt_med(kmf))
put("si.ten.km.open.median", fmt_med(kmo))
put("si.ten.km.fit.s12", 100 * s_at(kmf), "{:.0f}")
put("si.ten.km.open.s12", 100 * s_at(kmo), "{:.0f}")
put("si.ten.n.perm", "10,000")
put("si.ten.active.from", human(ACTIVE_FROM["6"]))
put("si.ten.active12.from", human(ACTIVE_FROM["12"]))
STRATA = {}
for win, cut in ACTIVE_FROM.items():
    act = [r for r in trs if r.get("last_rel", "") >= cut]
    fro = [r for r in trs if r.get("last_rel", "") < cut]
    STRATA[win] = (act, fro)
    for who in ("fit", "open"):
        for lt in (False, True):
            A = [x for r in act for x in spells(r, who, lt)]
            Fz = [x for r in fro for x in spells(r, who, lt)]
            chi, p = logrank(A, Fz)
            pp = perm_p([spells(r, who, lt) for r in act + fro], len(act), chi)
            pre = "si.ten" + ("" if win == "6" else ".w12") + ("" if who == "fit" else ".open") + (".lt" if lt else "")
            for lab, grp, sp in (("active", act, A), ("frozen", fro, Fz)):
                c = km(sp)
                put(f"{pre}.km.{lab}.metrics", len(grp))
                put(f"{pre}.km.{lab}.spells", len(sp))
                put(f"{pre}.km.{lab}.events", sum(1 for _, e in sp if e))
                put(f"{pre}.km.{lab}.median", fmt_med(c))
                put(f"{pre}.km.{lab}.s12", 100 * s_at(c), "{:.0f}")
            put(f"{pre}.logrank.chi2", chi, "{:.2f}")
            put(f"{pre}.logrank.p", fmt_p(p))
            put(f"{pre}.perm.p", fmt_p(pp))
act6, fro6 = STRATA["6"]
put("si.ten.active.names", ", ".join(f"{tex(nm[r['metric']])} ({tex(r['metric'])})" for r in act6))
# current (running) spells of the fitting leader per stratum: how long today's leaders have led
for lab, grp in (("active", act6), ("frozen", fro6)):
    cur = [LAST - r["fit"][-1]["start"] for r in grp]
    put(f"si.ten.cur.{lab}.n", len(cur))
    put(f"si.ten.cur.{lab}.median", float(np.median(cur)), "{:.0f}")
    put(f"si.ten.cur.{lab}.ge12", sum(1 for x in cur if x >= 12))
# exact (Fisher) test on "the current fitting leader has led for a year or more", active vs frozen
_a1 = sum(1 for r in act6 if LAST - r["fit"][-1]["start"] >= 12)
_f1 = sum(1 for r in fro6 if LAST - r["fit"][-1]["start"] >= 12)
_na, _nf = len(act6), len(fro6)


def _hyper(k, K=_a1 + _f1, n=_na, N=_na + _nf):
    return math.comb(K, k) * math.comb(N - K, n - k) / math.comb(N, n)


_pobs = _hyper(_a1)
put("si.ten.cur.fisher.p", fmt_p(sum(_hyper(k) for k in range(0, min(_a1 + _f1, _na) + 1)
                                     if _hyper(k) <= _pobs * (1 + 1e-9))))
STATUS = {r["metric"]: ("active" if r in act6 else "frozen") for r in trs}

# Table of leaders per metric (with the source status)
rows = []
for x in trows:
    rows.append(f"{tex(x['lab'])} ({tex(x['metric'])}) & {STATUS.get(x['metric'], '--')} & {x['n']} & {x['fit_n']} & "
                f"{x['fit_cur']} & {x['fit_since']} & {x['open_n']} & {'same' if x['same'] else x['open_cur']} & "
                f"{x['open_since'] if x['open_since'] is not None else '--'}")
table("si_tenure", "llrrlrrlr",
      r"Task (metric) & Source & $n$ & Fit leaders & Current fitting leader & Months & Open leaders & "
      r"Current open leader & Months", rows)

# Stratified summary table
srows = []
for who, wl in (("fit", "Best model that fits 16\\,GB"), ("open", "Best open model")):
    for win, lt, desc in (("6", False, "six-month window"), ("6", True, "six-month window, no left-truncated spells"),
                          ("12", False, "twelve-month window")):
        pre = "si.ten" + ("" if win == "6" else ".w12") + ("" if who == "fit" else ".open") + (".lt" if lt else "")
        cells = []
        for lab in ("active", "frozen"):
            cells += [f"{NUM[pre + f'.km.{lab}.metrics']}", f"{NUM[pre + f'.km.{lab}.events']}/{NUM[pre + f'.km.{lab}.spells']}",
                      NUM[pre + f".km.{lab}.median"].replace("not reached", "n.r."), NUM[pre + f".km.{lab}.s12"] + r"\%"]
        srows.append(f"{wl}, {desc} & " + " & ".join(cells) + f" & {NUM[pre + '.logrank.p']} & {NUM[pre + '.perm.p']}")
table("si_tenure_strata", "lrrrrrrrrrr",
      r"& \multicolumn{4}{c}{Active sources} & \multicolumn{4}{c}{Frozen sources} & \multicolumn{2}{c}{$p$} \\" "\n"
      r"\cmidrule(lr){2-5}\cmidrule(lr){6-9}\cmidrule(l){10-11}" "\n"
      r"Leader, stratification & Metrics & Ended/spells & Median & On top at 12 mo & Metrics & Ended/spells & Median & "
      r"On top at 12 mo & Log-rank & Perm.", srows)

fig = plt.figure(figsize=(7.2, 6.6), constrained_layout=True)
gs = fig.add_gridspec(3, 3, width_ratios=[2.4, 0.05, 1])
axA = fig.add_subplot(gs[:, 0])
axB = fig.add_subplot(gs[0, 2])
axC = fig.add_subplot(gs[1, 2], sharex=axB)
axD = fig.add_subplot(gs[2, 2], sharex=axB)
for i, x in enumerate(trows):
    for j, sp in enumerate(x["fit"]):
        e = sp["end"] if sp["end"] is not None else len(months)
        axA.barh(i, e - sp["start"], left=sp["start"], height=0.62, color=(st.RED if j % 2 == 0 else st.RED_LIGHT),
                 edgecolor="white", lw=0.4)
    for sp in x["open"][1:]:
        axA.plot(sp["start"], i - 0.42, marker="v", ms=3, color=st.BLUE, ls="none")
axA.set_yticks(range(len(trows)),
               [(f"{x['lab']} ({x['metric']})" if len(x['lab']) < 30 else x['lab'])
                + (" *" if STATUS.get(x["metric"]) == "active" else "") for x in trows], fontsize=6.5)
axA.invert_yaxis()
ticks = [k for k, m in enumerate(months) if m[5:7] in ("01", "07")]
axA.set_xticks(ticks, [months[k][:7] for k in ticks], fontsize=8)
axA.set_xlim(0, len(months))
axA.set_xlabel("Month end  (* source active at the snapshot)")
axA.plot([], [], marker="v", color=st.BLUE, ls="none", ms=4, label="new best open model")
axA.barh([], [], color=st.RED, label="best model that fits 16 GB (alternating spells)")
axA.legend(frameon=False, fontsize=7, loc="upper center", bbox_to_anchor=(0.5, 1.04), ncol=2)
TMAX = LAST


def step(ax, c, **kw):
    xs, ys = [0], [1.0]
    for u, s in c[1:]:
        xs += [u, u]
        ys += [ys[-1], s]
    xs.append(TMAX)
    ys.append(ys[-1])
    ax.plot(xs, ys, **kw)


step(axB, kmf, color=st.RED, lw=1.5, label="fits 16 GB")
step(axB, kmo, color=st.BLUE, lw=1.5, label="best open")
axB.set_title("all sources", fontsize=7, loc="right")
for ax, who, ttl in ((axC, "fit", "fits 16 GB"), (axD, "open", "best open")):
    col = st.RED if who == "fit" else st.BLUE
    step(ax, km([x for r in act6 for x in spells(r, who)]), color=col, lw=1.5, label="active source")
    step(ax, km([x for r in fro6 for x in spells(r, who)]), color=col, lw=1.5, ls=":", label="frozen source")
    pre = "si.ten" + ("" if who == "fit" else ".open")
    ax.set_title(f"log-rank p = {NUM[pre + '.logrank.p']}", fontsize=7, loc="right")
    ax.legend(frameon=False, fontsize=6.5, loc=("lower left" if who == "fit" else "upper right"), handlelength=1.6)
for ax, yl in ((axB, "Still on top"), (axC, "Fitting leader on top"), (axD, "Open leader on top")):
    ax.set_ylim(0, 1.02)
    ax.axhline(0.5, color=st.GRAY, ls="--", lw=0.8)
    ax.set_ylabel(yl, fontsize=8)
axD.set_xlabel("Months as leader")
axB.legend(frameon=False, fontsize=7, loc="lower left")
st.panel_labels([axA, axB, axC, axD])
fig.savefig(OUT / "fig_si_tenure.pdf", bbox_inches="tight", pad_inches=0.02)
fig.savefig(OUT / "fig_si_tenure.png", dpi=150, bbox_inches="tight", pad_inches=0.02)
plt.close(fig)

# ---------------------------------------------------------------------------------------------------------------
# Score age per source (item 8): every published score on an original model that the paper uses (self-reported
# card values and IFEval runs without the chat template are removed by paper-dmlr/paper_inputs.py), with the
# undated ones counted apart (rule R8: no date unless the source gives one), and the harness scores for contrast
# ---------------------------------------------------------------------------------------------------------------
fresh = json.loads((GEN / "nmi_fresh.json").read_text())
S0 = fresh["snapshot_month_end"]
SRC = {"ifeval": "Open LLM Leaderboard v2 (archived)", "bigcodebench_complete": "BigCodeBench leaderboard",
       "gpqa_diamond": "Epoch AI Benchmarking Hub", "swebench_verified": "Epoch AI Benchmarking Hub",
       "lmarena_text": "LMArena text arena", "t2i_arena": "LMArena image arenas", "edit_arena": "LMArena image arenas",
       "mathvista": "OpenCompass VLMEvalKit", "mmmu_val": "OpenCompass VLMEvalKit", "ocrbench": "OpenCompass VLMEvalKit",
       "vbench_total": "VBench leaderboards", "vbench_i2v": "VBench leaderboards", "omnibench": "OmniBench leaderboard",
       "imagenet_top1": "timm ImageNet results", "mteb_mean": "MTEB leaderboard", "livecodebench": "LiveCodeBench",
       "longbench_v2": "LongBench v2 leaderboard", "ruler_128k": "RULER README", "mmau": "MMAU leaderboard",
       "videomme": "Video-MME leaderboard", "voicebench": "VoiceBench leaderboard"}


INGESTED_ONCE = {"OpenCompass VLMEvalKit"}   # one release file (2025-09-17), not refreshed by the Atlas


def age_months(d):
    from datetime import date as _d
    return max((_d.fromisoformat(S0) - _d.fromisoformat(d)).days / 30.44, 0.0)


bysrc = defaultdict(list)
for x in fresh["scores"]:
    src = "Atlas harness (measured)" if x["ev"] == "MEASURED" else SRC.get(x["metric"], x["metric"])
    bysrc[src].append(x)
frows, srcmed, pub_ages = [], [], []
for src, xs in bysrc.items():
    dated = [age_months(x["asof"]) for x in xs if x["asof"]]
    und = sum(1 for x in xs if not x["asof"])
    newest_rel = max((x["rel"] for x in xs if x["rel"]), default="")
    status = "active" if newest_rel >= ACTIVE_FROM["6"] else "frozen"
    med = float(np.median(dated)) if dated else None
    if src != "Atlas harness (measured)":
        pub_ages += dated
        if med is not None:
            srcmed.append(med)
    frows.append(dict(src=src, metrics=sorted({x["metric"] for x in xs}), n=len(xs), und=und, med=med,
                      gt12=(100 * float(np.mean([a_ > 12 for a_ in dated])) if dated else None),
                      newest=max((x["asof"] for x in xs if x["asof"]), default=""), status=status))
frows.sort(key=lambda r: (r["src"].startswith("Atlas"), -r["n"]))
rows = []
for r in frows:
    mets = ", ".join(tex(m) for m in r["metrics"]) if len(r["metrics"]) <= 3 else f"{len(r['metrics'])} metrics"
    med_s = "--" if r["med"] is None else f"{r['med']:.0f}"
    gt_s = "--" if r["gt12"] is None else f"{r['gt12']:.0f}" + r"\%"
    # status describes the copy the Atlas ingests (rule of Supplementary Note si:ten-strata), not the upstream source;
    # VLMEvalKit is ingested as one release file and not refreshed, while the toolkit itself refreshes (SI Table prior)
    st = r["status"] + (r"$^\dagger$" if r["src"] in INGESTED_ONCE and r["status"] == "frozen" else "")
    rows.append(f"{tex(r['src'])} & {mets} & {r['n']} & {r['und']} & {med_s} & {gt_s} & {r['newest'] or '--'} & "
                f"{st}")
table("si_fresh_src", "llrrrrll",
      r"Source & Metrics & Scores & Undated & Median age (mo) & $>$12 mo & Newest score date & Status in \atlas", rows)
pub = [r for r in frows if not r["src"].startswith("Atlas")]
put("si.fresh.src.n", len(pub))
put("si.fresh.pub.n", f"{sum(r['n'] for r in pub):,}")
put("si.fresh.pub.undated", f"{sum(r['und'] for r in pub):,}")
put("si.fresh.pub.dated", f"{len(pub_ages):,}")
put("si.fresh.pub.median", float(np.median(pub_ages)), "{:.0f}")
put("si.fresh.pub.gt12", 100 * float(np.mean([a_ > 12 for a_ in pub_ages])), "{:.0f}")
put("si.fresh.srcw.median", float(np.median(srcmed)), "{:.0f}")
put("si.fresh.src.dated.n", len(srcmed))
put("si.fresh.src.undatedonly.n", sum(1 for r in pub if r["med"] is None))
put("si.fresh.src.undatedonly.names", ", ".join(tex(r["src"]) for r in pub if r["med"] is None))
_big2 = [r for r in pub if r["src"] in ("Open LLM Leaderboard v2 (archived)", "OpenCompass VLMEvalKit")]
put("si.fresh.top2.n", sum(r["n"] - r["und"] for r in _big2))
put("si.fresh.top2.pct", 100 * sum(r["n"] - r["und"] for r in _big2) / len(pub_ages), "{:.0f}")
_rest = [age_months(x["asof"]) for src, xs in bysrc.items() if src not in {r["src"] for r in _big2}
         and not src.startswith("Atlas") for x in xs if x["asof"]]
put("si.fresh.rest.n", len(_rest))
put("si.fresh.rest.median", float(np.median(_rest)), "{:.0f}")
put("si.fresh.cutoff", human(S0))
put("si.rel2026.cutoff", human("2026-12-01"))  # 2026 releases counted by the replay (x.retro.releases.2026)
# undated published scores in the released file (rule R8 count before the correction) against those the paper uses
_r8 = re.search(r"\\AtlasSet\{dmlr\.rule\.R8\.before\}\{([\d,]+)\}", (GEN / "numbers_dmlr.tex").read_text())
if _r8:
    put("si.fresh.undated.unused", int(_r8.group(1).replace(",", "")) - sum(r["und"] for r in pub))
put("si.fresh.active.n", sum(1 for r in pub if r["status"] == "active"))
put("si.fresh.frozen.n", sum(1 for r in pub if r["status"] == "frozen"))

(OUT / "numbers_si.tex").write_text("".join(f"\\AtlasSet{{{k}}}{{{v}}}\n" for k, v in sorted(NUM.items())))
print(f"{len(NUM)} numbers; tables and figures in {OUT}")
