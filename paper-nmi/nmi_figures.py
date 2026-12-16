"""Figures of the NMI paper that the data-paper build does not draw.

fig_nmi_overview: where a small machine already matches the open frontier, how fast that changes, and how long
a leader lasts. Inputs (all written by paper-dmlr/build_generated.sh): nmi_reach_grid.json, nmi_tenure.json and
numbers.tex (x.scal.* keys). Style: paper/style.py (atlas palette, Helvetica, panel letters).

Usage: python3 paper-nmi/nmi_figures.py
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
GEN = ROOT / "paper-dmlr" / "generated"
sys.path.insert(0, str(ROOT / "paper"))
import style as st  # noqa: E402

st.apply()
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

vals = dict(re.findall(r"\\AtlasSet\{([^}]*)\}\{(.*)\}\s*$", (GEN / "numbers.tex").read_text(), re.M))
grid = json.loads((GEN / "nmi_reach_grid.json").read_text())
ten = json.loads((GEN / "nmi_tenure.json").read_text())

AREA = {"text": "text", "speech": "speech", "vision": "vision", "imagegen": "image_generation",
        "retrieval": "retrieval", "video": "video", "audio": "audio", "multimodal": "multimodal"}
TASK = {"chat": "chat", "coding": "coding", "long_context": "long context", "reasoning": "reasoning",
        "asr": "speech recognition", "tts": "text-to-speech", "s2s": "speech-to-speech",
        "voice_cloning": "voice cloning", "vqa": "visual QA", "ocr_document": "OCR / documents",
        "classification_detection": "classify / detect", "segmentation": "segmentation",
        "t2i": "text-to-image", "editing": "image editing", "t2v": "text-to-video", "i2v": "image-to-video",
        "understanding": "understanding", "embeddings": "embeddings", "reranking": "reranking",
        "music_gen": "music generation", "generalist": "any-to-any"}

o, c = grid["overall"], grid["commercial"]
tasks = sorted({k.split("|")[0] for k in o}, key=lambda t: (st.AREA_ORDER.index(AREA[t.split(".")[0]]), t))
tasks = [t for t in tasks if o.get(t + "|cpu_4c_16g") is not None]

fig = plt.figure(figsize=(st.FULL, 5.6), layout="constrained")
gs = fig.add_gridspec(2, 2, width_ratios=[1.15, 1.0], height_ratios=[1.25, 1.0])
axA = fig.add_subplot(gs[:, 0])
axB = fig.add_subplot(gs[0, 1])
axC = fig.add_subplot(gs[1, 1])

# A: best model that fits, per task, on 16 GB and 8 GB CPU tiers, and commercially usable on 16 GB
y = np.arange(len(tasks))[::-1]
for yi, t in zip(y, tasks):
    area = AREA[t.split(".")[0]]
    col = st.AREA_COLOR.get(area, st.GRAY)
    v16, v8, vc = o.get(t + "|cpu_4c_16g"), o.get(t + "|cpu_4c_8g"), c.get(t + "|cpu_4c_16g")
    if v8 is not None:
        axA.plot([v8, v16], [yi, yi], color=st.GRAY_LIGHT, lw=1.2, zorder=1)
        axA.scatter(v8, yi, s=22, facecolor="white", edgecolor=col, lw=1.1, zorder=3)
    axA.scatter(v16, yi, s=26, color=col, zorder=4)
    if vc is not None:
        axA.scatter(vc, yi, s=24, marker="D", facecolor="none", edgecolor=st.INK, lw=0.7, zorder=5)
QUAL = {"video.understanding": "video understanding", "audio.understanding": "audio understanding",
        "vision.reasoning": "visual reasoning", "text.reasoning": "reasoning"}
labels = [QUAL.get(t, TASK.get(t.split('.', 1)[1], t)) for t in tasks]
axA.set_yticks(y, labels)
for tick, t in zip(axA.get_yticklabels(), tasks):
    tick.set_color(st.AREA_COLOR.get(AREA[t.split(".")[0]], st.INK))
axA.set_xlim(50, 103)
axA.axvline(100, color=st.GRAY, lw=0.8, ls=(0, (4, 2)), zorder=0)
axA.set_xlabel("% of best open model")
axA.tick_params(axis="y", length=0)
h = [axA.scatter([], [], s=26, color=st.GRAY_DARK, label="fits 16 GB"),
     axA.scatter([], [], s=22, facecolor="white", edgecolor=st.GRAY_DARK, label="fits 8 GB"),
     axA.scatter([], [], s=24, marker="D", facecolor="none", edgecolor=st.INK, lw=0.7, label="commercial, 16 GB")]
axA.legend(handles=h, loc="lower center", bbox_to_anchor=(0.45, 1.0), ncol=3, fontsize=st.LEGEND - 1,
           handletextpad=0.2, columnspacing=0.8, borderaxespad=0.1)

# B: size-equivalent of one year of releases per metric (log scale), with 95% interval; no-gain metrics marked
SCAL = [("lmarenatext", "Chat arena", "text"), ("ifeval", "Instruction following", "text"),
        ("gpqadiamond", "Graduate reasoning", "text"), ("mmmuval", "MMMU", "vision"),
        ("mathvista", "MathVista", "vision"), ("mtebmean", "MTEB", "retrieval")]
NOGAIN = [("ImageNet", "vision"), ("LibriSpeech", "speech"), ("BigCodeBench", "text")]
rows = [(lab, a, float(vals[f"x.scal.{k}.equiv"]), float(vals[f"x.scal.{k}.equiv.lo"]),
         float(vals[f"x.scal.{k}.equiv.hi"])) for k, lab, a in SCAL if f"x.scal.{k}.equiv" in vals]
rows.sort(key=lambda r: r[2])
yb = np.arange(len(rows) + len(NOGAIN))
for yi, (lab, a, m, lo, hi) in zip(yb[len(NOGAIN):], rows):
    col = st.AREA_COLOR.get(a, st.GRAY)
    axB.plot([lo, hi], [yi, yi], color=col, lw=1.4, solid_capstyle="butt")
    axB.scatter(m, yi, s=26, color=col, zorder=3)
for yi, (lab, a) in zip(yb[:len(NOGAIN)], NOGAIN):
    axB.scatter(1, yi, s=26, marker="x", color=st.AREA_COLOR.get(a, st.GRAY), zorder=3)
axB.set_yticks(yb, [n + " (no gain)" for n, _ in NOGAIN] + [r[0] for r in rows])
for tick, a in zip(axB.get_yticklabels(), [a for _, a in NOGAIN] + [r[1] for r in rows]):
    tick.set_color(st.AREA_COLOR.get(a, st.INK))
axB.set_xscale("log")
axB.axvline(1, color=st.GRAY, lw=0.8, ls=(0, (4, 2)))
axB.set_xlabel("Parameters worth one year of releases (\u00d7)")
axB.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:g}"))
axB.tick_params(axis="y", length=0)

# C: how long a model stays the best that fits 16 GB (completed spells) and how long current leaders have held
done, cur = ten["fit"]["done"], ten["fit"]["current"]
bins = np.arange(0, 26, 2)
axC.hist(done, bins=bins, color=st.RED, alpha=0.9, label=f"replaced (n={len(done)})")
axC.hist(cur, bins=bins, histtype="step", color=st.GRAY_DARK, lw=1.2, hatch="////", label=f"still on top (n={len(cur)})")
axC.set_xlabel("Months as best model that fits 16 GB")
axC.set_ylabel("Metric leaders")
axC.legend(fontsize=st.LEGEND - 1, loc="upper center", bbox_to_anchor=(0.42, 1.02))

st.panel_labels([axA, axB, axC])
out = GEN / "fig_nmi_overview.pdf"
fig.savefig(out)
fig.savefig(out.with_suffix(".png"), dpi=150)
print("wrote", out)
