# ACL analyses

`rq1_frontier.py` (RQ1 + RQ4): per-task local frontier under size caps, memory budgets, the 10 edge device tiers and
the commercial-license rule, with four evidence labels kept apart (Original / Measured / Predicted / Lossless), plus
score coverage by metric, size and downloads, reference age, and a threshold sensitivity table.

    python paper-acl/analyses/rq1_frontier.py            # snapshot 2: site/data/atlas.json (sha256 89ab9b4c...)

Reads only existing data (atlas snapshot, curated/, docs/reports/ IFEval and GPQA runs, bench/catalog.json); reuses
paper/figures.py helpers and paper/style.py by import and writes nothing under paper/. Outputs go to
`paper-acl/generated/`: `acl_rq1_numbers.tex` (`\AtlasSet{acl.rq1.*}`), `fig_acl_frontier.{pdf,png}`,
`tab_acl_frontier.tex` (main), `tab_acl_rq1_*.tex` (appendix), `acl_rq1_frontier.json` (every pick with model names).
Draft text: `paper-acl/drafts/rq1_rq4_results.tex`.
