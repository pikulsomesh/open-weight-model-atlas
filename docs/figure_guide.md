# Figure guide

Every figure and page the project publishes (paper, arXiv, slides, site) comes from one style so it reads as one hand. The owner set these rules on 2026-11-30. The code is `paper/style.py`; this page mirrors it for anyone adding a figure.

## How to make a figure

```python
import sys; sys.path.insert(0, "paper")
from style import apply, AREA_COLOR, TIER_COLOR, AREA_MARKER, panel_labels, cutoff, COL, FULL
apply()                      # seaborn "paper"/"ticks" theme, fonts, sizes, palette; logs the font used
```

Add the drawing code to `paper/figures.py` so the figure regenerates from a snapshot with `make figures`. Never hand-edit a figure or type a number into one.

## Rules

| Item | Rule |
|---|---|
| Library | seaborn on matplotlib |
| Palette | the atlas palette (below), nothing else |
| Font | Helvetica Neue, then Helvetica, then Arial, then Liberation Sans (Arial-metric, installed in CI). The font used is logged in `provenance.json`. |
| Sizes | tick labels 9 pt, axis labels 11 pt, legend 9 pt |
| Panel labels | bold uppercase A, B, C... with no parentheses, 11 pt, at the top-left corner of each panel's full rectangle (including tick labels), aligned across panels so each reads as one labelled block; captions refer to A, B, C (owner, 2026-11-30) |
| Width | designed at print size: 3.25 in (one column) or 6.75 in (full width). Never scaled in LaTeX. |
| Layout | every main-paper figure has at least 3 panels: 1×3, 2×3, or 2 large + 3 small via `subplot_mosaic`; `layout="constrained"`; one shared legend |
| Colour | fixed per area (`AREA_COLOR`) and per license tier (`TIER_COLOR`) in every figure. Colour is never the only channel: areas also get a marker (`AREA_MARKER`) and line style (`AREA_LS`), tiers D and E a hatch (`TIER_HATCH`), and series get direct labels where they fit. |
| Evidence level | marker fill: MEASURED filled, PUBLISHED open. PREDICTED never appears in a main figure. |
| Thresholds | 4B edge cut-off and reference ceilings: thin grey dashed line (`cutoff()`), labelled once |
| Variance | error bars or bands from repeats; the caption says what they are (e.g. 95% bootstrap CI, n=3) |
| Axes | labels carry units; log scales say "log scale" |
| Export | PDF with TrueType fonts (Type 42) for LaTeX; SVG + 300 dpi PNG for the site |
| Placeholder data | watermarked "FIXTURE DATA - NOT RESULTS" automatically |

## Palette

| Role | Hex |
|---|---|
| red (the measured edge set, the hero series) | `#A31F34` |
| red dark / red light | `#750014` / `#D88A96` |
| gray dark / gray / gray light / background | `#4B4B4B` / `#8A8B8C` / `#C2C0BF` / `#EDEDED` |
| blue (reference ceilings, contrast) | `#1F5A96` |
| blue light | `#8FB3D9` |

- Categorical order: red, blue, gray dark, red light, blue light, gray, red dark, gray light. Assign in that order, never cycled.
- Sequential (magnitude): background gray -> red light -> red -> red dark (`seq_cmap()`).
- Diverging (polarity): blue -> gray -> red with a neutral midpoint (`div_cmap()`); license tiers use it, permissive blue to restrictive red, E (unclear) in gray.
- This is not a colorblind-safe set and red and blue look alike in grayscale, so always pair colour with a second channel and check every figure in grayscale before committing.
- The website uses the same hex values as CSS custom properties.

## Captions

Lead with the takeaway, then what is plotted, the snapshot date and the evidence levels. While results are missing the takeaway is a `\PENDING{}` placeholder.

## Main paper vs appendix

Main paper: only figures that carry a headline finding (coverage and size, how close edge models come to the frontier per tier and license, quality retained vs bits, measured speed, routed specialists vs one generalist). Everything else goes to the appendix in the same style.

## Before committing

Render at print size and check: fonts embedded, 9/11 pt, no overlapping labels, legible in grayscale (`pdftoppm -gray`), colours match the other figures.
