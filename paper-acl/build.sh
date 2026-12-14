#!/usr/bin/env bash
# Build the ACL paper: shared ICML generators (snapshot 2), the ACL analyses, then LaTeX.
# Usage (from repo root or paper-acl/):  bash paper-acl/build.sh [--no-data]
set -euo pipefail
cd "$(dirname "$0")/.."
if [[ "${1:-}" != "--no-data" ]]; then
  python paper/figures.py
  python paper-acl/analyses/coverage.py
  python paper-acl/analyses/rq1_frontier.py
  python paper-acl/analyses/rq2_quant.py
  python paper-acl/analyses/rq3_selection.py
fi
cd paper-acl
TEXINPUTS=./acl_style//: BSTINPUTS=./acl_style//: latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex >/dev/null || { tail -40 main.log; exit 1; }
TEXINPUTS=./acl_style//: BSTINPUTS=./acl_style//: latexmk -pdf -interaction=nonstopmode -jobname=main_submission \
  -pdflatex='pdflatex %O "\def\ATLASSUBMISSION{}\input{%S}"' main.tex >/dev/null || { tail -40 main_submission.log; exit 1; }
echo "built paper-acl/main.pdf and paper-acl/main_submission.pdf"
