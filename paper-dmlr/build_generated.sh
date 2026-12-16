#!/usr/bin/env bash
# Regenerate paper-dmlr/generated/ from pinned inputs:
#   code and measurement files at commit 3998dd9 (the arXiv r38 build), and
#   site/data/atlas.json from commit cd2fa04 (snapshot 2026-12, SHA-256 89ab9b4c...), or the
#   snapshot file named by SNAPSHOT_FILE (default snapshots/2026-12.2/atlas-2026-12.2.json; set it empty for cd2fa04).
# The numbers then equal the r38 build key for key. Later commits changed calibration.csv
# (more speed runs), which would move the speed numbers; do not generate from main.
set -euo pipefail
REPO=$(git -C "$(dirname "$0")" rev-parse --show-toplevel)
WT=${WT:-/tmp/atlas-dmlr-inputs}
CODE_COMMIT=3998dd9
SNAP_COMMIT=cd2fa04
SNAPSHOT_FILE=${SNAPSHOT_FILE:-snapshots/2026-12.2/atlas-2026-12.2.json}
rm -rf "$WT"; git -C "$REPO" worktree prune
git -C "$REPO" worktree add -f --detach "$WT" "$CODE_COMMIT" >/dev/null
if [ -n "${SNAPSHOT_FILE:-}" ]; then
  cp "$REPO/$SNAPSHOT_FILE" "$WT/site/data/atlas.json"
else
  git -C "$REPO" show "$SNAP_COMMIT:site/data/atlas.json" > "$WT/site/data/atlas.json"
fi
echo "atlas.json sha256: $(sha256sum "$WT/site/data/atlas.json" | cut -c1-16)"
cp "$WT/site/data/atlas.json" "$WT/site/data/atlas.snapshot.json"   # unfiltered copy, for checksums
python3 "$REPO/paper-dmlr/paper_inputs.py" "$WT/curated/headline_match_overrides.csv" /tmp/overrides_eligible.csv \
  "$WT/site/data/atlas.json"
cp /tmp/overrides_eligible.csv "$WT/curated/headline_match_overrides.csv"
OUT="$REPO/paper-dmlr/generated"
rm -rf "$OUT"; mkdir -p "$OUT"
(cd "$WT" && python3 "$REPO/paper-dmlr/dmlr_figures.py" --root "$WT" --atlas "$WT/site/data/atlas.json" --out "$OUT")
# Record the released snapshot (not only the filtered working copy) in provenance.json.
python3 - "$OUT/provenance.json" "$WT/site/data/atlas.snapshot.json" "${SNAPSHOT_FILE:-cd2fa04:site/data/atlas.json}" "$CODE_COMMIT" <<'PY'
import hashlib, json, sys
prov_path, snap, name, code = sys.argv[1:5]
prov = json.load(open(prov_path))
prov["snapshot"] = {"file": name, "sha256": hashlib.sha256(open(snap, "rb").read()).hexdigest(),
                    "note": "released snapshot as published; inputs.atlas is the working copy after "
                            "paper-dmlr/paper_inputs.py drops self-reported and chat-template-off scores"}
prov["code_commit"] = code
prov["command"] = "bash paper-dmlr/build_generated.sh"
json.dump(prov, open(prov_path, "w"), indent=2)
PY
# Optional (paper-nmi/build_all.sh): a second run under the NMI paper's fit and credit rules, into its own directory
if [ -n "${NMI_RULES_OUT:-}" ]; then
  rm -rf "$NMI_RULES_OUT"; mkdir -p "$NMI_RULES_OUT"
  (cd "$WT" && python3 "$REPO/paper-dmlr/dmlr_figures.py" --root "$WT" --atlas "$WT/site/data/atlas.json" \
     --out "$NMI_RULES_OUT" --nmi-rules "$WT/site/data/atlas.snapshot.json")
fi
git -C "$REPO" worktree remove --force "$WT"
