# Fixes for the next snapshot (after 2026-12.2)

Snapshot 2026-12.2 is released as is and is not changed. The defects below were found in review (cold round 3).
The NMI analysis corrects the first two in `paper-nmi/reach_bounds.py` (scenario `defects`) and lists all of them in
the SI note "Known defects in snapshot 2026-12.2" (`paper-nmi/si/note_errata.tex`).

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
3. **Unlinked first-party precision variants (R10).** Link a repository named `<original>-fp8` (and the other
   suffixes) to its original when the original is cataloged and the organization is the same: set `base_model`
   and catalog it as a quantized file of the original rather than a separate model (it then leaves the edge count).
   Example: `black-forest-labs/FLUX.2-klein-4b-fp8` and `-nvfp4` (original `FLUX.2-klein-4B`). For other
   organizations (DFloat11, drbaph, 1038lab) only set `base_model`, so license inheritance (R6) applies.
4. **Hand-set tier more permissive than the base.** `nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16` is tier A (curated)
   while its declared base `nvidia/NVIDIA-Nemotron-Nano-9B-v2` is tier B. Re-read both license texts and either
   fix the curated tier or record why the 4B model is not bound by the base's terms. Consider a report-only
   variant of R6 for curated tiers.
5. **Fit-alone extrapolated files.** Not a snapshot field. If the catalog ever stores extrapolated files, they must
   carry `evidence: PREDICTED` on `disk_gb` and `min_mem_gb`.

After each fix: rebuild offline from the archived raw inputs, run `tools/check_snapshot_rules.py` (R1-R10), and list
the changes in the snapshot's `CHANGELOG.md`.
