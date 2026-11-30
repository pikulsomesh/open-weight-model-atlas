PY ?= python3

.PHONY: help install ingest build validate site test clean

help:
	@echo "install   install the package and dev deps"
	@echo "ingest    pull raw data (HF Hub, benchmarks, OpenAlex) into raw/"
	@echo "build     classify, estimate, normalize, merge -> site/data/atlas.json"
	@echo "validate  check config files, fixtures and atlas.json against the schema"
	@echo "site      serve site/ locally on http://localhost:8000"

install:
	$(PY) -m pip install -e ".[dev]"

ingest:
	$(PY) -m pipeline.ingest_hf
	$(PY) -m pipeline.ingest_benchmarks
	$(PY) -m pipeline.ingest_openalex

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

clean:
	rm -rf raw cache
