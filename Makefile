PY ?= python3

.PHONY: help install ingest lit build validate site test clean figures paper

help:
	@echo "install   install the package and dev deps"
	@echo "ingest    pull raw data (HF Hub, benchmarks, OpenAlex) into raw/"
	@echo "lit       literature sweep (OpenAlex/arXiv/S2) -> data/lit, then triage"
	@echo "build     classify, estimate, normalize, merge -> site/data/atlas.json"
	@echo "validate  check config files, fixtures and atlas.json against the schema"
	@echo "site      serve site/ locally on http://localhost:8000"
	@echo "figures   regenerate every paper/site figure, table and number (paper/figures.py)"
	@echo "paper     figures + review sheet + LaTeX build of paper/main.pdf"

install:
	$(PY) -m pip install -e ".[dev]"

ingest:
	$(PY) -m pipeline.ingest_hf
	$(PY) -m pipeline.ingest_benchmarks

lit:
	$(PY) -m pipeline.ingest_openalex --out-dir data/lit
	$(PY) -m pipeline.triage_lit

build:
	$(PY) -m pipeline.classify
	$(PY) -m pipeline.estimate_speed
	$(PY) -m pipeline.normalize
	$(PY) -m pipeline.build

validate:
	$(PY) -m pipeline.validate

site:
	cd site && $(PY) -m http.server 8000

test: validate

figures:
	$(PY) paper/figures.py

paper: figures
	$(PY) paper/review_sheet.py
	cd paper && latexmk -pdf -interaction=nonstopmode main.tex

clean:
	rm -rf raw cache
