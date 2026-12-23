# Is the gap in outside scores growing or closing?

`PLAN.md` was written first, with the yearly totals already known.

## Found

| Outside score within 6 months of release | Released in 2024 | Released July 2025 to June 2026 | Verdict |
|---|---|---|---|
| Language | 30.0 to 35.1% of 413 | 0 to 0.4% of 254 | fell |
| Vision | 1.3 to 27.3% of 150 | 1.8 to 2.3% of 220 | cannot tell |
| Retrieval | 0 to 17.3% of 139 | 0 to 21.6% of 111 | cannot tell |
| Other areas | | | too few |

Each range runs from scores that surely came in time to scores that may have, because many sources do not date them.

- The fall in language is not caused by newer models having had less time. It also holds among the 50 most downloaded language models of each half-year.
- **It is mostly one leaderboard.** Of the 150 language models of 2024 with an outside score, 98 had only the Open LLM Leaderboard, which has since stopped. Without it, a fall is not established.
- Most small models never get a score in these sources: after 23 months, 20.1 to 24.9% of the 2024 releases have one.

## Limits

Over all areas the fall is not safe: it fails two of the planned checks. Release dates are upload dates on Hugging Face. The late share is already near zero, so a further fall could not be seen.

## Files

`gap.py` (shared rules), `analyze.py`, `check.py` (a separate recount), `ledger.py` and `test_gap.py`; `gap.json`, `history.csv` and `fig_gap_trend.png` with its source data. `fixed_sources.json` is the fixed list of sources and must not be made again. The scripts also need the build history cache, which is too large for this repository.
