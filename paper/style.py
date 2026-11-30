"""One figure style for every figure the project publishes (paper, arXiv, site exports).

Rules (owner, 2026-11-30; mirrored in docs/figure_guide.md):
  * seaborn, one palette for everything: seaborn "colorblind".
  * Font: Helvetica Neue -> Helvetica -> Arial -> Liberation Sans
    (Liberation Sans is the Arial-metric fallback installed in CI). The font actually used is logged.
  * Print sizes: tick labels 9 pt, axis labels 11 pt, legend 9 pt, panel labels 11 pt bold.
  * Designed at final print size: COL = 3.25 in (one ICML column), FULL = 6.75 in (two).
  * Fixed colour per area and per license tier across every figure; evidence level is
    shown by marker fill (MEASURED filled, PUBLISHED open, ESTIMATED never in main figures).
  * Fonts embedded as TrueType (pdf.fonttype 42).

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
GREY = "#949494"      # colorblind palette grey: cut-offs, references, frontier lines
INK = "#222222"

_CB = None
FONT_USED = None


def palette():
    global _CB
    if _CB is None:
        import seaborn as sns
        _CB = sns.color_palette("colorblind").as_hex()
    return _CB


def _colors():
    cb = palette()
    # colorblind: 0 blue, 1 orange, 2 green, 3 vermillion, 4 pink, 5 brown, 6 light pink, 7 grey, 8 yellow, 9 sky
    area = dict(zip(AREA_ORDER, [cb[0], cb[1], cb[2], cb[4], cb[5], cb[9], cb[8], cb[3]]))
    # license tiers: ordinal, permissive -> restrictive, E in grey
    tier = {"A": cb[2], "B": cb[9], "C": cb[8], "D": cb[3], "E": cb[7]}
    return area, tier


AREA_COLOR, TIER_COLOR = {}, {}
AREA_MARKER = dict(zip(AREA_ORDER, ["o", "s", "^", "D", "v", "P", "X", "*"]))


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
    FONT_USED = pick_font()
    sns.set_theme(context="paper", style="ticks", palette="colorblind", font=FONT_USED, rc={
        "font.size": TICK, "axes.labelsize": LABEL, "axes.titlesize": LABEL, "xtick.labelsize": TICK,
        "ytick.labelsize": TICK, "legend.fontsize": LEGEND, "legend.title_fontsize": LEGEND,
        "axes.linewidth": 0.8, "xtick.major.width": 0.8, "ytick.major.width": 0.8,
        "xtick.major.size": 3, "ytick.major.size": 3, "lines.linewidth": 1.5, "lines.markersize": 5,
        "axes.spines.top": False, "axes.spines.right": False, "axes.grid": False,
        "pdf.fonttype": 42, "ps.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
        "savefig.dpi": 300, "legend.frameon": False, "axes.titleweight": "normal",
    })
    a, t = _colors()
    AREA_COLOR.update(a)
    TIER_COLOR.update(t)
    if FONT_USED not in FONT_PREFERENCE[:2]:
        print(f"[style] Helvetica not installed; using {FONT_USED}", file=sys.stderr)
    return FONT_USED


def panel_labels(axes, x=-0.02, y=1.02):
    """(a), (b), ... in the top-left corner of each axis, outside the plot area."""
    for i, ax in enumerate(axes):
        ax.text(x, y, f"({chr(97 + i)})", transform=ax.transAxes, fontsize=PANEL, fontweight="bold",
                ha="right", va="bottom", color=INK)


def cutoff(ax, x, label=None, axis="x"):
    """The 4B edge cut-off (or any threshold): grey dashed line."""
    (ax.axvline if axis == "x" else ax.axhline)(x, color=GREY, linewidth=0.9, linestyle=(0, (4, 2)), zorder=1)
    if label:
        ax.text(x, 1.0, label, transform=ax.get_xaxis_transform(), ha="center", va="bottom", fontsize=TICK - 1,
                color=GREY)


def watermark(fig, on, text="FIXTURE DATA - NOT RESULTS"):
    if on:
        fig.text(0.5, 0.5, text, ha="center", va="center", fontsize=20, color="#d55e00", alpha=0.22,
                 rotation=18, fontweight="bold")
