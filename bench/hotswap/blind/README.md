# Blind planner requests

240 user requests with a gold list of steps, for testing the hot-swap planner on requests it was not tuned on.

- Written on 2026-12-22 by a separate model session that was told not to open this repository,
  before the planner rewrite started. One author, no second annotator, English only.
- `dev.jsonl` (120): used to improve the planner. Scores on it are optimistic.
- `test.jsonl` (120): held out. Do not read it while working on the planner.
  `blind_eval.py --half test` prints totals only, never items.
- About a fifth of the items are deliberately misleading ("paint a picture of the economy").

SHA-256 at creation: dev `70d891a0166fb6cf31b09be1ccc1690f7541642eac06f40853de40ea2338a498`,
test `60e1b7a0fcf1527d95ba2dc2d2c2c7fdac1f5915df959de08adae46a3d3bb6d5`.
Scores: `docs/hotswap_design.md` §8.
