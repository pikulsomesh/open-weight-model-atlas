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
  python paper-acl/analyses/protocol_derived.py
fi
cd paper-acl
# Embed matplotlib's core-14 Helvetica in every ACL figure (ARR requires embedded fonts).
for f in generated/fig_acl_*.pdf; do
  if pdffonts "$f" 2>/dev/null | awk 'NR>2 && $(NF-4)=="no"{bad=1} END{exit !bad}'; then
    gs -q -dNOPAUSE -dBATCH -dSAFER -sDEVICE=pdfwrite -dEmbedAllFonts=true -dSubsetFonts=true \
      -dCompatibilityLevel=1.5 -dAutoRotatePages=/None -dPDFSETTINGS=/prepress -sOutputFile="$f.tmp" \
      -c "<</NeverEmbed [ ]>> setdistillerparams" -f "$f" && mv "$f.tmp" "$f"
  fi
done
TEXINPUTS=./acl_style//: BSTINPUTS=./acl_style//: latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex >/dev/null || { tail -40 main.log; exit 1; }
TEXINPUTS=./acl_style//: BSTINPUTS=./acl_style//: latexmk -pdf -interaction=nonstopmode -jobname=main_submission \
  -pdflatex='pdflatex %O "\def\ATLASSUBMISSION{}\input{%S}"' main.tex >/dev/null || { tail -40 main_submission.log; exit 1; }
echo "built paper-acl/main.pdf and paper-acl/main_submission.pdf"
