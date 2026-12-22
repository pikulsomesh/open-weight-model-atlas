# Mixture-of-experts models that run partly outside memory

A mixture-of-experts (MoE) model uses only a few of its experts for each token. The atlas fit rule asks for
the whole file in memory, so it leaves out models that people do run by keeping experts elsewhere. The model
finder lists those in a box of their own. They never enter fit counts, cells, top picks or `counts.json`,
and every fit and speed in the box is PREDICTED.

## Inputs

- **File sizes, PUBLISHED:** `bench/moe/layout.py` reads the header of one 4-bit GGUF file per model and adds
  up the expert tensors (the ones llama.cpp's `--cpu-moe` moves) and all other tensors. Shared experts count as
  "other", because every token uses them. A `per_layer_token_embd` table (Qwen4) is kept apart as a lookup table:
  llama.cpp reads the few rows a token needs from the SSD, so it takes no memory in the rule. Models without a readable 4-bit GGUF file are not listed.
- **Conversation memory and overhead:** the same values as the normal fit rule, at the context the visitor picks.
- **Rule settings:** `config/moe_rule.yaml`.

`tools/build_moe_fit.py` writes them to `site/data/moe.json`; `site/moe.js` applies the rule.

## Rule

Notation: `F` file, `E` experts, `O` everything else except a lookup table, `K` conversation memory plus overhead,
`U` usable memory of the device, `R` main memory of the PC, all in GB. A model is considered only if it does not fit whole (`O + E + K > U`).

| Mode | Devices | Listed when |
|---|---|---|
| Experts in main memory | Graphics cards | `O + K <= 0.9 U`, and the experts that do not fit beside them are at most `0.9 (R - 4)` |
| Experts on the SSD | CPU, Apple and Jetson devices | `0.9 U - O - K >= 0.5 E` |

Phones and single-board computers are left out: their storage is slow and no common app offers this.

## Speed

Time per token = bytes read from each place / that place's effective speed. `a` is the expert bytes one token
uses (`E` times experts used / experts), and `m` the share of `E` that is not in the fast place.

- Graphics card: `a m / RAM + (O + a (1 - m)) / card`
- SSD: `(O + a) / RAM + a m x / SSD`, where `x` corrects for popular experts staying in memory

The slow and fast ends use the slow and fast inputs in `config/moe_rule.yaml`.

### Graphics card inputs: published timings, not ours

Free runners have no graphics card. With main memory at 0.8 and the card at 0.6 of its rated bandwidth, the
formula reproduces seven llama-bench results for Q4_K_M files published by
[insiderllm.com](https://insiderllm.com/guides/qwen-4-35b-a3b-rtx-3090-3060/):

| Model | Card, main memory | Experts in main memory | Published tokens/s | Formula / published |
|---|---|---|---|---|
| Qwen3.6 35B-A3B | RTX 3060, DDR4-2133 | all | 28.4 | 1.00 |
| Qwen3.6 35B-A3B | RTX 3060, DDR4-2133 | 24 of 40 layers | 39.4 | 0.94 |
| Qwen4 35B-A3B | RTX 3060, DDR4-2133 | all | 24.8 | 1.03 |
| Qwen4 35B-A3B | RTX 3060, DDR4-2133 | 24 of 40 layers | 33.7 | 0.97 |
| Qwen4 35B-A3B | RTX 3090, DDR4-3000 | all | 41.6 | 1.05 |
| Qwen4 35B-A3B | RTX 3090, DDR4-3000 | none | 126.6 | 1.16 |
| Qwen3.6 35B-A3B | RTX 3090, DDR4-3000 | none | 173.2 | 1.00 |

The two factors were chosen on these same results, so this is a fit, not a test. Other people's PCs do worse:
[22.9 tokens/s](https://jeanfbrito.github.io/posts/running-qwen3.6-35b-moe-rtx3060-ncmoe/) for a 3-bit Qwen3.6 on an
RTX 3060, and [14.95](https://www.developersdigest.tech/blog/llama-cpp-moe-offload-n-cpu-moe-vs-moe-cache-2026) for a
3-bit Qwen3.8 Flash on an RTX 5060 Ti, where the formula gives two to three times as much. The slow end is therefore
set well below the fitted values (18 GB/s for main memory, 100 GB/s for the card). The fast end is DDR5-5600 memory
and a 448 GB/s card at the fitted factors.

### SSD inputs: measured here

`.github/workflows/moe-memory.yml` runs `bench/moe/memory_test.py` on free 4-core, 16 GB Linux runners: five real
prompts, 64 tokens each, with a hard memory limit that also counts cached file pages, so weights beyond the limit are
re-read from disk. The first reply (cold cache) is left out of the mean. Results: `bench/moe/results/`.

| Model (4-bit file) | Memory used | Experts in memory | Writing, tokens/s | Reading the prompt, tokens/s | Disk read per token |
|---|---|---|---|---|---|
| gpt-oss-20b (12.1 GB) | 12.5 GB | nearly all | 6.1 ± 0.0 | 16.1 | 0 MB |
| | 9.7 GB | 67% | 4.9 ± 0.3 | 11.7 | 32 MB |
| | 7.5 GB | 46% | 3.2 ± 0.6 | 6.6 | 97 MB |
| Qwen3 30B-A3B (18.6 GB) | 16.2 GB | 81% | 6.0 ± 1.5 | 6.1 | 14 MB |
| | 12.9 GB | 63% | 4.0 ± 1.0 | 2.2 | 66 MB |
| | 10.7 GB | 50% | 2.4 ± 0.8 | 1.3 | 119 MB |
| Qwen3.6 35B-A3B (22.7 GB) | 16.2 GB | 63% | 3.5 ± 0.6 | 3.2 | 32 MB |
| | 12.9 GB | 47% | 2.1 ± 0.4 | 2.4 | 86 MB |
| LFM2.5 8B-A1B (5.2 GB) | 5.3 GB | nearly all | 19.9 ± 0.4 | 44.9 | 0 MB |
| | 4.8 GB | 80% | 14.9 ± 0.9 | 20.9 | 6 MB |
| | 3.8 GB | 57% | 7.3 ± 0.9 | 6.6 | 49 MB |
| | 2.7 GB | 34% | 2.8 ± 0.3 | 3.1 | 142 MB |
| Control without experts: Qwen3 8B (5.0 GB) | 5.8 GB | - | 4.6 ± 0.0 | 18.6 | 0 MB |
| | 3.8 GB | - | 0.11 ± 0.01 | 2.5 | 2,644 MB |
| | 2.7 GB | - | 0.06 ± 0.00 | 1.4 | 3,249 MB |

± is the standard deviation over four replies (two for the limited control). The models ran on different machines, with disks of about 500 MB/s
(gpt-oss), 255 MB/s (Qwen3 30B), 290 to 410 MB/s (Qwen3.6 35B) and 417 MB/s (the other two), slower than a laptop's NVMe SSD. "Experts in memory" is worked out from the memory used.

What this supports:

- With about half or more of the experts in memory, reads per token were 0.05 to 0.26 of what evenly used experts
  would need (0.37 with a third in memory). The rule uses 0.1 to 0.35, wider on the
  slow side because five short prompts in a row keep the same experts warm.
- With the same 3.8 GB of memory and files of about 5 GB, the mixture-of-experts model kept 37% of its speed and the
  ordinary model 2.5%. That is why the box lists mixture-of-experts models only.
- With about half the experts in memory (46% to 57%), writing kept 37% to 53% of the best-case speed (Qwen3.6 35B has no best
  case here: it never fits whole), so the rule stops there.
- The predicted range starts at a 500 MB/s disk. Qwen3.6 35B at 12.9 GB wrote 2.1 tokens/s on a slower one, just under
  the 2.2 the slow end gives, so a slow disk can fall below the range.
- Reading the prompt slows down much more than writing.

Not tested: NVMe drives, Macs, long prompts, and any graphics card.
