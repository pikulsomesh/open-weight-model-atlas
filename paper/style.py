"""One figure style for every figure the project publishes (paper, arXiv, site exports).

Rules (owner, 2026-11-30; mirrored in docs/figure_guide.md):
  * seaborn, one palette for everything: the atlas palette below (red / gray / blue).
    It is not a colorblind-safe set, so colour is always paired with a second channel
    (marker, line style, hatch or a direct label) and figures are checked in grayscale.
  * Font: Helvetica Neue -> Helvetica -> Arial -> Liberation Sans
    (Liberation Sans is the Arial-metric fallback installed in CI). The font actually used is logged.
  * Print sizes: tick labels 9 pt, axis labels 11 pt, legend 9 pt, panel labels 11 pt bold.
  * Panel labels: bold uppercase A, B, C (no parentheses) at the top-left corner of each panel.
  * Designed at final print size: COL = 3.25 in (one ICML column), FULL = 6.75 in (two).
  * Fixed colour per area and per license tier across every figure; evidence level is
    shown by marker fill (MEASURED filled, PUBLISHED open, ESTIMATED never in main figures).
  * Text uses the PDF core font Helvetica (pdf.use14corefonts), so the paper PDF carries Type-1 fonts only (ICML rule).

Usage:
    from style import apply, AREA_COLOR, panel_labels, COL, FULL
    apply()
"""
from __future__ import annotations

import sys

COL, FULL = 3.25, 6.75          # inches
TICK, LABEL, LEGEND, PANEL = 9, 11, 9, 11
FONT_PREFERENCE = ["Helvetica Neue", "Helvetica", "Arial", "Liberation Sans"]  # TrueType only: Type 42 embedding

AREA_ORDER = ["text", "speech", "vision", "image_generation", "retrieval", "video", "audio", "multimodal"]
AREA_LABEL = {"text": "Text", "speech": "Speech", "vision": "Vision", "image_generation": "Image gen.",
              "retrieval": "Retrieval", "video": "Video", "audio": "Audio", "multimodal": "Multimodal"}
TIER_ORDER = ["A", "B", "C", "D", "E"]
TIER_LABEL = {"A": "A permissive", "B": "B conditions", "C": "C copyleft", "D": "D non-comm.", "E": "E unclear"}
# Atlas palette (owner, 2026-11-30). Red = the measured edge set (hero), blue = reference
# ceilings and contrast, grays = context.
RED, RED_DARK, RED_LIGHT = "#A31F34", "#750014", "#D88A96"
GRAY_DARK, GRAY, GRAY_LIGHT, GRAY_BG = "#4B4B4B", "#8A8B8C", "#C2C0BF", "#EDEDED"
BLUE, BLUE_LIGHT = "#1F5A96", "#8FB3D9"
CATEGORICAL = [RED, BLUE, GRAY_DARK, RED_LIGHT, BLUE_LIGHT, GRAY, RED_DARK, GRAY_LIGHT]
GREY = GRAY           # cut-offs, references, frontier lines
INK = "#222222"

_CB = None
FONT_USED = None


def palette():
    """Categorical order: red, blue, gray_dark, red_light, blue_light, gray, red_dark, gray_light."""
    return list(CATEGORICAL)


def seq_cmap():
    """Sequential magnitude map: light gray -> light red -> red -> dark red."""
    from matplotlib.colors import LinearSegmentedColormap
    return LinearSegmentedColormap.from_list("atlas_seq", [GRAY_BG, RED_LIGHT, RED, RED_DARK])


def div_cmap():
    """Diverging map with a neutral midpoint: blue -> gray -> red."""
    from matplotlib.colors import LinearSegmentedColormap
    return LinearSegmentedColormap.from_list("atlas_div", [BLUE, BLUE_LIGHT, GRAY_BG, RED_LIGHT, RED])


def _colors():
    # areas take the categorical order; markers and line styles carry identity in grayscale
    area = dict(zip(AREA_ORDER, CATEGORICAL))
    # license tiers: diverging, permissive (blue) -> restrictive (red); E unclear in gray; hatches for grayscale
    tier = {"A": BLUE, "B": BLUE_LIGHT, "C": RED_LIGHT, "D": RED, "E": GRAY}
    return area, tier


AREA_COLOR, TIER_COLOR = {}, {}
AREA_MARKER = dict(zip(AREA_ORDER, ["o", "s", "^", "D", "v", "P", "X", "*"]))
AREA_LS = dict(zip(AREA_ORDER, ["-", "--", ":", "-.", (0, (5, 1, 1, 1, 1, 1)), (0, (1, 1)), (0, (8, 2)), "-"]))
TIER_HATCH = {"A": "", "B": "", "C": "", "D": "////", "E": "...."}


def pick_font():
    from matplotlib import font_manager as fm
    have = {f.name for f in fm.fontManager.ttflist}
    for name in FONT_PREFERENCE:
        if name in have:
            return name
    return "DejaVu Sans"


def apply():
    """Set the global style. Call once before plotting."""
    global FONT_USED
    import matplotlib
    matplotlib.use("Agg")
    import seaborn as sns
    FONT_USED = "Helvetica"  # PDF core font, Type 1 after pdflatex; matches the Helvetica/Arial rule
    sns.set_theme(context="paper", style="ticks", palette=CATEGORICAL, font=FONT_USED, rc={
        "font.size": TICK, "axes.labelsize": LABEL, "axes.titlesize": LABEL, "xtick.labelsize": TICK,
        "ytick.labelsize": TICK, "legend.fontsize": LEGEND, "legend.title_fontsize": LEGEND,
        "axes.linewidth": 0.8, "xtick.major.width": 0.8, "ytick.major.width": 0.8,
        "xtick.major.size": 3, "ytick.major.size": 3, "lines.linewidth": 1.5, "lines.markersize": 5,
        "axes.spines.top": False, "axes.spines.right": False, "axes.grid": False,
        # ICML asks for Type-1 fonts only: write text with the PDF core fonts (Helvetica metrics);
        # pdflatex embeds them as Type 1 (URW Nimbus Sans) when it includes the figure.
        "pdf.use14corefonts": True, "pdf.fonttype": 42, "ps.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
        "savefig.dpi": 300, "legend.frameon": False, "axes.titleweight": "normal",
        "hatch.linewidth": 0.6,
    })
    a, t = _colors()
    AREA_COLOR.update(a)
    TIER_COLOR.update(t)
    if FONT_USED not in FONT_PREFERENCE[:2]:
        print(f"[style] Helvetica not installed; using {FONT_USED}", file=sys.stderr)
    return FONT_USED


def panel_labels(axes, start=0):
    """Bold uppercase A, B, C... at the top-left corner of each panel's full rectangle (axes plus tick
    labels and axis labels), above the plot area, so every panel reads as one labelled block (owner,
    2026-11-30). The label is a left-aligned axes title, so constrained layout reserves room for it;
    it is then shifted left to the panel's outer edge. Call after everything else is drawn."""
    axes = list(axes)
    if not axes:
        return
    fig = axes[0].figure
    titles = [ax.set_title(chr(65 + start + i), loc="left", fontsize=PANEL, fontweight="bold", color=INK, pad=4)
              for i, ax in enumerate(axes)]
    fig.canvas.draw()                       # resolve layout before measuring
    r = fig.canvas.get_renderer()
    for ax, t in zip(axes, titles):
        t.set_visible(False)
        x0 = ax.get_tightbbox(r).x0         # display coords, without the label itself
        t.set_visible(True)
        t.set_x(ax.transAxes.inverted().transform((x0, 0))[0])
        t.set_ha("left")


def cutoff(ax, x, label=None, axis="x"):
    """The 4B edge cut-off (or any threshold): grey dashed line."""
    (ax.axvline if axis == "x" else ax.axhline)(x, color=GREY, linewidth=0.9, linestyle=(0, (4, 2)), zorder=1)
    if label:
        ax.text(x, 1.0, label, transform=ax.get_xaxis_transform(), ha="center", va="bottom", fontsize=TICK - 1,
                color=GREY)


def watermark(fig, on, text="FIXTURE DATA - NOT RESULTS"):
    if on:
        fig.text(0.5, 0.5, text, ha="center", va="center", fontsize=20, color=RED, alpha=0.18,
                 rotation=18, fontweight="bold")
