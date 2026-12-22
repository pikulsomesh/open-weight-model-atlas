# Blind planner requests

540 user requests in two batches, with a gold list of steps, for testing the hot-swap planner on requests it was not tuned on.

- Written on 2026-12-22 by a separate model session that was told not to open this repository,
  before the planner rewrite started. One author, no second annotator, English only.
- `dev.jsonl` (120): used to improve the planner. Scores on it are optimistic.
- `test.jsonl` (120): held out. Do not read it while working on the planner.
  `blind_eval.py --half test` prints totals only, never items.
- `dev2.jsonl` and `test2.jsonl` (150 each): second batch, another author, same rules. The planner was
  scored on both before any tuning on `dev2`. `test2` is held out like `test`.
- About a fifth of the items are deliberately misleading ("paint a picture of the economy").

SHA-256 at creation: dev `70d891a0166fb6cf31b09be1ccc1690f7541642eac06f40853de40ea2338a498`,
test `60e1b7a0fcf1527d95ba2dc2d2c2c7fdac1f5915df959de08adae46a3d3bb6d5`,
dev2 `e8be09eeb891fc7ff69d654af3ad5a0d5328072142b1b009b5cc665243bab0ff`,
test2 `e75599cbebae31a4eed256053dfeb1a53f5f94ec4a112ca5289aa23299ca7065`.
Scores: `docs/hotswap_design.md` §8.
