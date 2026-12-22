# Fixes for the next snapshot (after 2026-12.2)

Snapshot 2026-12.2 is released as is and is not changed. The defects below were found in a data audit and are fixed in the next snapshot.

Already in place (report only, never fail a build):

- `tools/check_snapshot_rules.py` R9 (bits per weight > 33, or < 1 for original weights; load-time int8 skipped)
  and R10 (an `-fp8` / `-nvfp4` / `-fp4` / `-int8` / `-int4` / `-df11` copy of a cataloged model without a
  `base_model` link). On 2026-12.2: R9 188 records, R10 31 repositories.
- `pipeline/validate.py` prints R9 and R10 as warnings for `site/data/atlas.json`.

To do in the pipeline before the next snapshot (not done yet: each changes records and needs a reviewed rebuild):

1. **Duplicate weight files (R9 high).** `pipeline/ingest_hf.py` (`weight_bytes_by_component`) already prefers one
   serialization (safetensors over bin) and the fp16 copy in Diffusers folders, but still sums duplicates that pass
   those filters (for example `model.safetensors` beside a sharded copy, a root copy beside a subfolder copy, or
   bundled component checkpoints). Count one copy per checkpoint; check the musicgen-medium file list first. Then `pipeline/classify.py` should stop the record from
   setting fit when bits per weight is still above 33 (mark `min_mem_gb` null and add a note). Example:
   `facebook/musicgen-medium` (63.8 bits per weight, 11.96 GB for 1.5B). Target: R9 high = 0, or every remaining
   record explained in `curated/`.
2. **Implausible parameter counts (R9 high).** `pipeline/classify.py` treats a Hub count as broken only above 1,000
   bytes per parameter. Lower the bar to 33 bits per weight (4.1 bytes) when the file list holds one checkpoint copy
   (after fix 1), and take the count from the name or the base model instead. Example:
   `DFloat11/Wan2.2-I2V-A14B-DF11` (0.233B, 668 bits per weight) puts a 27B model in the edge set. Also
   `OpenGVLab/InternVL3_5-GPT-OSS-20B-A4B-Preview` (0.392B) and `SupraLabs/Supra2-100M-Base` (16 GB file).
3. **Unlinked first-party precision variants (R10): labelled, not removed.** `tools/build_lineage.py` compares weight
   files and writes `site/data/lineage.json`, where a precision copy has kind `copy` and `same_as` names its original,
   whatever organization published it. The catalog records keep an empty `base_model`, so R10 still lists them. Two
   steps are left: read `base_model` from this file in `pipeline/classify.py` so that license inheritance (R6)
   applies, and decide whether these entries stay separate models (moving them changes the edge count, so list them
   for the owner first).
4. **Hand-set tier more permissive than the base.** `nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16` is tier A (curated)
   while its declared base `nvidia/NVIDIA-Nemotron-Nano-9B-v2` is tier B. Re-read both license texts and either
   fix the curated tier or record why the 4B model is not bound by the base's terms. Consider a report-only
   variant of R6 for curated tiers.
5. **Fit-alone extrapolated files.** Not a snapshot field. If the catalog ever stores extrapolated files, they must
   carry `evidence: PREDICTED` on `disk_gb` and `min_mem_gb`.

After each fix: rebuild offline from the archived raw inputs, run `tools/check_snapshot_rules.py` (R1-R10), and list
the changes in the snapshot's `CHANGELOG.md`.

## Record audit, 2026-12-22

Every cataloged repository was checked against the Hub (7,520 repositories, `tools/record_audit.py`). In place in the
pipeline, so the next rebuild applies them:

- Items 1 and 2 above: one copy per checkpoint, and parameter counts taken from the tensors, the name or the file size
  when the Hub count is broken (`settle_params`, `one_copy`).
- A quantized file must belong to the model it is listed under (`pipeline/variant_match.py`,
  `curated/variant_aliases.yaml`). 136 files belonged to another model and 11 were draft heads or projectors.
- The Hub's placeholder creation date (2022-03-02) is no longer shown as a release date (325 models).
- Scores from model cards are put on the scale of their metric.
- Image models tagged text-generation (LLaVA, VILA, Idefics and similar) are listed under image questions.
- Three measured scores that did not test the named model are left out (`curated/measurement_exclusions.csv`).
- Helper repositories (draft heads, adapters, single parts) are no longer admitted (`pipeline/helper_repos.py`).
- A model's size counts everything it needs to run (`pipeline/whole_size.py`, decided 2026-12-22): text encoders, VAEs and
  the base model of an adapter. Diffusers repositories are summed from their component folders; single files and adapters are
  listed in `curated/whole_sizes.csv`. R19 lists small image, video and music models whose parts are not known. Totals are
  PREDICTED. 17 repositories are marked unconfirmed there because their model card does not name the missing parts.

- GGUF files that an author ships beside the original weights are listed as files of that model.

Checks added: R11, R12 and R14 stop a build; R13, R15, R16 and R17 are reported.

Still open:

1. **Old leaderboards (R17).** Newest dated score: BigCodeBench 2025-04, OmniBench 2025-03. The atlas holds no score date for
   MMAU, MTEB, VoiceBench, LongBench v2, RULER, Video-MME and ImageNet. IFEval's best open model still comes from the 2024
   leaderboard, although newer model cards report scores. Each needs a newer source or a stated date.
2. **`Laxhar/noobai-XL-1.1` CLIPScore 19.8** is well below every other image model (next lowest 25.8). It was run for 15
   steps on 32 prompts. Run it again before using it.
3. **Nine leaderboard names** in `curated/match_review.csv` do not say whether the base or the chat model was tested.
4. **Four draft heads** (LiquidAI LFM3 DFlash2 and DSpark) entered before the rule. They are on the helper list and leave with
   the next full rebuild.
