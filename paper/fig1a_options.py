"""Figure 1A alternatives (author review, 2026-12-13): a schematic of how the atlas is built, with the sources it
reads, the steps that run one after another, and the per-model steps that run in parallel (dotted box).

Reads every number from paper/generated/numbers.tex (run figures.py first). Writes
paper/generated/fig1a_option_{1,2,3}.png/.pdf. Not part of the paper build until one option is chosen."""
import re
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle

import style as st

HERE = Path(__file__).resolve().parent
OUT = HERE / "generated"
W = 6.75  # full ICML text width, inches


def numbers():
    txt = (OUT / "numbers.tex").read_text()
    return {k: v.replace("\\%", "%").replace("\\_", "_") for k, v in re.findall(r"\\AtlasSet\{([^}]*)\}\{([^}]*)\}", txt)}


N = numbers()
FS, FS_S, FS_H = 7, 6, 7.5   # body, small, header (pt)


def box(ax, x, y, w, h, title, lines=(), fc="white", ec=None, ls="-", lw=0.8, tc=None, title_fs=FS_H, line_fs=FS_S,
        align="left"):
    ec = ec or st.GRAY_DARK
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.03", fc=fc, ec=ec, lw=lw, ls=ls))
    pad = 0.06
    tx = x + pad if align == "left" else x + w / 2
    ha = "left" if align == "left" else "center"
    ax.text(tx, y + h - pad, title, ha=ha, va="top", fontsize=title_fs, fontweight="bold", color=tc or st.INK)
    yy = y + h - pad - title_fs / 72 * 1.35
    for ln in lines:
        ax.text(tx, yy, ln, ha=ha, va="top", fontsize=line_fs, color=st.INK)
        yy -= line_fs / 72 * 1.3


def arrow(ax, x0, y0, x1, y1, color=None):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=7, lw=0.9,
                                 color=color or st.GRAY_DARK, shrinkA=0, shrinkB=0))


def tag(ax, x, y, text, color):
    """Evidence-level tag: a small filled label (MEASURED red, PUBLISHED blue, PREDICTED gray)."""
    ax.text(x, y, text, ha="left", va="center", fontsize=5.6, color="white", fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.15,rounding_size=0.08", fc=color, ec="none"))


def canvas(h):
    fig = plt.figure(figsize=(W, h))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(0, h)
    ax.axis("off")
    ax.text(0.02, h - 0.02, "A", ha="left", va="top", fontsize=st.PANEL, fontweight="bold", color=st.INK)
    return fig, ax


def check_overlap(fig, ax, name):
    """Fail if any two text labels overlap or a label leaves the canvas."""
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    bbs = [(t.get_text(), t.get_window_extent(r)) for t in ax.texts if t.get_text().strip()]
    W_, H_ = fig.bbox.width, fig.bbox.height
    bad = [t for t, b in bbs if b.x0 < 0 or b.y0 < 0 or b.x1 > W_ + 0.5 or b.y1 > H_ + 0.5]
    for i in range(len(bbs)):
        for j in range(i + 1, len(bbs)):
            a, b = bbs[i][1], bbs[j][1]
            if a.x0 < b.x1 - 0.5 and b.x0 < a.x1 - 0.5 and a.y0 < b.y1 - 0.5 and b.y0 < a.y1 - 0.5:
                bad.append(f"{bbs[i][0]!r} x {bbs[j][0]!r}")
    if bad:
        print(f"{name}: OVERLAPS {bad}")
    return not bad


def save(fig, ax, name):
    ok = check_overlap(fig, ax, name)
    fig.savefig(OUT / f"{name}.{EXT}", dpi=300)
    plt.close(fig)
    if EXT == "png":
        print(f"wrote {name} ({'no overlaps' if ok else 'overlaps'})")


EXT = "png"


# ----------------------------------------------------------------------------- option 1: pipeline with parallel box
def option1():
    h = 1.95
    fig, ax = canvas(h)
    y0, bh = 0.05, 1.62
    G = 0.12
    # 1 sources
    box(ax, 0.05, y0, 1.3, bh, "Sources", [
        "Hugging Face Hub API", "  repos, files, license tags,", "  downloads, dates",
        "Public leaderboards", "  LMArena, Epoch AI, MTEB,", "  Open ASR, OpenCompass, …",
        "Model cards", "  scores, sizes"], fc=st.GRAY_BG, ec=st.GRAY)
    arrow(ax, 1.35, y0 + bh / 2, 1.35 + G, y0 + bh / 2)
    # 2 catalog
    box(ax, 1.35 + G, y0, 1.05, bh, "Catalog", [
        f"match names to repos", f"classify into {N['subareas.v1']} tasks",
        f"{N['models.total']} models:", f"  {N['edge.models']} edge (≤10B)", f"  {N['models.reference']} reference",
        f"{N['catalog.variants']} variants", "  (originals + quantized)"])
    arrow(ax, 2.52, y0 + bh / 2, 2.52 + G, y0 + bh / 2)
    # 3 parallel per-model steps
    px, pw = 2.52 + G, 2.25
    ax.add_patch(FancyBboxPatch((px, y0), pw, bh, boxstyle="round,pad=0,rounding_size=0.03", fc="none",
                                ec=st.GRAY_DARK, lw=0.9, ls=(0, (2, 2))))
    ax.text(px + pw / 2, y0 + bh - 0.05, "Per model, in parallel", ha="center", va="top", fontsize=FS_H,
            fontweight="bold", color=st.INK)
    rows = [("License tier A–E", f"rules on the license text; {N['license.audit.entries']} audited", "PUBLISHED", st.BLUE),
            ("Memory fit", f"{N['tiers.edge.n']} tiers: 1 measured, {N['tiers.edge.n.computed']} estimated", "PREDICTED", st.GRAY),
            ("Quality score", f"{N['edge.models.scored']} edge models: leaderboards, our harness", "PUBL.+MEAS.", st.GRAY_DARK),
            ("Speed, retention", f"{N['edge.models.measured']} / {N['retention.nmodels']} models, GitHub runners", "MEASURED", st.RED)]
    ry = y0 + bh - 0.27
    rh = (ry - y0 - 0.06 - 3 * 0.04) / 4
    for i, (t, sub, lev, c) in enumerate(rows):
        yy = ry - i * (rh + 0.04) - rh
        ax.add_patch(Rectangle((px + 0.07, yy), pw - 0.14, rh, fc="white", ec=st.GRAY_LIGHT, lw=0.6))
        ax.text(px + 0.12, yy + rh - 0.05, t, ha="left", va="top", fontsize=FS, fontweight="bold", color=st.INK)
        ax.text(px + 0.12, yy + 0.05, sub, ha="left", va="bottom", fontsize=FS_S - 0.6, color=st.INK)
        tag(ax, px + pw - 0.6, yy + rh - 0.09, lev, c)
    arrow(ax, px + pw, y0 + bh / 2, px + pw + G, y0 + bh / 2)
    # 4 normalize
    nx = px + pw + G
    box(ax, nx, y0, 0.82, bh, "Normalize", ["% of the best", "open model on", "the same", "benchmark,", "per task", "and tier"])
    arrow(ax, nx + 0.82, y0 + bh / 2, nx + 0.82 + G, y0 + bh / 2)
    box(ax, nx + 0.82 + G, y0, W - (nx + 0.82 + G) - 0.02, bh, "Release", ["monthly", "snapshot,", "website,", "local kit,", "Croissant"],
        fc=st.GRAY_BG, ec=st.GRAY)
    save(fig, ax, "fig1a_option_1")


# ----------------------------------------------------------------------------- option 2: inputs -> record -> outputs
def option2():
    h = 1.9
    fig, ax = canvas(h)
    # three input lanes on the left, each with its evidence level
    lanes = [("Hugging Face Hub", "repos, files, licenses, dates", st.BLUE, "PUBLISHED"),
             ("Leaderboards, model cards", "LMArena, Epoch AI, MTEB, Open ASR, …", st.BLUE, "PUBLISHED"),
             ("Our runs, GitHub runners", "quality harness, speed, retention", st.RED, "MEASURED"),
             ("Formulas", "memory need, speed from bandwidth", st.GRAY, "PREDICTED")]
    lx, lw_, lh = 0.25, 1.95, 0.34
    ys = [h - 0.18 - i * (lh + 0.06) - lh for i in range(len(lanes))]
    for (t, sub, c, lev), y in zip(lanes, ys):
        ax.add_patch(Rectangle((lx, y), 0.05, lh, fc=c, ec="none"))
        ax.add_patch(Rectangle((lx + 0.05, y), lw_ - 0.05, lh, fc=st.GRAY_BG, ec="none"))
        ax.text(lx + 0.11, y + lh - 0.05, t, ha="left", va="top", fontsize=FS, fontweight="bold", color=st.INK)
        ax.text(lx + 0.11, y + 0.05, sub, ha="left", va="bottom", fontsize=FS_S - 0.4, color=st.INK)
    # catalog/match step
    cx, cw = 2.45, 1.05
    cy, ch = ys[-1], ys[0] + lh - ys[-1]
    for y in ys:
        arrow(ax, lx + lw_, y + lh / 2, cx, y + lh / 2)
    box(ax, cx, cy, cw, ch, "Match and classify", [f"names → repos", f"{N['subareas.v1']} tasks", f"{N['areas.v1']} areas",
        "edge ≤10B or", "reference", f"(hand-checked:", f"{N['x.res.rows']} rows)"])
    # the record, with its parallel fields
    rx, rw = cx + cw + 0.15, 1.85
    arrow(ax, cx + cw, cy + ch / 2, rx, cy + ch / 2)
    ax.add_patch(FancyBboxPatch((rx, cy), rw, ch, boxstyle="round,pad=0,rounding_size=0.03", fc="none",
                                ec=st.GRAY_DARK, lw=0.9, ls=(0, (2, 2))))
    ax.text(rx + 0.07, cy + ch - 0.05, "One record = model × file", ha="left", va="top", fontsize=FS_H,
            fontweight="bold", color=st.INK)
    ax.text(rx + 0.07, cy + ch - 0.05 - FS_H / 72 * 1.3, "fields filled in parallel", ha="left", va="top",
            fontsize=FS_S, color=st.GRAY_DARK, style="italic")
    fields = [("license tier A–E", st.BLUE), ("score vs best open", st.BLUE), ("memory fit, 10 tiers", st.GRAY),
              ("speed per tier", st.RED), ("quality retained", st.RED)]
    for i, (f, c) in enumerate(fields):
        yy = cy + ch - 0.42 - i * 0.215
        ax.add_patch(Rectangle((rx + 0.08, yy - 0.07), 0.07, 0.14, fc=c, ec="none"))
        ax.text(rx + 0.2, yy, f, ha="left", va="center", fontsize=FS, color=st.INK)
    # outputs
    ox = rx + rw + 0.15
    arrow(ax, rx + rw, cy + ch / 2, ox, cy + ch / 2)
    box(ax, ox, cy, W - ox - 0.04, ch, "Monthly release", [f"{N['models.total']} models", f"  {N['edge.models']} edge",
        f"  {N['models.reference']} ref.", f"{N['catalog.variants']} files", f"{N['edge.models.scored']} edge scored",
        f"{N['edge.models.measured']} speed-timed", "site, kit, Croissant"], fc=st.GRAY_BG, ec=st.GRAY)
    # legend for the evidence colours
    lgx = 0.25
    for i, (lev, c) in enumerate((("MEASURED", st.RED), ("PUBLISHED", st.BLUE), ("PREDICTED", st.GRAY))):
        tag(ax, lgx + i * 0.78, 0.07, lev, c)
    save(fig, ax, "fig1a_option_2")


# ----------------------------------------------------------------------------- option 3: sources + count funnel
def option3():
    h = 1.85
    fig, ax = canvas(h)
    # sources column
    box(ax, 0.22, 0.12, 1.3, h - 0.3, "Sources", ["Hugging Face Hub", "  (metadata, files,", "  license tags)",
        "Public leaderboards", "  and results tables", "Model cards", "Our harness on", "  GitHub runners"],
        fc=st.GRAY_BG, ec=st.GRAY)
    # funnel: cataloged -> edge -> fits host -> scored; branches for speed and retention
    fx = 1.75
    arrow(ax, 1.52, h / 2, fx, h / 2)
    def num(k):
        return int(N[k].replace(",", ""))
    stages = [("cataloged", num("models.total"), st.GRAY_DARK),
              ("edge, ≤10B", num("edge.models"), st.RED_DARK),
              ("edge, fits 16 GB", int(N.get("choice.cpu_4c_16g.n", "0").replace(",", "")), st.RED),
              ("edge, scored", num("edge.models.scored"), st.RED_LIGHT)]
    top = num("models.total")
    bw_max, bh = 1.75, 0.24
    for i, (lab, v, c) in enumerate(stages):
        y = h - 0.3 - i * (bh + 0.1)
        w = max(0.12, bw_max * v / top)
        ax.add_patch(Rectangle((fx, y - bh), w, bh, fc=c, ec="none"))
        ax.text(fx + w + 0.05, y - bh / 2, f"{v:,} {lab}", ha="left", va="center", fontsize=FS, color=st.INK)
    # dotted box: what each edge model gets, in parallel
    px = 4.85
    pw = W - px - 0.04
    ax.add_patch(FancyBboxPatch((px, 0.12), pw, h - 0.3, boxstyle="round,pad=0,rounding_size=0.03", fc="none",
                                ec=st.GRAY_DARK, lw=0.9, ls=(0, (2, 2))))
    ax.text(px + 0.07, h - 0.23, "Each model, in parallel", ha="left", va="top", fontsize=FS_H, fontweight="bold",
            color=st.INK)
    items = [("license tier A–E", st.BLUE), (f"memory fit, {N['tiers.edge.n']} tiers", st.GRAY),
             ("% of best open model", st.BLUE), (f"speed ({N['edge.models.measured']} models)", st.RED),
             (f"retention ({N['retention.nmodels']} models)", st.RED)]
    for i, (t, c) in enumerate(items):
        yy = h - 0.52 - i * 0.2
        ax.add_patch(Rectangle((px + 0.09, yy - 0.05), 0.06, 0.1, fc=c, ec="none"))
        ax.text(px + 0.2, yy, t, ha="left", va="center", fontsize=FS, color=st.INK)
    for i, (lev, c) in enumerate((("MEASURED", st.RED), ("PUBLISHED", st.BLUE), ("PREDICTED", st.GRAY))):
        tag(ax, px + 0.09 + i * 0.6, 0.24, lev, c)
    arrow(ax, 4.62, h / 2, px, h / 2)
    save(fig, ax, "fig1a_option_3")


# ----------------------------------------------------------------------------- option 1b: option 1 with less text
def option1b():
    h = 1.32
    fig, ax = canvas(h)
    y0, bh, G = 0.05, 1.05, 0.13
    def simple(x, w, title, line, fc="white", ec=None):
        ax.add_patch(FancyBboxPatch((x, y0), w, bh, boxstyle="round,pad=0,rounding_size=0.03", fc=fc,
                                    ec=ec or st.GRAY_DARK, lw=0.8))
        ax.text(x + w / 2, y0 + bh / 2 + 0.09, title, ha="center", va="center", fontsize=FS_H, fontweight="bold",
                color=st.INK)
        ax.text(x + w / 2, y0 + bh / 2 - 0.1, line, ha="center", va="center", fontsize=FS_S + 0.5, color=st.INK,
                linespacing=1.2)
    x = 0.05
    simple(x, 1.0, "Sources", "Hub API, leaderboards,\nmodel cards, our runs", fc=st.GRAY_BG, ec=st.GRAY)
    x += 1.0
    arrow(ax, x, y0 + bh / 2, x + G, y0 + bh / 2); x += G
    simple(x, 0.95, "Catalog", f"{N['models.total']} models\n{N['subareas.v1']} tasks")
    x += 0.95
    arrow(ax, x, y0 + bh / 2, x + G, y0 + bh / 2); x += G
    pw = 2.45
    ax.add_patch(FancyBboxPatch((x, y0), pw, bh, boxstyle="round,pad=0,rounding_size=0.03", fc="none",
                                ec=st.GRAY_DARK, lw=0.9, ls=(0, (2, 2))))
    ax.text(x + 0.07, y0 + bh - 0.05, "per model, in parallel", ha="left", va="top", fontsize=FS_S,
            color=st.GRAY_DARK, style="italic")
    items = [("License", "tier A–E", st.BLUE), ("Memory fit", f"{N['tiers.edge.n']} tiers", st.GRAY),
             ("Quality", "scores", st.GRAY_DARK), ("Speed", "and retention", st.RED)]
    cw = (pw - 0.1 - 3 * 0.05) / 4
    for i, (t, sub, c) in enumerate(items):
        cx = x + 0.05 + i * (cw + 0.05)
        ax.add_patch(Rectangle((cx, y0 + 0.07), cw, bh - 0.32, fc="white", ec=st.GRAY_LIGHT, lw=0.6))
        ax.add_patch(Rectangle((cx, y0 + 0.07), cw, 0.05, fc=c, ec="none"))
        ax.text(cx + cw / 2, y0 + 0.07 + (bh - 0.32) / 2 + 0.08, t, ha="center", va="center", fontsize=FS,
                fontweight="bold", color=st.INK)
        ax.text(cx + cw / 2, y0 + 0.07 + (bh - 0.32) / 2 - 0.1, sub, ha="center", va="center", fontsize=FS_S + 0.5,
                color=st.INK)
    x += pw
    arrow(ax, x, y0 + bh / 2, x + G, y0 + bh / 2); x += G
    simple(x, 0.95, "Normalize", "% of best\nopen model")
    x += 0.95
    arrow(ax, x, y0 + bh / 2, x + G, y0 + bh / 2); x += G
    simple(x, W - x - 0.02, "Release", "monthly", fc=st.GRAY_BG, ec=st.GRAY)
    save(fig, ax, "fig1a_option_1b")


if __name__ == "__main__":
    st.apply()
    for EXT, font in (("png", "Liberation Sans"), ("pdf", "Helvetica")):   # Liberation Sans has Helvetica's metrics
        plt.rcParams["font.family"] = font
        option1()
        option1b()
        option2()
        option3()
