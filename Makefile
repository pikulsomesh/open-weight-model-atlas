PY ?= python3

.PHONY: help install ingest lit build coverage license-batches data validate site test clean figures paper croissant quant-pairs acl-rq2

help:
	@echo "install   install the package and dev deps"
	@echo "ingest    pull raw data (HF Hub, benchmarks, OpenAlex) into raw/"
	@echo "lit       literature sweep (OpenAlex/arXiv/S2) -> data/lit, then triage"
	@echo "build     classify, estimate, normalize, merge -> site/data/atlas.json"
	@echo "coverage  audit every v1 sub-area by evidence level; write gap queues (tools/coverage_audit.py)"
	@echo "license-batches  export license texts for the Phase 4 audit"
	@echo "data      ingest + build + license-batches + validate (what CI runs)"
	@echo "validate  check config files, fixtures and atlas.json against the schema"
	@echo "site      serve site/ locally on http://localhost:8000"
	@echo "croissant Croissant 1.0 + RAI record for the snapshot -> paper/metadata/croissant.json"
	@echo "figures   regenerate every paper/site figure, table and number (paper/figures.py)"
	@echo "paper     figures + review sheet + LaTeX build of paper/main.pdf"

install:
	$(PY) -m pip install -e ".[dev]"

ingest:
	$(PY) -m pipeline.ingest_benchmarks --skip hf_model_index
	$(PY) -m pipeline.ingest_hf --extras-from-benchmarks
	$(PY) -m pipeline.ingest_benchmarks --only hf_model_index --append

lit:
	$(PY) -m pipeline.ingest_openalex --out-dir data/lit
	$(PY) -m pipeline.triage_lit

build:
	$(PY) -m pipeline.match_models
	$(PY) -m pipeline.classify
	$(PY) -m pipeline.estimate_speed
	$(PY) -m pipeline.normalize
	$(PY) -m pipeline.build

coverage:
	$(PY) tools/coverage_audit.py

license-batches:
	$(PY) -m pipeline.export_license_batch

data: ingest build license-batches validate

validate:
	$(PY) -m pipeline.validate
	$(PY) tools/check_anonymity.py site

site:
	cd site && $(PY) -m http.server 8000

test:
	$(PY) -m pytest -q tests
	$(PY) -m pipeline.validate

croissant:
	$(PY) tools/build_croissant.py

figures:
	$(PY) paper/figures.py

robustness:
	$(PY) paper/robustness.py

quant-pairs:
	$(PY) paper/quant_pairs.py

paper: figures
	$(PY) paper/review_sheet.py
	cd paper && latexmk -pdf -interaction=nonstopmode main.tex

clean:
	rm -rf raw cache

acl-rq2:  ## ACL RQ2 quantization study (existing data only) -> paper-acl/generated/
	$(PY) paper-acl/analyses/rq2_quant.py
