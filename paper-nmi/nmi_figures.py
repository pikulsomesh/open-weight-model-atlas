"""Figures of the NMI paper that the data-paper build does not draw.

fig_nmi_overview: per-metric lower and upper bounds of the best fitting model on the 16 GB CPU tier (<=10B cap and fit
alone; arena reported apart as an expected win rate), how fast small
models improve, and how long a leader lasts. Inputs: paper-nmi/generated/nmi_bounds.json (paper-nmi/reach_bounds.py),
paper-nmi/generated/nmi_tenure.json (the replay under the NMI rules, from the --nmi-rules run of
paper-dmlr/dmlr_figures.py), and paper-dmlr/generated/numbers.tex (x.scal.* keys). Style: paper/style.py (atlas palette, Helvetica, panel letters).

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
ten = json.loads((HERE / "generated" / "nmi_tenure.json").read_text())   # NMI rules (build_all.sh)

AREA = {"text": "text", "speech": "speech", "vision": "vision", "imagegen": "image_generation",
        "retrieval": "retrieval", "video": "video", "audio": "audio", "multimodal": "multimodal"}
TASK = {"chat": "chat", "coding": "coding", "long_context": "long context", "reasoning": "reasoning",
        "asr": "speech recognition", "tts": "text-to-speech", "s2s": "speech-to-speech",
        "voice_cloning": "voice cloning", "vqa": "visual QA", "ocr_document": "OCR / documents",
        "classification_detection": "classify / detect", "segmentation": "segmentation",
        "t2i": "text-to-image", "editing": "image editing", "t2v": "text-to-video", "i2v": "image-to-video",
        "understanding": "understanding", "embeddings": "embeddings", "reranking": "reranking",
        "music_gen": "music generation", "generalist": "any-to-any"}

ALLB = json.loads((HERE / "generated" / "nmi_bounds.json").read_text())
ARENA = next((r for r in ALLB if r["scale"] == "win_rate_pct"), None)
# ratio metrics only: the arena is a rating (expected win rate) and is reported apart, not on this axis
bounds = [r for r in ALLB if r["scale"] == "ratio_pct" and (r["upper"] is not None or r["fit_upper"] is not None)]
bounds.sort(key=lambda r: (st.AREA_ORDER.index(r["area"]), -(r["upper"] or r["fit_upper"]), -(r["lower"] or 0)))

fig = plt.figure(figsize=(st.FULL, 6.4), layout="constrained")
gs = fig.add_gridspec(2, 2, width_ratios=[1.0, 1.0], height_ratios=[1.15, 1.0])
axA = fig.add_subplot(gs[:, 0])
axB = fig.add_subplot(gs[0, 1])
axC = fig.add_subplot(gs[1, 1])

# A: per primary metric on the 16 GB CPU tier. Bar from lower to upper bound under the <=10B cap, circle at the cap
# upper bound (filled: genuine comparison under the cap; light: a model > 10B is scored but a model of at most 10B is
# the reference; open: no model > 10B scored). Diamond: upper bound when fitting alone decides (any size), drawn where
# it differs from the cap value. Long-context metrics are fitted at 128k tokens; only task-capable files count.
LAB = {"Intell. WER": "TTS WER", "UTMOS": "TTS UTMOS", "Clone WER": "clone WER", "Speaker sim.": "clone similarity",
       "CLAP": "MusicCaps CLAP", "MMAU": "MMAU", "nDCG@10": "rerank nDCG@10", "MTEB mean": "MTEB",
       "CLIPScore": "T2I CLIPScore", "MagicBrush DINO": "MagicBrush", "VBench": "VBench T2V",
       "COCO box mIoU": "COCO mIoU", "ADE20K mIoU": "ADE20K mIoU", "LibriSpeech WER": "LibriSpeech",
       "ImageNet top-1": "ImageNet", "GPQA Diamond": "GPQA", "RULER 128k": "RULER (128k ctx)"}
y = np.arange(len(bounds))[::-1]
for yi, r in zip(y, bounds):
    col = st.AREA_COLOR.get(r["area"], st.GRAY)
    lo, up = r["lower"], r["upper"]
    if up is not None:
        if lo is not None and up - lo > 0.05:
            axA.plot([lo, up], [yi, yi], color=col, lw=2.2, alpha=0.45, solid_capstyle="butt", zorder=2)
        elif lo is None:   # no original fits: only the upper bound exists
            axA.plot([up - 4, up], [yi, yi], color=col, lw=0.9, ls=(0, (1, 1)), zorder=1)
        if r["genuine"]:
            fc = col
        elif r["reference_limited"]:
            fc = "white"
        else:
            fc = (*plt.matplotlib.colors.to_rgb(col), 0.3)
        axA.scatter(up, yi, s=30, facecolor=fc, edgecolor=col, lw=1.1, zorder=4)
    fu = r["fit_upper"]
    if fu is not None and (up is None or abs(fu - up) >= 0.5):
        axA.scatter(fu, yi, s=26, marker="D", facecolor="white", edgecolor=st.GRAY_DARK, lw=1.0, zorder=5)
        if up is not None:
            axA.plot([up, fu], [yi, yi], color=st.GRAY_DARK, lw=0.6, zorder=3)
labels = [LAB.get(r["metric_label"], r["metric_label"]) + ("*" if r["fit_genuine"] and not r["genuine"] else "")
          for r in bounds]
axA.set_yticks(y, labels)
for tick, r in zip(axA.get_yticklabels(), bounds):
    tick.set_color(st.AREA_COLOR.get(r["area"], st.INK))
axA.set_ylim(-0.7, len(bounds) - 0.3)
axA.set_xlim(50, 102)
axA.axvline(100, color=st.GRAY, lw=0.8, ls=(0, (4, 2)), zorder=0)
axA.set_xlabel("% of best open model (16 GB CPU)")
axA.tick_params(axis="y", length=0)
h = [axA.scatter([], [], s=30, color=st.GRAY_DARK, label="\u226410B cap: genuine"),
     axA.scatter([], [], s=30, facecolor=(0.29, 0.29, 0.29, 0.3), edgecolor=st.GRAY_DARK, lw=1.1,
                 label=">10B scored,\nsmaller is best"),
     axA.scatter([], [], s=30, facecolor="white", edgecolor=st.GRAY_DARK, lw=1.1, label="no >10B scored"),
     plt.Line2D([], [], color=st.GRAY_DARK, lw=2.2, alpha=0.45, label="lower to\nupper bound"),
     axA.scatter([], [], s=26, marker="D", facecolor="white", edgecolor=st.GRAY_DARK, lw=1.0,
                 label="upper, fit alone\n(any size)")]
if ARENA is not None and ARENA["upper"] is not None:   # a rating: reported apart, on the win-rate scale
    h.append(plt.Line2D([], [], color="none", label="Text arena\n(not shown):\nexpected win\nrate vs. ref.\n"
                        f"{ARENA['upper']:.0f}% (\u226410B),\n{ARENA['fit_upper']:.0f}% (fit alone);\n50% = parity"))
h.append(plt.Line2D([], [], color="none", label="*: genuine only\nunder fit alone"))
axA.legend(handles=h, loc="upper left", bbox_to_anchor=(0.0, 0.555), ncol=1, fontsize=st.LEGEND - 1,
           handletextpad=0.3, borderaxespad=0.2, frameon=False)

# B: size-equivalent of one year of releases per metric (log scale), with 95% interval; no-gain metrics marked
SCAL = [("lmarenatext", "Chat arena", "text"), ("ifeval", "Instruction following", "text"),
        ("gpqadiamond", "Graduate reasoning", "text"), ("mmmuval", "MMMU", "vision"),
        ("mathvista", "MathVista", "vision"), ("mtebmean", "MTEB", "retrieval")]
NOGAIN = [("ImageNet", "vision"), ("LibriSpeech", "speech"), ("BigCodeBench", "text")]
rows = [(lab, a, float(vals[f"x.scal.{k}.equiv"]), float(vals[f"x.scal.{k}.equiv.lo"]),
         float(vals[f"x.scal.{k}.equiv.hi"])) for k, lab, a in SCAL if f"x.scal.{k}.equiv" in vals]
rows.sort(key=lambda r: r[2])
yb = np.arange(len(rows) + len(NOGAIN))
UNDET = 10.0   # 95% interval spans more than tenfold: factor not determined
for yi, (lab, a, m, lo, hi) in zip(yb[len(NOGAIN):], rows):
    col = st.GRAY_LIGHT if hi / lo > UNDET else st.AREA_COLOR.get(a, st.GRAY)
    axB.plot([lo, hi], [yi, yi], color=col, lw=1.4, solid_capstyle="butt")
    axB.scatter(m, yi, s=26, color=col, zorder=3)
for yi, (lab, a) in zip(yb[:len(NOGAIN)], NOGAIN):
    axB.scatter(1, yi, s=26, marker="x", color=st.AREA_COLOR.get(a, st.GRAY), zorder=3)
axB.set_yticks(yb, [n + " (no gain)" for n, _ in NOGAIN] + [r[0] for r in rows])
for tick, a, und in zip(axB.get_yticklabels(), [a for _, a in NOGAIN] + [r[1] for r in rows],
                        [False] * len(NOGAIN) + [r[4] / r[3] > UNDET for r in rows]):
    tick.set_color(st.GRAY if und else st.AREA_COLOR.get(a, st.INK))
hb = [axB.scatter([], [], s=26, color=st.GRAY_LIGHT, label="not determined\n(95% interval >10\u00d7)")]
axB.legend(handles=hb, loc="lower right", fontsize=st.LEGEND - 1, handletextpad=0.2, borderaxespad=0.2,
           frameon=False)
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
