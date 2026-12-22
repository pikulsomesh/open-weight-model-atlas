"""Figures from results.json and the CSV tables of findings.py. Usage: python3 figures.py"""
import json
from pathlib import Path
import numpy as np, pandas as pd
import style as st
st.apply()
import matplotlib.pyplot as plt
D = Path(__file__).parent
R = json.load(open(D / "results.json"))
RED, BLUE, GD, GR, GL = st.RED, st.BLUE, st.GRAY_DARK, st.GRAY, st.GRAY_LIGHT


def save(fig, name):
    for e in ("pdf", "png"): fig.savefig(D / f"{name}.{e}")
    plt.close(fig)


# ---- Figure 1: the top of the ranking
fig, ax = plt.subplots(2, 2, figsize=(st.FULL, 5.6), layout="constrained")
a = ax[0, 0]; d = pd.read_csv(D / "asr_models.csv", index_col=0).head(12)[::-1]
y = np.arange(len(d)); a.barh(y, d.wer_own, color=RED, label="its own errors")
a.barh(y, d.wer - d.wer_own, left=d.wer_own, color=GL, hatch="////", edgecolor="white", lw=0, label="same wrong text as two\nother model types")
a.set_yticks(y, [i.split("/")[1].split("::")[0].replace("Pathumma-whisper-th-large-v3", "Pathumma-large-v3").replace("wav2vec2-large-960h-lv60-self", "wav2vec2-lv60-self").replace("granite-speech-3.3-2b", "granite-speech-2b") for i in d.index])
a.set_xlabel("Word error rate (%)"); a.set_xlim(0, 2); a.set_ylim(-.6, 15.2); a.legend(loc="upper left", handlelength=1.2, borderaxespad=0)
a = ax[0, 1]; T = R["ties"]; short = {"Speech recognition": "Speech\nrecognition", "Reranking": "Reranking", "Promptable segmentation": "Promptable\nsegmentation", "Scene segmentation": "Scene\nsegmentation"}
for k, (n, t) in enumerate(list(T.items())[::-1]):
    b, s = t["best_params"] / 1e6, t["smallest_params"] / 1e6
    a.plot([s, b], [k, k], color=GR, lw=1.2, zorder=1); a.scatter(b, k, color=BLUE, marker="s", s=34, zorder=2, label="best score" if not k else None); a.scatter(s, k, color=RED, s=38, zorder=3, label="smallest tied model" if not k else None)
    a.text(max(b, s) * 1.35, k, f"{t['ratio']:.1f}x", va="center", fontsize=9)
a.set_yticks(range(4), [short[n] for n in list(T)[::-1]]); a.set_xscale("log"); a.set_xlim(50, 9000); a.set_xticks([100, 1000], ["100", "1,000"]); a.minorticks_off(); a.set_ylim(-.5, 4.3); a.set_xlabel("Parameters (million, log scale)"); a.legend(loc="upper left", ncol=2, columnspacing=.8, handletextpad=.2, borderaxespad=0)
a = ax[1, 0]; f = pd.read_csv(D / "few_items.csv")
for (n, g), c, m, l in zip(f.groupby("task", sort=False), (RED, BLUE, GD, GR), "osD^", ("-", "--", ":", "-.")): a.plot(g["items"], g.closed * 100, color=c, marker=m, ls=l, label=n)
a.set_xscale("log"); a.set_xticks([10, 25, 50, 100, 250], [10, 25, 50, 100, 250]); a.minorticks_off(); a.set_ylim(0, 100); a.set_xlabel("Test items used to choose"); a.set_ylabel("Gap to the best closed (%)"); a.legend(loc="lower right", borderaxespad=0)
a = ax[1, 1]; p = pd.read_csv(D / "agreement_pairs.csv")
for s, c, m, l in ((True, BLUE, "s", "same type"), (False, RED, "o", "different types")):
    g = p[p.same == s]; a.scatter(g.agree * 100, g.wer_agree, s=7, color=c, marker=m, alpha=.35, lw=0)
    q = g.assign(b=pd.cut(g.agree, np.arange(.3, 1.01, .1))).groupby("b", observed=True).agg(x=("agree", "mean"), y=("wer_agree", "median"), n=("i", "size")).query("n>=10"); a.plot(q.x * 100, q.y, color=c, marker=m, ls="-" if c == RED else "--", label=l)
a.set_ylim(0, 2.9); a.set_xlabel("Transcripts on which two models agree (%)"); a.set_ylabel("Error rate where they agree (%)"); a.legend(loc="upper right", title="Two models of")
st.panel_labels(ax.flat); save(fig, "fig_top_of_ranking")

# ---- Figure 2: evidence by use, int8, size as a speed label
fig, ax = plt.subplots(1, 3, figsize=(st.FULL, 3.1), layout="constrained")
a = ax[0]; C = R["coverage"]["by_area"]; o = sorted((k for k in C if C[k]["n"] >= 100), key=lambda k: C[k]["downloads"]); rows = [(st.AREA_LABEL[k], C[k]["model"], C[k]["downloads"]) for k in o] + [("All", R["coverage"]["by_model"], R["coverage"]["by_downloads"])]
for k, (n, m, w) in enumerate(rows):
    a.plot([m * 100, w * 100], [k, k], color=GR, lw=1.2, zorder=1); a.scatter(m * 100, k, color=BLUE, marker="s", s=28, zorder=2, label="of models" if not k else None); a.scatter(w * 100, k, color=RED, s=32, zorder=2, label="of downloads" if not k else None)
a.set_yticks(range(len(rows)), [r[0] for r in rows]); a.set_xlim(0, 100); a.set_ylim(-.5, len(rows) + .9); a.set_xlabel("Share with a score (%)"); a.legend(loc="upper left", ncol=1, handletextpad=.2, borderaxespad=0)
a = ax[1]; s = pd.read_csv(D / "int8_speed.csv"); L = [("full", None, "embed", "Embeddings"), ("full", None, "rerank", "Reranking"), ("full", None, "asr", "Speech\nrecognition"), ("full", None, "vision", "Vision"), ("full", None, "tts", "Text to\nspeech"), ("half", True, None, "Stored at\n16 bits, AMX")]
g = [s[(s.stored == q) & ((s.amx == x) if x is not None else True) & ((s.task == t) if t else True)].groupby("model_id").r.median().values for q, x, t, _ in L]
bp = a.boxplot(g[::-1], orientation="horizontal", whis=(10, 90), showfliers=False, widths=.55, patch_artist=True, medianprops=dict(color="black", lw=1.4))
for k, b in enumerate(bp["boxes"]): b.set(facecolor=BLUE if k == 0 else RED, edgecolor="none")
a.axvline(1, color=GR, lw=.9, ls=(0, (4, 2)), zorder=0); a.set_xscale("log"); a.set_xticks([.5, 1, 2, 4], ["0.5", "1", "2", "4"]); a.minorticks_off(); a.set_yticks(range(1, 7), [l[3] for l in L[::-1]]); a.set_xlabel("Speed with int8 (times)")
a = ax[2]; Z = R["size_speed"]; o = sorted(Z, key=lambda k: -Z[k]["spread80"])
for k, n in enumerate(o):
    z = Z[n]; c, m = (BLUE, "s") if n == "Language models" else (RED, "o"); a.plot(z["spread80_ci"], [k, k], color=c, lw=1.5); a.scatter(z["spread80"], k, color=c, marker=m, s=32, zorder=3)
a.set_yticks(range(len(o)), [n.replace("Image classification", "Image class.").replace("Speech recognition", "Speech\nrecognition").replace("Language models", "Language") for n in o]); a.set_xlim(1, 7.5); a.set_xlabel("Speed range at equal\nsize (times)")
st.panel_labels(ax); save(fig, "fig_use_speed")
