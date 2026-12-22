# Web design rules

The site and the paper figures share one visual language. Paper side: `paper/style.py`
and `docs/figure_guide.md`. Site side: tokens in `site/styles.css`. Never state where
the palette comes from.

## Tokens (the only place raw colours appear)

All colours live as CSS custom properties on `:root` in `site/styles.css`, with a
dark-mode block under `prefers-color-scheme: dark`. Other CSS and JS use `var(--…)` only.

| Role | Light | Notes |
|---|---|---|
| Red (hero, accent, primary buttons) | `#A31F34` | Marks the measured edge set in figures. |
| Dark red (small red text) | `#750014` | Use for red text under 18 px; `#A31F34` on white is fine for large text and fills. |
| Light red | `#D88A96` | Top of the score scale; light-red series. |
| Red tint | `#F6E3E6` | Banners, highlighted rows, score step 2. |
| Grays | `#222222` ink, `#4B4B4B`, `#8A8B8C`, `#C2C0BF`, `#F4F4F4` | Text, lines, panels. |
| Blue (links, focus, reference ceilings) | `#1F5A96` | Light blue `#8FB3D9` in dark mode. |

Dark mode: background `#161616`, panel `#1F1F1F`, ink `#EDEDED`, muted `#B4B4B4`,
links and focus rings light blue, score scale stepped dark-to-red.

## Encodings

- **Score cells**: one-hue red sequential scale, `--score-1` (lightest) to `--score-5`, by
  normalized score (<40, 40–60, 60–75, 75–90, ≥90). Ink stays neutral.
- **Evidence level**: glyph and border, never colour. MEASURED `●` solid border,
  PUBLISHED `○` solid border, PREDICTED `◌` dashed border.
- **License tiers** (same mapping as the paper): A blue, B light blue, C light red, D red,
  E gray (dashed). Shown as chips: tinted fill, coloured border, neutral ink letter.
- **Modalities** (categorical, same order as the paper): text red, speech blue, vision dark
  gray, image generation light red, retrieval light blue, video gray, audio dark red,
  multimodal light gray. This set is not colour-blind safe by itself, so every use adds a
  second channel: a dash pattern per series in line charts, markers in scatter plots, a
  legend, and a table view.
- **Use-case verdicts**: glyph first (✓ allowed, ◐ conditional, ✗ prohibited, ? unclear).
- **Feasibility**: "tight" fits get a dashed outline; "does not fit" is an en dash.
- **Edge cutoff**: thin dashed line(s), once per chart, from `edge` in config/taxonomy.yaml (via
  site/data/meta.json); never hard-code it. When the edge set is defined by a fit tier
  (`edge.fit_tiers`), `max_params` is a hard ceiling, not the definition: label it "16 GB ceiling"
  and mark `full_ladder_max_params` as "all quant levels to N". Copy says "runs on a 4-core CPU with
  16 GB of RAM (up to about 9B at 4-bit)", never "models up to 10B".

## Type and layout

- Font stack: Helvetica Neue, Helvetica, Arial, Liberation Sans, sans-serif. Monospace for
  ids and commands.
- `font-variant-numeric: tabular-nums` on the whole page so columns of numbers align.
- Headings carry a 4 px red rule on the left of the page title only.
- Max content width 1100 px, 16 px gutters, no horizontal page scroll at 375 px. Wide
  tables scroll inside `.table-wrap`.
- Focus: 2 px blue outline on every focusable element (`:focus-visible`).

## Plain names and top picks

- Badge "small, close on our ... test" and its note: `tools/close_calls.py` (at build time) and `site/closecalls.js`. A model qualifies when the
  atlas's own test cannot separate it from the best one; always name the test, what it leaves out and the
  difference, and say that this does not prove they are equal.
- Task, area and device names shown to visitors come from `site/labels.js`; add a plain name there when
  the taxonomy or the compute tiers gain an entry (the browser test fails otherwise).
- Top picks rank only models with a quality score. If none has one, cards are shown without a rank.
- Speeds are given in everyday words first (`ATLAS_LABELS.speed`), with the raw number below.
- "How to run it" (`site/runhelp.js`) names a free app only where the file opens in one.

## Accessibility

- WCAG AA contrast for text: body ink on white is 16:1, muted `#4B4B4B` is 8.6:1. Do not use
  `#8A8B8C` for text smaller than 18 px.
- Never encode meaning with colour alone (see encodings above).
- Charts ship a hover tooltip and a table view.

## Copy

Follows the atlas-writing rules: AI-assistance line in every footer, `AUTHOR-REWRITE`,
`AUTHOR-VERIFY` and `AUTHOR-STORY` markers as HTML comments on drafted copy (`tools/build_site.sh`
removes them from the published pages), "not legal
advice" wherever license tiers appear.

## Checks

- `tools/check_anonymity.py site`: no identifying strings outside `site/config.js`.
- `tests/browser/*_offline.test.mjs`: layout at 375 px, filters, details, demo routing.
- Before merging a visual change, screenshot light and dark mode and look at them.

## Measured results page (`site/measured.html`)

- Shows only MEASURED numbers, from `data/atlas/measured.json` (written by `tools/split_atlas.py`
  in the pages build; derived from `atlas.json` in local previews). PREDICTED retention points
  are off by default and drawn hollow with a dashed outline when switched on.
- Speed: log-log scatter of speed against parameters, one point per model and quantization,
  whiskers = ± in-job std. The caption states the 17–27% between-runner spread of the x64 label
  (06_speed_protocol.md) so small differences are not over-read.
- Quality tables rank by "% of best measured" (reference_scope `measured_edge`), never "% of open SOTA".
- Evidence counts (`site/evidence.js`, from `docs/reports/coverage.json`) list each level on its
  own; no page calls an unmeasured model "evaluated".

## Quick finder (home page, `site/finder.js`)

- Device, task and license need in, top three picks out. Picks come from `data/kits.json`
  (`tools/build_kits.py`, the same selection rule as the local kit and the "What your device can
  run" page), so the three views never disagree.
- Each pick shows score (% of best open) and speed on that device with their own evidence badges;
  speed carries its own quant label because the atlas cell may time a different quant than the file
  offered. Missing speed says so; it is never filled in.
- Default device = `edge.fit_tiers[0]` from meta.json. Empty state names the smallest device that
  has a pick. "Compare every model" sets the atlas hash (`task`, `hw`, `lic=AB`) below.
- Shareable preselection: `index.html#q=<tier>,<task>,<commercial|any>`.

## Findings page (`site/findings.html`)

- Results beyond the shortlist, one section each: edge catch-up (`data/catchup.json`), Pareto fronts of
  quality, speed and file size (`data/pareto.json`), family effects under quantization
  (`data/family.json`) and the two-year month-by-month replay (`data/retro.json`). All four are written
  by `tools/build_findings.py`, which imports `paper/analyses.py` (and `paper/figures.py`) so the page
  and paper share one implementation; a section whose function is missing is skipped. The page says which atlas
  snapshot it used; paper numbers come from the frozen snapshot and may differ.
- Charts: blue solid step = best open model of any size, red dashed step = best edge model; points
  hollow squares (larger) and hollow circles (edge). Every chart has a table of its frontier steps.
- Kaplan–Meier medians with fewer than `min_at_risk` steps at risk get an asterisk.
- Pareto chart: filled red = on the joint front, hollow gray = dominated, dashed ink step = best score
  at each speed; x is log speed with faster always to the right, y flipped for lower-is-better metrics.
- Family charts: one colour + marker shape per family with a direct label; hollow = Q8_0 reference.
  Strip charts mark the median with a bar and the reference (95% or 0) with a dashed line.
- Retrospective heatmaps print the % in every cell (the score scale is a second cue, not the only one);
  hatched = no scored model yet.
- Router section (`data/router.json`, `tools/build_router_findings.py`): copies the newest complete
  `bench/hotswap/results/run*/` (summary.json, plans_mnms.json) plus `sim_measured.json` and
  `router/hotswap/measured_profile.json`; nothing recomputed. Caveats (XSB = rule planner's dev set,
  m&m's = held-out, short author-written sessions, mixed runner CPUs, small n) stay on the page.

## Model pages (`site/model.html`)

- One page per model, `model.html?id=<owner>/<name>`, with optional `&hw=<tier id>` and `&task=<task id>`.
  Keep this address stable: the finder, search and comparison pages link to it, and people share it.
- Reads one shard of `data/models/` (`tools/split_atlas.py`, through `site/modeldata.js`) and one of
  `data/links/` (`tools/build_model_links.py`: base, derived and sibling models). Neither is committed.
- The suggested file follows the rule in `guide.html#quant`: `Q4_K_M`, else the smallest file named 4-bit or
  higher; `Q8_0` for reasoning when it fits; under 4 bits only when nothing else fits. Change both together.
- Everything on the page comes from the snapshot. Missing values say so ("No score yet", "not measured yet");
  they are never filled in on the page.

## Finding a model (`site/search.js`, filters in `site/app.js`)

- Name search covers every task, from `data/atlas/search.json` (one row per model, written by
  `tools/split_atlas.py`, loaded on the first search). It ignores the other filters and says so; the
  top picks and the table use the search and the filters together.
- Every choice lives in the link: `task`, `hw`, `find`, `lic`, `fam`, `size`, `since`, `sort`, `ev`,
  `ctx`, `kv`, `fits`, `large`. A setting the link leaves out is at its default. `#q=tier,task,lic` is
  the older guide-link form and still works.
- "Released" counts back from the date of the data. Dates are Hugging Face creation dates, which start
  in March 2022.
- Fastest and Smallest list models with a quality score first, because the extremes are mostly toy models.
- An empty result names each single change that brings models back, with how many.
- Language (`lang=<code>`, `site/languages.js`): keeps models whose publisher lists the language or states it in
  the model card's text (`data/languages.json`, `tools/language_claims.py`, loaded when the options open or a
  link asks for it). It is a claim, so the page says so, says how many models state nothing, and says that
  quality scores come mostly from English tests. Hidden for tasks where language does not matter.
