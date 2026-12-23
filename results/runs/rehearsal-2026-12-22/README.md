# Trial run of Friday's rebuild, 2026-12-22

A local rehearsal: nothing was merged, pushed or started on a runner. Branch codes in brackets are internal names.

## Method and limits
- Merged onto main 49b00c65, in this order: updates (7avse8), missing models (et5yvx as of PR 141), wrong records (gxhlg2),
  duplicates (qc85vt), scores (nk85w2), larger models (pzkp1j), speed predictions (yv4cpy), then missing-models/task-fixes.patch.
- The raw Hub data could not be downloaded here (storage host blocked), so the build inputs were reconstructed from the published atlas.json.
  Rebuilding with main's own code gives 5,501 of 5,507 models and the same top three everywhere. The 6 absent models are ones whose
  size is unknown in the reconstruction (their size came from a field the atlas does not publish), so they are an artefact.
- Not tested: anything that needs a new download. That means new scores, corrected weight sizes, the search for a replacement file, the
  phone-file rule, the 580 new models (PR 153, only checked for conflicts), leaderboard name decisions, duplicate detection for new models.
  License tier changes were not in any branch yet.

## Result, main's code vs all changes (same inputs)
| | main | combined |
|---|---|---|
| Models | 5,501 | 5,501 (none removed) |
| Run on a 16 GB PC or smaller (role edge) | 4,198 | 4,169 |
| Records | 17,629 | 17,162 |
| Measured speed entries | 3,015 | 2,857 (43 on files of other models, 115 withheld 16-bit) |
| atlas.json | 85.0 MB | 95.2 MB |
| Tests | | 168 passed; validate 0 errors |

38 models move from edge to reference (models-moving-to-reference.csv), 9 move the other way. Upper bound: a real rebuild searches for a correct file first.

## Conflicts
| Branches | File | Resolution used |
|---|---|---|
| duplicates x updates | tools/watch_releases.py | keep both (imports, --ledger and --lineage) |
| scores x wrong records | pipeline/build.py, tests/test_pipeline_units.py | keep both cell fields and both tests |
| speed predictions x scores | pipeline/build.py | keep **why and full_size_score |
| speed predictions x wrong records | pipeline/classify.py | keep both notes |
| task fixes x wrong records and scores tests | tests/test_pipeline_units.py | keep both tests |
| PR 153 x task fixes | curated/model_overrides.yaml | keep both lists |
| speed reports (8u6tar) x speed predictions | pipeline/estimate_speed.py | not resolved here |
| local kit (PR 143) x duplicates | kit/profile_from_atlas.py | not resolved here |
| site branches x duplicates | site/app.js, tools/split_atlas.py | not resolved here |
| site branches x updates | monthly-refresh.yml, docs/live_updates.md | not resolved here; keep landed=nochange and add data/changes to git add |

## Problems found
1. File size. GitHub refuses files over 100 MiB (104.86 MB). Combined build: 95.2 MB. Adding the 580 models of PR 153: roughly 98 to 101 MB
   (sizes guessed from names), before the week's daily additions. Coding the repeated `basis` text saves 3.3 MB, leaving out empty
   score_variant_id and full_size_score saves 2.3 MB.
2. Already live on main: quantized files are not listed under coding, reasoning and long documents even when their model is scored there
   (pipeline/normalize.py; the first loop does not record what it adds). 34 coding, 7 reasoning and 13 long-document models are affected.
   Fix: quantized-files-keep-tasks.patch (one line, 168 tests pass). On the combined build it changes the first pick in 29 task and
   device pairs. Caution: memory is computed for a 4k context, so the long-document picks on small devices would not fit a long document.
3. Task fixes: the coder pattern `(?<!en)` meant to skip "encoder" also skips "OpenCoder" (infly/OpenCoder-8B-Base gets no coding task).
4. pipeline/classify.py parses taxonomy.yaml several times per model (size_band -> edge_cfg). Over 2 minutes here before I stopped it, 7 seconds with edge_cfg cached.
5. Renamed repositories that same_model probably rejects wrongly (names only, not checked on the Hub): datalab-to/chandra (chandra-OCR-GGUF),
   aisingapore/Gemma-SEA-LION-v3-9B-IT (gemma2-9b-cpt-sea-lionv3-instruct), DeepHat/DeepHat-V1-7B (WhiteRabbitNeo-V3-7B), MBZUAI/AIN (MBZUAI-AIN-7B),
   llm-jp/llm-jp-4-vl-9b (llm-jp-4-vl-9b-GGUF-v0.1), soob3123/amoral-gemma3-4B-v1 (soob3123_amoral-gemma3-4B), nvidia Dory1.0-4B-BF16 (Dory1.0-4B-GGUF).
