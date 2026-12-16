#!/usr/bin/env bash
# Regenerate every number, table and figure of the NMI paper and its Supplementary Information, then typeset both.
# Run from anywhere inside the repository:  bash paper-nmi/build_all.sh
#
#   1. paper-dmlr/build_generated.sh   shared figure code and measurement inputs pinned at commit 3998dd9, applied
#                                      to the released snapshot below -> paper-dmlr/generated/; with NMI_RULES_OUT, a
#                                      second run under this paper's fit and credit rules (paper-nmi/rules_nmi.py), whose
#                                      frontier table, Fig. 1, replay, tier matrix, toolkit, reach grid and tenure are
#                                      copied to paper-nmi/generated/ (*_nmi.*, nmi_*.json, numbers_rules.tex)
#   2. paper-nmi/reach_bounds.py       bounds per metric, freshness        -> generated/numbers_rb.tex, nmi_bounds.json
#   3. paper-nmi/extra_checks.py       int8 WER, size audit and checks     -> generated/numbers_xc.tex
#   4. paper-nmi/safety_flags.py       safety-modified model flags         -> generated/numbers_safety.tex
#   5. paper-nmi/nmi_numbers.py        router numbers                      -> generated/numbers_nmi.tex
#   6. paper-nmi/nmi_figures.py        main-text figures (needs 2)
#   7. paper-nmi/si_tables.py          SI tables, tenure and freshness     -> generated/numbers_si.tex
#   8. latexmk main, si, main          (the second main pass resolves references into the SI)
#
# Requirements: Python 3.11+ with numpy, scipy, matplotlib, pandas, pyyaml; git; a TeX Live with latexmk.
set -euo pipefail
REPO=$(git -C "$(dirname "$0")" rev-parse --show-toplevel)
SNAPSHOT=${SNAPSHOT:-snapshots/2026-12.2/atlas-2026-12.2.json}
cd "$REPO"
echo "== snapshot $SNAPSHOT"
(cd "$(dirname "$SNAPSHOT")" && sha256sum -c "$(basename "$SNAPSHOT").sha256")
RULES_OUT=$(mktemp -d /tmp/atlas-nmi-rules.XXXXXX)
SNAPSHOT_FILE="$SNAPSHOT" NMI_RULES_OUT="$RULES_OUT" bash paper-dmlr/build_generated.sh
for f in tab_frontier.tex tab_x_retro.tex tab_frontier_design.tex tab_dmlr_frontier_names.tex tab_x_toolkit.tex fig_main_edge.pdf fig_x_retro.pdf fig_x_retro_grid.pdf fig_reach_measured.pdf; do
  cp "$RULES_OUT/$f" "paper-nmi/generated/${f%.*}_nmi.${f##*.}"
done
cp "$RULES_OUT/nmi_tenure.json" "$RULES_OUT/nmi_reach_grid.json" paper-nmi/generated/
cp "$RULES_OUT/numbers_nmi_rules.tex" paper-nmi/generated/numbers_rules.tex
rm -rf "$RULES_OUT"
for s in reach_bounds extra_checks safety_flags; do
  echo "== paper-nmi/$s.py"
  python3 "paper-nmi/$s.py" --atlas "$SNAPSHOT"
done
for s in nmi_numbers nmi_figures si_tables; do
  echo "== paper-nmi/$s.py"
  python3 "paper-nmi/$s.py"
done
cd "$REPO/paper-nmi"
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
latexmk -pdf -interaction=nonstopmode -halt-on-error si.tex
latexmk -pdf -g -interaction=nonstopmode -halt-on-error main.tex
# fail on undefined references or missing generated values (\PH placeholders print as red [..] boxes)
if grep -E "undefined|Rerun to get" main.log si.log | grep -v -E "^\S+:\s*$"; then
  echo "build_all: undefined references (see above)"; exit 1
fi
echo "build_all: main.pdf and si.pdf built from $SNAPSHOT at commit $(git -C "$REPO" rev-parse --short HEAD)"
