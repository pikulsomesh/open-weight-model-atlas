<!-- Copy of the build plan (2026-11-30). Personal identifiers (owner name, degree,
employer) are redacted because this repository is public; the unredacted original
lives in the private project files. Otherwise verbatim. -->

# Open-Weight Model Atlas — Build Plan with Claude Projects

**Owner:** [redacted] (Independent Researcher)
**Plan date:** 2026-11-30
**Target:** Atlas v1 live and arXiv preprint by ~mid-March 2027 → NeurIPS 2027 Evaluations & Datasets track (renamed from Datasets & Benchmarks in 2026; deadline expected early–mid May) → TMLR as fallback. Optional gated ICML 2027 attempt (paper deadline Jan 22, 2027). See `docs/venue_plan.md`.
**Budget:** $0 beyond the Claude Max subscription.

---

## 0. How the work splits across tools

Claude Projects is the **thinking and writing workspace**. It holds your shared context, does literature triage, license audits, schema design and paper drafting. A Project chat **can** call public, no-auth APIs directly through web fetch (OpenAlex, arXiv, Semantic Scholar, Hugging Face Hub — see §10), which is ideal for interactive lookups. It does not run scheduled jobs, keep fetched data between chats, or page efficiently through thousands of results — that is what scripts are for.

| Job | Tool | Why |
|---|---|---|
| Design, triage, license audit, writing | **Claude Projects** (claude.ai) | Persistent project knowledge + instructions across many chats |
| Writing and running code, calling HF/OpenAlex APIs | **Claude Code** (included with Max) on your own machine | Runs scripts, edits the repo, commits |
| Monthly data refresh | **GitHub Actions** (free on public repos) | Cron schedule, no server |
| Measured local speed | **GitHub-hosted runners** (free on public repos) + community submissions | Real tok/s on standard CPU hardware; no self-hosted runners |
| Website | **GitHub Pages** (free) | Static site from `/site` |
| Bulk paper and model pulls | **Public APIs via scripts** (§10) | Thousands of records, de-duplicated, saved as CSV and uploaded to the Project |
| Interactive lookups | **Public APIs via a Project chat** (§10) | "Who cites this?", "What's this model's license?", "Latest papers on X" |

Rule of thumb: **bulk pulls (hundreds+ records, de-duplication, anything you'll reuse) → a script in the repo; quick follow-up lookups → call the API directly in a Project chat; reasoning over data → a Project chat with the CSV uploaded.**

---

## 1. Set up the Claude Project (Day 1, ~1 hour)

### 1.1 Create the Project

Name: `Open-Weight Model Atlas`

### 1.2 Project custom instructions (paste this)

```
You are my research collaborator on the Open-Weight Model Atlas: a living, cross-modality
matrix of open-weight AI models scored by task area, license tier, compute tier and
quantization level, published as a GitHub Pages site plus a resource paper.

Ground rules:
- I am an independent researcher ([background redacted]). Write at the level of an ML venue reviewer.
- Every factual claim about a model, license, benchmark or score must cite a source file in
  project knowledge or a URL. If you are not sure, say "UNVERIFIED" — never guess numbers.
- Distinguish evidence levels everywhere: MEASURED (we ran it), PUBLISHED (paper/leaderboard),
  ESTIMATED (computed from bandwidth/size). Never mix them silently.
- Use the schema in `02_schema.md` and the taxonomy in `01_taxonomy.md` exactly. If something
  doesn't fit, propose a schema change explicitly rather than improvising fields.
- License classification follows `03_license_tiers.md`. Quote the clause that drives each
  classification. This is guidance, not legal advice.
- Prefer tables and YAML/CSV over prose for anything that will become data.
- When writing paper text, keep it anonymizable: no personal names, GitHub handles or URLs
  that identify me.
- Be concise. Flag weak claims and likely reviewer objections proactively.
- You may call public, no-key APIs directly via web fetch for lookups: OpenAlex, arXiv,
  Semantic Scholar, Crossref, DBLP, OpenReview, Hugging Face Hub, SPDX, Epoch AI CSV.
  Keep each call to <= 50 results, name the URL you fetched, and never ask me for API keys.
  For bulk pulls (hundreds of records or more), tell me to run the pipeline script instead.
```

### 1.3 Project knowledge files (upload at start, keep updated)

Create these as plain `.md` / `.csv` / `.yaml` files in the repo's `/docs/project-knowledge/` folder and upload copies to the Project. Re-upload when they change.

| File | Contents | Created in |
|---|---|---|
| `00_plan.md` | This document | Now |
| `01_taxonomy.md` | Areas, sub-areas, primary metric per sub-area | Phase 1 |
| `02_schema.md` | Record fields, types, allowed values | Phase 1 |
| `03_license_tiers.md` | Tier definitions + decision rules | Phase 1 |
| `04_compute_tiers.md` | Hardware tiers with RAM/VRAM/bandwidth specs | Phase 1 |
| `05_normalization.md` | Scoring formulas, reference-model rules | Phase 1 |
| `10_related_work.csv` | OpenAlex export, triaged | Phase 2 |
| `11_related_work_notes.md` | Your notes on the top ~40 papers | Phase 2 |
| `20_model_inventory.csv` | Output of the HF ingest script | Phase 3 |
| `21_license_audit.yaml` | Curated license decisions | Phase 4 |
| `30_benchmarks_<area>.csv` | Raw benchmark pulls per area | Phase 3 |
| `40_speed_measured.csv` | Measured speed results (GitHub-hosted runners + community) | Phase 5 |
| `50_paper_outline.md` | Paper skeleton | Phase 7 |

Keep knowledge lean: upload summaries and the current CSVs, not every raw dump.

### 1.4 Chat hygiene

One chat per workstream, named with a prefix so they sort:

- `P1 · Taxonomy & schema`
- `P2 · Lit review`
- `P3 · Data sources`
- `P4 · License audit — text models` (one chat per area; license audits are long)
- `P5 · Speed methodology`
- `P6 · Site UX`
- `P7 · Paper — methods`, `P7 · Paper — results`, etc.

When a chat produces a decision, copy the result into the right knowledge file and re-upload. **The knowledge files are the source of truth, not chat history.**

---

## 2. Repository setup (Day 1–2, Claude Code)

### 2.1 Create the repo

Public repo, e.g. `open-model-atlas` (under a neutral org or a new anonymous account if you want a clean double-blind mirror later — see §9).

### 2.2 Structure

```
open-model-atlas/
├── README.md
├── LICENSE                      # MIT or Apache-2.0 for code
├── DATA_LICENSE                 # CC-BY-4.0 for the atlas data
├── pyproject.toml
├── config/
│   ├── taxonomy.yaml            # from 01_taxonomy.md
│   ├── compute_tiers.yaml       # from 04_compute_tiers.md
│   ├── license_rules.yaml       # SPDX/custom id → tier, default rules
│   └── sources.yaml             # which leaderboards/benchmarks feed which sub-area
├── curated/
│   ├── license_audit.yaml       # hand-checked decisions (the moat)
│   ├── model_overrides.yaml     # manual fixes: area, family, base model
│   └── quant_retention.csv      # quality retained per quant, from literature + own runs
├── pipeline/
│   ├── ingest_hf.py             # HF Hub API → raw/models.parquet
│   ├── ingest_benchmarks.py     # leaderboards → raw/benchmarks_*.parquet
│   ├── ingest_openalex.py       # OpenAlex → raw/papers.csv
│   ├── classify.py              # area, license tier, compute fit
│   ├── estimate_speed.py        # bandwidth-based estimates
│   ├── normalize.py             # 0–100 scores per sub-area
│   ├── build.py                 # merges everything → site/data/atlas.json
│   └── validate.py              # schema checks, sanity checks
├── bench/
│   ├── run_llm.sh               # llama-bench wrappers
│   ├── run_asr.sh               # whisper.cpp timing
│   ├── run_image.sh             # diffusion timing
│   └── results/                 # CSVs committed per run
├── site/
│   ├── index.html
│   ├── app.js
│   ├── styles.css
│   └── data/atlas.json          # generated
├── snapshots/                   # atlas-YYYY-MM.json, tagged monthly
├── paper/                       # LaTeX, figures generated from snapshots
└── .github/workflows/
    ├── monthly-refresh.yml
    ├── bench-cpu.yml
    └── pages.yml
```

### 2.3 Claude Code kickoff prompt

```
Create the repo skeleton above with a Python 3.11 pyproject (deps: huggingface_hub, pandas,
pyarrow, pyyaml, requests, jsonschema). Add a Makefile with targets: ingest, build, validate,
site. Add a JSON Schema at config/atlas.schema.json matching docs/project-knowledge/02_schema.md.
No secrets in code; read HF_TOKEN and OPENALEX_API_KEY from env.
```

---

## 3. Phase plan

Each phase lists: **goal → Project chats → code tasks → done when.**

### Phase 1 — Taxonomy, schema, tiers

**Goal:** Freeze the definitions everything else depends on.

**Project chat `P1 · Taxonomy & schema` — prompts to run in order:**

1. *Taxonomy.*
   ```
   Propose a taxonomy of open-weight model task areas and sub-areas covering text (chat,
   reasoning, coding, summarization, long-context, small/edge), speech (ASR, TTS,
   speech-to-speech, voice cloning), vision understanding (VLM/VQA, image reasoning,
   OCR/document, classification/detection, segmentation), image generation (text-to-image,
   editing), video (text-to-video, image-to-video, video understanding), multimodal
   generalists, retrieval (embeddings, rerankers), audio (music gen, audio understanding).
   For each sub-area give: definition, inclusion rule, the Hugging Face pipeline_tag(s) that
   map to it, the 1–2 primary quality metrics, and the public benchmark source(s).
   Flag sub-areas where no credible open benchmark exists.
   ```
   → Save as `01_taxonomy.md` and `config/taxonomy.yaml`.

2. *Schema.*
   ```
   Using 01_taxonomy.md, define the record schema. One record = model × quantization variant.
   Include: ids, family, base_model, area, sub_area, params_total, params_active, quant_method,
   quant_bits, format, disk_gb, min_mem_gb (at 4k ctx), license_id, license_tier,
   license_conditions[], raw_scores{}, norm_score, quality_retained_pct, speed{tier→value},
   speed_unit, evidence_level per field, sources[] with URLs, last_checked date.
   Output as a markdown table and a JSON Schema draft-2020-12.
   ```
   → `02_schema.md` + `config/atlas.schema.json`.

3. *License tiers.*
   ```
   Define 5 license tiers: (A) Permissive commercial (MIT, Apache-2.0, BSD); (B) Commercial with
   conditions (MAU caps, attribution/naming, acceptable-use policies, MaaS clauses, regional
   exclusions); (C) Copyleft (GPL/AGPL-style obligations on weights or derivatives);
   (D) Research / non-commercial only; (E) Unclear / bespoke — needs review.
   For each: decision rules, typical licenses, and the questions a deployer must answer.
   Then list the use cases the site will filter on: internal tool, SaaS product, on-device app,
   fine-tune and redistribute, API resale.
   ```
   → `03_license_tiers.md` + `config/license_rules.yaml`.

4. *Compute tiers* → `04_compute_tiers.md`:
   4-core CPU/16 GB · 8–16-core CPU/32 GB · Apple Silicon 16/32/64 GB · consumer GPU 8/16/24 GB · datacenter GPU 80 GB · 8-GPU node. Include memory bandwidth assumptions per tier.

5. *Normalization* → `05_normalization.md`:
   ```
   Write the normalization method: score = 100 × metric / best open-weight metric in the
   sub-area (inverted for lower-is-better metrics like WER). Define: how the reference model is
   chosen, how ties and missing benchmarks are handled, how multi-benchmark sub-areas are
   aggregated, how arena Elo is converted, and a sensitivity analysis we will report.
   List the top 5 reviewer objections and our answers.
   ```

**Done when:** five knowledge files exist, are uploaded, and you've signed off on them. **Freeze them** — later changes go through a short changelog at the bottom of each file.

---

### Phase 2 — Literature review via OpenAlex (+ other paper APIs)

**Goal:** A defensible related-work section and a reading list.

**Two ways to use OpenAlex, both used here:**

| Mode | When | How |
|---|---|---|
| **Bulk pull (script)** | The initial sweep: many queries, thousands of results, de-duplication | `ingest_openalex.py` → `raw/papers.csv` → upload a trimmed CSV to the Project |
| **Direct (in a Project chat)** | Follow-ups: citations of one paper, an author's other work, newest papers on a narrow topic, checking a DOI | Ask Claude to fetch `https://api.openalex.org/...` URLs directly |

Why not do the bulk sweep in chat: results come 25–200 per page, so a broad sweep fills the chat's context; OpenAlex returns duplicate records of the same work (e.g., a paper plus its talk video, with different ids) that need code to merge; and nothing fetched in one chat is available in the next. Run the bulk pull once, then do follow-ups live.

**Step 1 — Bulk pull. Code (Claude Code):** `pipeline/ingest_openalex.py`
```
Write ingest_openalex.py: queries OpenAlex /works with my API key (env OPENALEX_API_KEY,
plus mailto), for each query string in config/lit_queries.yaml, filtered to
publication_year >= 2023, sorted by cited_by_count. Save id, doi, title, year, venue,
cited_by_count, abstract (reconstructed from abstract_inverted_index), concepts, and the
matching query to raw/papers.csv. Deduplicate on OpenAlex id, then on DOI, then on
normalized title + year (keep the record with a DOI and the highest citation count).
Also pull papers that cite or are cited by a seed list of DOIs in config/seed_papers.yaml
(one hop). Then fill gaps: query the arXiv API for recent preprints (last 6 months) on the
same queries, since OpenAlex can lag on brand-new arXiv papers, and merge by arXiv id / DOI.
Optionally enrich with Semantic Scholar (TLDRs, influential-citation counts) by DOI.
```

Suggested `lit_queries.yaml` themes:
- LLM quantization evaluation (GPTQ, AWQ, GGUF/k-quants, 2-bit, ternary, BitNet 1.58-bit)
- open-weight model licensing, model cards, governance
- leaderboards and benchmark methodology (Open LLM Leaderboard, Chatbot Arena, HELM, LiveBench)
- ASR / TTS / image / video generation evaluation and arenas
- on-device / edge inference benchmarks (llama.cpp, MLC, CPU inference)
- model selection / recommender systems for ML models

**Step 2 — Triage. Project chat `P2 · Lit review`:** upload `raw/papers.csv` (trim to title, year, venue, citations, abstract).

```
Triage every paper in papers.csv into: CORE (directly overlaps a dimension of the atlas),
METHOD (we will borrow a method), CONTEXT (cite in intro), DROP. For CORE and METHOD, give one
line on what it contributes and which atlas dimension it covers (modality, license, compute,
quantization, normalization). Output CSV. Then list the 40 I must read in full, ranked.
```

**Step 3 — Live follow-ups in the same chat (direct API calls).** Example prompts:

```
Fetch https://api.openalex.org/works?filter=cites:<OpenAlex id of the Kurt 2026 GGUF paper>&sort=publication_date:desc&per-page=25
and tell me which of these are not already in papers.csv and look CORE.
```
```
Search the arXiv API for papers from the last 60 days on "ternary OR 1.58-bit quantization"
(export.arxiv.org/api/query, sortBy=submittedDate) and list any we should add.
```
```
Look up this model's card and license on the Hugging Face Hub API
(https://huggingface.co/api/models/<org>/<model>) and tell me which license tier it falls in.
```
```
For these 5 DOIs, get Semantic Scholar TLDRs and influential-citation counts
(api.semanticscholar.org/graph/v1/paper/DOI:<doi>?fields=title,tldr,influentialCitationCount).
```

Add anything new you keep to `config/seed_papers.yaml` so the next bulk run picks it up.

**Step 4 — Read and synthesize.** Read the top 40 yourself. Write 3–5 lines each in `11_related_work_notes.md`. Then:

```
Using 11_related_work_notes.md, build a coverage matrix: rows = closest prior works and tools
(include Artificial Analysis, whichllm, Open ASR Leaderboard, Intel low-bit leaderboard,
Open LLM Leaderboard, LMArena, MTEB, the Kurt 2026 GGUF study), columns = modalities, license,
local compute, quantization, normalized score, auto-refresh. Then draft a 400-word related
work section arguing the gap. Cite only from the notes.
```

**Done when:** `10_related_work.csv`, `11_related_work_notes.md`, and a related-work draft exist.

---

### Phase 3 — Data pipeline

**Goal:** A reproducible `atlas.json` from public sources.

**Project chat `P3 · Data sources` first:**
```
For each sub-area in 01_taxonomy.md, list candidate data sources for quality scores: name,
URL, metric, access method (API, dataset download, HF dataset, static page), refresh
cadence, license/terms of reuse, and whether it covers open-weight models specifically.
Mark any source whose terms forbid redistribution — for those we will link out and store only
the score we computed or cite, not mirror their data. Output as config/sources.yaml.
```
Verify the terms of each source yourself before using it.

**Code tasks (Claude Code), one at a time:**

1. `ingest_hf.py`
   ```
   Use huggingface_hub to list models per pipeline_tag in taxonomy.yaml, filtered to
   downloads >= N or likes >= M (configurable), plus an allowlist of known families.
   For each: id, author, pipeline_tag, tags, license (card metadata), downloads, likes,
   created/modified dates, safetensors param count, base_model. For quantized repos (GGUF,
   AWQ, GPTQ, MLX, EXL2), list files with sizes and parse quant type from filenames.
   Cache responses; respect rate limits; write raw/models.parquet.
   ```
2. `ingest_benchmarks.py` — one small adapter per source in `sources.yaml`, all writing a common long format: `model_id, source, benchmark, metric, value, higher_is_better, as_of, url`.
3. `classify.py` — area/sub-area from pipeline tag + overrides; license tier from `license_rules.yaml` then `curated/license_audit.yaml` (curated always wins); compute fit per tier from `min_mem_gb`.
4. `estimate_speed.py` — tok/s ≈ effective bandwidth ÷ bytes read per token (active params × bits/8), with a fudge factor per backend; ASR/TTS/image use published RTF or per-step timing where available. Tag `ESTIMATED`.
5. `normalize.py` — implements `05_normalization.md` exactly; writes reference model + date per sub-area.
6. `build.py` + `validate.py` — merge, validate against JSON Schema, fail the build on: missing license tier, score > 100, speed without evidence level, duplicate ids.

**Matching problem (budget time for this):** leaderboard names rarely match HF ids. Have Claude Code write a `match_models.py` that proposes matches with a confidence score; dump low-confidence ones to `curated/match_review.csv`, then review them in a Project chat in batches of 50:
```
Here are 50 proposed leaderboard-name → HF-id matches with confidence. For each, say ACCEPT,
REJECT, or FIX (with the right id) and why. Be conservative: base vs instruct vs quantized
repackage are different records.
```

**Done when:** `make build` produces a valid `site/data/atlas.json` covering ≥ 200 text models and ≥ 20 per other area.

---

### Phase 4 — License audit

**Goal:** The curated license layer — the hardest part to copy and the most useful to readers.

**Scope:** every model family in the top ~150 by downloads, plus any with a custom/"other" license tag.

**Process per batch (one Project chat per area):**
1. Script exports license text for a batch of ~10 families (`LICENSE` file + model card license section) into a single `.md`.
2. Upload to the area's audit chat:
   ```
   For each model family below, classify into tiers A–E per 03_license_tiers.md. For each,
   output YAML: family, license_name, tier, conditions (list: mau_cap, attribution,
   naming_restriction, aup, maas_restriction, region_exclusion, output_use_restriction,
   copyleft_scope), the verbatim clause (≤ 2 sentences) driving each condition, effective
   use-case verdicts (internal_tool, saas, on_device, finetune_redistribute, api_resale:
   allowed / conditional / prohibited / unclear), and confidence. Mark anything ambiguous E.
   ```
3. You review every row and paste approved YAML into `curated/license_audit.yaml`.
4. Spot-check 10% against the live license page; record `last_checked`.

**Done when:** all top-150 families have an audited tier; tier E items are listed as open questions.

---

### Phase 5 — Measured speed

**Goal:** Real speed numbers for the small-hardware tiers, plus a harness anyone can run. The repo is public, so **no self-hosted runners** — measurements come from GitHub-hosted runners and community submissions.

**Project chat `P5 · Speed methodology`:**
```
Design a benchmark protocol for local inference: LLMs (prompt processing and generation tok/s
at 512/4k context, batch 1, llama.cpp and MLX), ASR (RTFx on a fixed 10-min English clip,
whisper.cpp and faster-whisper), TTS (real-time factor on a fixed 500-char paragraph),
text-to-image (seconds per 1024² image at fixed steps). Specify warmup, repeats, what to log
(hardware, OS, backend version, threads, quant), and how to report variance.
```

**Code:** `bench/run_*.sh` + `.github/workflows/bench-cpu.yml` on **GitHub-hosted runners**, which are free for public repos. Conveniently, the standard Linux runner for public repos is a 4-vCPU / 16 GB machine (verify current specs in GitHub's docs) — almost exactly the atlas's "4-core CPU + 16 GB" tier. The arm64 macOS runner gives a small Apple Silicon data point.

Constraints to design around:
- Limited disk (roughly 14 GB free on Linux runners — verify): benchmark models up to ~7–8B at 4-bit; larger models stay ESTIMATED.
- Each job has a time limit (6 hours); use a matrix of small jobs, one model per job, and cache downloads with `actions/cache` where it helps.
- Runner hardware varies slightly between runs: log CPU model and core count from inside the job, and repeat each measurement 3×.
- Trigger on `workflow_dispatch` (manual) and a monthly schedule — never on `pull_request` from forks.

Results are written as CSVs to `bench/results/` via a PR opened by the workflow, which you review and merge. Skip video generation (too heavy for these runners; note it as future work).

**Community submissions:** add `CONTRIBUTING.md` with the harness command and a results template; accept PRs that add CSVs from other hardware (GPUs, Apple Silicon, larger CPUs), tagged `MEASURED (community)`. Contributors run the harness on their own machines; only the CSV comes in through the PR, never code that runs on your infrastructure.

**Done when:** ≥ 30 LLM quant variants (small models), ≥ 5 ASR, ≥ 3 TTS models measured on the 4-core tier; estimates vs measured compared in a calibration plot. GPU and larger-memory tiers stay ESTIMATED until community results arrive.

---

### Phase 6 — The site

**Goal:** A fast, static, filterable matrix.

**Project chat `P6 · Site UX`:**
```
Design the atlas UI for three user stories: (1) "I need a commercial-safe summarization model
that runs on a 4-core CPU"; (2) "Show me how much quality I lose going from 8-bit to 2-bit for
model X"; (3) "Which open ASR model is best per compute tier?" Propose: filter panel, the main
matrix (rows = models, columns switchable between compute tiers / license use-cases /
quant levels), cell encoding (colour = normalized score; hatched = doesn't fit; lock =
license blocks selected use), a model detail drawer, and an "as of" + evidence legend.
Keep it plain JS + one JSON file, no build step.
```

**Code (Claude Code):** implement `site/` from that spec. Requirements:
- Works from `site/data/atlas.json` only; no backend.
- Every cell tooltip shows raw value, normalized score, reference model, evidence level, source link.
- Footer: data licence, snapshot date, "not legal advice" note, link to methodology.
- Mobile-usable; total page < 2 MB.

`.github/workflows/pages.yml` deploys `site/` on push to `main`.

**Done when:** the three user stories each resolve in ≤ 3 clicks.

---

### Phase 7 — Paper

**Framing:** a **resource / benchmark paper**, not a narrative review. Working title: *"How much open-weight SOTA fits on your hardware? A license- and quantization-aware atlas across modalities."*

**Outline (`50_paper_outline.md`):**
1. Introduction — the deployment question; contributions (atlas, normalized cross-modality scoring, license taxonomy, quantization–compute frontier, measured speed harness).
2. Related work — leaderboards, quantization studies, license analyses, hardware-fit tools (from Phase 2).
3. Atlas design — taxonomy, schema, compute tiers, license tiers.
4. Methods — data sources, matching, normalization, speed estimation and calibration, license audit protocol.
5. Snapshot analysis (dated) —
   - % of open-weight SOTA reachable per compute tier, per area
   - license-tier distribution per area, and the "commercial-safe frontier" vs overall frontier
   - quality retained vs bits, per area and model size
   - estimated vs measured speed calibration
   - how the frontier moved across monthly snapshots (if ≥ 3 exist)
6. Limitations — benchmark saturation, normalization sensitivity, license interpretation, estimate error, selection of models.
7. Maintenance & governance — refresh cadence, contribution process, versioned snapshots, deprecation policy.
8. Ethics / broader impact — not legal advice; dual-use of easier local deployment.
Appendices — full taxonomy, schema, license audit protocol, benchmark source table, datasheet for the dataset.

**Project chats:** one per section. Pattern:
```
Draft section 4.3 (normalization) from 05_normalization.md. 600 words, one equation block,
one table. Anonymized. Then list three ways a skeptical reviewer would attack it and
revise the text to pre-empt them.
```
Figures are generated by `paper/figures.py` from a tagged snapshot — never hand-edited — so numbers stay reproducible.

**Internal review:** start a fresh Project chat (no prior context) and paste the full draft:
```
Act as a NeurIPS Datasets & Benchmarks reviewer. Score novelty, utility, documentation,
reproducibility, and ethics 1–10. List the three weaknesses most likely to cause rejection
and concrete fixes.
```

**Done when:** full draft, anonymized, figures reproducible from `snapshots/atlas-2027-03.json`.

---

### Phase 8 — Release and submission

1. Tag `v1.0`, freeze snapshot, mint a DOI for code + data via Zenodo's GitHub integration (free).
2. Post to arXiv (cs.LG primary, cs.CL / cs.CV cross-list), affiliation "Independent Researcher".
3. Submit to **NeurIPS 2027 Datasets & Benchmarks** (check the 2027 call for deadline, double-blind rules and dataset-hosting requirements). Use the anonymous mirror (§9).
4. If rejected → revise with the reviews → **TMLR**. If accepted at TMLR with a J2C-eligible certification, it can still be presented via the NeurIPS/ICLR/ICML Journal-to-Conference track.
5. Optionally list the software in **JOSS** later (separate, software-focused paper).

**Monthly refresh (ongoing):** `.github/workflows/monthly-refresh.yml`
- cron on the 1st of each month (pick an off-hour minute)
- runs ingest → classify → normalize → build → validate
- opens a PR rather than pushing to `main`, so you review new models and any license-tier changes
- on merge: copies `atlas.json` to `snapshots/atlas-YYYY-MM.json` and tags it

Monthly Project ritual (30–60 min): upload the PR's diff summary to a chat `Refresh · YYYY-MM` and ask:
```
Summarize what changed this month: new models entering the top 5 of any sub-area, new
license tiers, reference-model changes (which shift every normalized score), and anything
that looks like a data error. Draft a 150-word changelog entry.
```

---

## 4. Phases at a glance

| Phase | Focus | Main output |
|---|---|---|
| 1 | Taxonomy, schema, tiers | Frozen definitions (5 knowledge files) |
| 2 | Literature review | Triage CSV, notes, related-work draft |
| 3 | Data pipeline | Valid `atlas.json` |
| 4 | License audit | `license_audit.yaml` for top-150 families |
| 5 | Measured speed | Bench harness + GitHub-hosted runner results |
| 6 | Site | Live GitHub Pages atlas |
| 7 | Paper | Anonymized draft + reproducible figures |
| 8 | Release | v1.0 tag, Zenodo DOI, arXiv, NeurIPS D&B submission |
| Ongoing | Monthly refresh | Snapshot + changelog |

Phases overlap on purpose: start the license audit as soon as the inventory exists; start the site as soon as there's any valid JSON.

---

## 5. Making Claude Max go further

- **Keep knowledge files small and current.** Upload trimmed CSVs (only columns the chat needs), not raw dumps.
- **One workstream per chat.** Start a new chat when a thread gets long; carry decisions forward through the knowledge files, not by scrolling.
- **Batch repetitive work** (license audits, match reviews) in fixed-size batches with a fixed output format so you can paste results straight into YAML/CSV.
- **Use Claude Code for anything that touches files or APIs**; use Project chats for judgment calls.
- **Ask for structured output first, prose last.** Data → tables → paper text.

---

## 6. Quality gates (don't skip)

- [ ] Every number in the site and paper traces to a row with a source URL and evidence level.
- [ ] `validate.py` passes in CI on every PR.
- [ ] License tiers for the top 150 families are human-reviewed, each with a quoted clause.
- [ ] Normalization sensitivity analysis reported (e.g., swap reference model, use median-of-top-3).
- [ ] Estimated vs measured speed error reported for the 4-core CPU tier (GitHub-hosted runners).
- [ ] Data source terms checked; anything non-redistributable is linked, not mirrored.
- [ ] "Not legal advice" note on the site and in the paper.

---

## 7. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Normalization looks arbitrary to reviewers | Publish raw values, reference model + date, sensitivity analysis |
| Leaderboard data can't be redistributed | Link out; store only derived scores or cite; prefer open-licensed sources |
| Model-name matching errors | Confidence-scored matching + human review of low-confidence matches |
| License misclassification | Quote the clause, human review, tier E for ambiguity, `last_checked` dates |
| Scope creep across modalities | v1 = text, speech, image generation, VLM, embeddings; video and music as v1.1 |
| Time crunch before the NeurIPS deadline | If not ready, post arXiv + go straight to TMLR (rolling) |
| Employer policy | Check the employer's outside-activities / IP policy before going public; personal hardware and time only |

---

## 8. Phase 1 checklist

- [ ] Create the Claude Project; paste custom instructions; upload `00_plan.md`
- [ ] Create the GitHub repo and skeleton via Claude Code
- [ ] Run Phase 1 prompts 1–5; save outputs as knowledge files; re-upload
- [ ] Create the accounts and keys in §11.1 (OpenAlex, Hugging Face, GitHub required; Semantic Scholar, Artificial Analysis recommended) and start the OpenReview profile from §11.2
- [ ] Write `config/lit_queries.yaml` and `config/seed_papers.yaml`
- [ ] Check employer outside-activities policy

---

## 9. Double-blind hygiene

- Keep the paper free of your name, GitHub handle and personal site.
- For review, host the code/data at an anonymous mirror (e.g., an anonymized repo service or a fresh neutral GitHub org) and the site at a neutral URL; switch links to the real repo after acceptance.
- Don't publicize the atlas in a way that links it to the submission during the review window beyond what the venue's preprint policy allows (arXiv preprints are generally fine — confirm in the call).

---

## 10. Public APIs and data sources

All free. **Chat** = a Project chat can call it directly with web fetch (no key needed). **Script** = use from `pipeline/` (needs a key, returns bulk data, or needs de-duplication). Check each source's terms before redistributing data; "verify" marks details to confirm when you wire it up.

### 10.1 Papers and citations (Phase 2)

| API | Endpoint | Use it for | Auth | Chat | Notes |
|---|---|---|---|---|---|
| **OpenAlex** | `api.openalex.org/works`, `/authors`, `/sources` | Main literature sweep, citation graph (`filter=cites:`), venues | Key optional for light use; use yours in scripts | Yes | Returns duplicate records of one work; de-duplicate in code |
| **arXiv API** | `export.arxiv.org/api/query` | Newest preprints (OpenAlex can lag), full arXiv metadata | None | Yes | Atom XML; keep ~3 s between calls |
| **Semantic Scholar Graph API** | `api.semanticscholar.org/graph/v1/paper/...` | TLDRs, influential-citation counts, paper recommendations | Key optional (free on request) | Yes | Unauthenticated calls share a rate-limited pool |
| **Crossref REST** | `api.crossref.org/works` | DOI metadata, journal venues, publication dates | None; add `mailto=` | Yes | Good for journal papers OpenAlex misses details on |
| **DBLP** | `dblp.org/search/publ/api?format=json` | CS conference coverage, author publication lists | None | Yes | Strong on ML venues |
| **OpenReview API** | `api2.openreview.net/notes` | NeurIPS / ICLR / TMLR submissions and public reviews — see what D&B and TMLR reviewers ask | None for public content | Yes | Useful for Phase 7 reviewer-objection prep |
| **Hugging Face Papers** | `huggingface.co/api/daily_papers` | Trending papers that link to released models | None | Yes | verify endpoint shape |

### 10.2 Models, files and licenses (Phases 3–4)

| API | Endpoint | Use it for | Auth | Chat | Notes |
|---|---|---|---|---|---|
| **Hugging Face Hub API** | `huggingface.co/api/models?pipeline_tag=…&sort=downloads` | Model inventory per task, license tag, downloads, base model | Token optional (raises limits) | Yes | Core source for the inventory |
| **HF model file tree** | `huggingface.co/api/models/{id}/tree/main` | File list + sizes → quant variants (GGUF, AWQ, GPTQ, MLX) and disk size | Token optional | Yes | Parse quant type from filenames |
| **HF dataset viewer** | `datasets-server.huggingface.co/rows?dataset=…` | Read leaderboard result datasets without downloading them | None for public datasets | Yes | Many leaderboards publish results as HF datasets |
| **GitHub REST API** | `api.github.com/repos/{owner}/{repo}/license`, `/releases` | License files and release notes for models hosted on GitHub | 60 req/h without token; 5,000 with | Low volume | Use a token in scripts |
| **SPDX License List** | `spdx.org/licenses/licenses.json` | Canonical license ids, OSI-approved flag | None | Yes | Seed for `license_rules.yaml` |
| **OpenRouter models** | `openrouter.ai/api/v1/models` | Which open-weight models are actually served, context length, hosted pricing | None | Yes | Context only; not a quality source |

### 10.3 Benchmarks and scores (Phase 3)

| Source | Access | Covers | Auth | Chat | Terms |
|---|---|---|---|---|---|
| **Artificial Analysis Data API** ([docs](https://artificialanalysis.ai/documentation)) | REST, `x-api-key` header | Model benchmarks (check docs for which modalities the free tier includes) | Free key from their platform | Script | Attribution required for all free-API use |
| **Epoch AI — Data on AI Models** ([docs](https://epoch.ai/data/ai-models-documentation)) | CSV: `epoch.ai/data/all_ai_models.csv` (daily) | Model metadata, parameters, release dates, accessibility | None | Yes | CC-BY: credit source and authors |
| **Open ASR Leaderboard** | GitHub `huggingface/open_asr_leaderboard` + HF Space | ASR WER and RTFx | None | Yes | Open-source eval code |
| **MTEB** | GitHub `embeddings-benchmark/results` | Embeddings and rerankers | None | Script (large) | verify license of results repo |
| **LMArena** | Published leaderboard snapshots on HF (verify current location) | Text, vision, image arena Elo | None | Yes | verify reuse terms |
| **Open LLM Leaderboard v2 (archived)** | HF dataset `open-llm-leaderboard/contents` | Historical text-model scores | None | Yes | Frozen; use for older models only |
| **LiveBench** | HF datasets / site exports (verify) | Contamination-limited text benchmarks | None | Yes | verify reuse terms |
| **Arena-style image / video / TTS leaderboards** | Mostly web pages, not open APIs | Generation quality Elo | — | Read only | Link out and cite; don't mirror |

### 10.4 How to use them in Project chats

- The Project instructions in §1.2 already allow direct calls to the no-key APIs above.
- **Never paste API keys into Project instructions or chats.** Keys live in env vars and GitHub Actions secrets; Project chats use the no-key tiers.
- If a fetch is blocked or rate-limited, don't retry in a loop — move that pull into a script.
- Anything worth keeping from a live lookup goes into a repo file (`seed_papers.yaml`, `model_overrides.yaml`, `license_audit.yaml`) so it survives the chat.

---

## 11. Accounts and API keys to set up

You create the accounts and keys; Claude never needs to see the key values. Keys go in two places only: a local `.env` file (listed in `.gitignore`, never committed) and **GitHub → repo Settings → Secrets and variables → Actions**. Scripts read them from environment variables.

### 11.1 Do these before Phase 2

| Service | What to create | Env var / secret name | Unlocks | Priority |
|---|---|---|---|---|
| **OpenAlex** | API key (you already have one) + a contact email | `OPENALEX_API_KEY`, `OPENALEX_MAILTO` | Higher limits for the bulk literature sweep | Required |
| **Hugging Face** | Free account → Settings → Access Tokens → **read-only** token | `HF_TOKEN` | Higher Hub API limits; access to gated model cards (accept each model's terms in the browser first) | Required |
| **GitHub** | Public repo for the atlas; fine-grained personal access token scoped to that repo only (contents read/write) for local scripts | `GH_TOKEN` (local only) | Higher GitHub API limits; in Actions, use the built-in `GITHUB_TOKEN` instead — no secret needed | Required |
| **Semantic Scholar** | Request a free API key on their API page (approval can take a few days) | `S2_API_KEY` | Dedicated rate limit instead of the shared public pool | Recommended |
| **Artificial Analysis** | Account on their platform → generate a free API key | `AA_API_KEY` | Benchmark data for the normalized scores; attribution required wherever you use it | Recommended |

### 11.2 Do these before Phase 8 (create early — some take time)

| Service | What to create | Why | Note |
|---|---|---|---|
| **OpenReview** | Profile, ideally with a personal-domain or alumni email | Required to submit to NeurIPS D&B and TMLR, and to read public reviews | Profiles without an institutional email may go through manual moderation that can take a while — create it now |
| **arXiv** | Your existing account | Posting the preprint | You already have prior submissions, so endorsement shouldn't be an issue; confirm for the cs.LG category |
| **Zenodo** | Account linked to GitHub; enable the atlas repo | Free DOI for each tagged release of code + data | No key needed; the GitHub integration does it on release |
| **Anonymous GitHub org/account** | A neutral org (no name, no links to you) | Double-blind mirror of the repo and site during review | Used only for the submission window (§9) |

### 11.3 Not needed

No account or key: arXiv API, Crossref (just pass `mailto=`), DBLP, SPDX, Epoch AI CSV, OpenRouter model list, HF dataset viewer for public datasets.

### 11.4 Hand-off checklist (tell Claude when each is done)

- [ ] `OPENALEX_API_KEY`, `OPENALEX_MAILTO` added to `.env` and GitHub Actions secrets
- [ ] `HF_TOKEN` (read-only) added to `.env` and secrets; gated-model terms accepted for the families you want covered
- [ ] `GH_TOKEN` added to `.env` only
- [ ] `S2_API_KEY` requested / added
- [ ] `AA_API_KEY` added to `.env` and secrets
- [ ] OpenReview profile created and approved
- [ ] Zenodo linked to GitHub
- [ ] Anonymous org created (can wait until Phase 7)

Prompt for Claude Code once these exist:
```
Add a .env.example listing every variable in plan §11 with empty values, make sure .env is in
.gitignore, update each pipeline script to read its key from the environment and to fall back to
the no-key tier (with a warning) when the key is missing, and reference the GitHub Actions
secrets in monthly-refresh.yml.
```

### 11.5 Safety notes

- Use **read-only** scopes everywhere; the HF token never needs write access, and the GitHub token is scoped to one repo.
- **No self-hosted runners.** The repo is public, so all workflows run on GitHub-hosted runners only. Keep "Require approval for all outside collaborators" on for fork workflows, and never expose secrets to `pull_request` workflows from forks.
- If a key ever lands in a commit, revoke it at the provider first, then clean the history.
- Rotate keys yearly; note the creation date next to each secret's name in a private note.
