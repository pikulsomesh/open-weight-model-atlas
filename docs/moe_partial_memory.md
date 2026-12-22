# Mixture-of-experts models that run partly outside memory

A mixture-of-experts (MoE) model uses only a few of its experts for each token. The atlas fit rule asks for
the whole file in memory, so it leaves out models that people do run by keeping experts elsewhere. The model
finder lists those in a box of their own. They never enter fit counts, cells, top picks or `counts.json`,
and every fit and speed in the box is PREDICTED.

## Inputs

- **File sizes, PUBLISHED:** `bench/moe/layout.py` reads the header of one 4-bit GGUF file per model and adds
  up the expert tensors (the ones llama.cpp's `--cpu-moe` moves) and all other tensors. Shared experts count as
  "other", because every token uses them. Models without a readable 4-bit GGUF file are not listed.
- **Conversation memory and overhead:** the same values as the normal fit rule, at the context the visitor picks.
- **Rule settings:** `config/moe_rule.yaml`.

`tools/build_moe_fit.py` writes them to `site/data/moe.json`; `site/moe.js` applies the rule.

## Rule

Notation: `F` file, `E` experts, `O = F - E` everything else, `K` conversation memory plus overhead,
`U` usable memory of the device, `R` main memory of the PC, all in GB. A model is considered only if it does not fit whole (`F + K > U`).

| Mode | Devices | Listed when |
|---|---|---|
| Experts in main memory | Graphics cards | `O + K <= 0.9 U`, and the experts that do not fit beside them are at most `0.9 (R - 4)` |
| Experts on the SSD | CPU, Apple and Jetson devices | `0.9 U - O - K >= 0.5 E` |

Phones and single-board computers are left out: their storage is slow and no common app offers this.

## Speed

Per token, the time is the bytes read from each place divided by that place's speed. The slow and fast ends of
the range use slow and fast inputs from `config/moe_rule.yaml`. While those are `null` the site says "speed not
estimated yet". They are filled in only from the test below.

## Test

`.github/workflows/moe-memory.yml` runs `bench/moe/memory_test.py` on a free 4-core, 16 GB Linux runner: real
prompts, with a hard memory limit that also counts cached file pages, so weights beyond the limit are re-read
from disk. A dense model of similar size is the control. Free runners have no graphics card, so the first mode
cannot be tested there.
