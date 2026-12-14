# ACL RQ2: quantization and capability retention

`python paper-acl/analyses/rq2_quant.py` (or `make acl-rq2`) reads existing MEASURED data only and writes to
`paper-acl/generated/`:

| File | Use |
|---|---|
| `acl_rq2_numbers.tex` | `\AtlasSet{acl.rq2.*}` keys for `\AV{...}` |
| `fig_acl_quant.pdf/.png` | main figure, 4 panels (ladder, task type, embeddings vs quality, ranking stability) |
| `tab_acl_quant.tex` | main table: controlled comparisons, absolute change beside relative retention, Kendall tau |
| `tab_acl_rq2_{tasktype,ranks,ladder,provenance,provenance_llm}.tex` | appendix tables |
| `acl_rq2_provenance.csv` | one row per model x comparison, with a `missing` column |
| `acl_rq2_summary.json` | ladder, task-type and ranking results for other analyses |

Inputs: `curated/quant_retention_measured.csv` (MC ladders + KLD), `docs/reports/ifeval_recheck_run*.csv`
(via `paper/quant_pairs.py`), `docs/reports/gpqa_paired_*.json` + `gpqa_run*.csv`, `bench/results/*.csv`
(embedding nDCG@10: FP32, int8 dynamic, W4 simulated, converted GGUF), `data/measured/quality/rerank_*.csv`,
`docs/reports/memcheck_run*.csv`, and `site/data/atlas.json` (snapshot 2) for parameter counts and the
PREDICTED long-context memory block (`paper/longctx.py`). Nothing under `paper/` is written.

Draft text using the keys: `paper-acl/drafts/rq2_quantization.tex`.
