# On-demand model router: design and pilot

*Status: design + pilot prototype with measured results, 2026-12-01. Not part of the frozen Phase 1 definitions and not on the ICML critical path. Code: `router/`, benchmark: `bench/router/`, workflow: `.github/workflows/router-bench.yml`.*

## 1. The idea and the hypothesis

The end product of the atlas is a local "Swiss-army knife": many small, focused open-weight models sit on disk, and only the one a request needs is loaded into memory, used, and unloaded. A small, fast router model decides which one. Storage is cheap; memory and compute are spent only when needed.

The hypothesis to test is about **quality first, not compute**:

> For a mixed stream of requests, a set of focused small models (for example three 1–3B specialists), each loaded on demand, answers better than one bigger generalist that is always loaded. A big model is used only where the atlas says it is the best model for that sub-area.

Speed and memory matter only as constraints: the routed system must still feel responsive and must fit in the memory that is actually free.

## 2. Architecture

```
request ──► front end ──► (1) modality from the request itself
                              no attachment → text, audio → speech, image → vision …
                         ──► (2) router model, always resident (Julia-1, 144M)
                              picks the sub-area inside that area (+ a difficulty score)
                         ──► (3) decision tree built from atlas.json
                              sub-area → candidates ordered by norm_score,
                              filtered by license tier and compute fit
                         ──► (4) memory probe (free RAM/VRAM now)
                              first candidate that fits = chosen; others = fallback chain
                         ──► (5) loader: start model server, answer, unload
                              (own manager / llama-swap / llama-server router mode / Ollama keep_alive=0)
```

Design choices:

- **Modality is not a router question when the request already tells you.** A front end knows whether audio or an image is attached. Asking a 144M model to guess the modality from text alone wastes accuracy (see §8). The router answers the part that needs language understanding: which task inside the modality.
- **The router model stays resident; specialists do not.** The router is small (Julia-1: 550 MiB FP32) and is needed on every request. Loading it per request would add about 8–10 s on a 4-core runner.
- **The tree is the atlas taxonomy.** Level-1 labels are `config/taxonomy.yaml` areas, level-2 labels are its v1 sub-areas (20 routable since taxonomy v0.2.1, exactly Julia-1's 20-option limit; the pilot's routing results in §8 used the 15 labels of v0.2.0). `text.small_edge` (a size view), `text.long_context` (decided from input length) and `multimodal.generalist` (a model type, not a request type) are not router labels (`router/tree.py: NOT_ROUTABLE`).
- **Level 3 is not a model decision.** Once the sub-area is known, the choice is a lookup in atlas data: candidates in `norm_score` order, filtered by license tier and by what fits in free memory. Until `atlas.json` has real records, `router/catalog.yaml` supplies the chains.

## 3. Router model candidates (sub-1B, open weights)

| Candidate | Size | License | Type | Notes |
|---|---|---|---|---|
| **Julia-1** (`SupersonicLabs/Julia-1`) | 144.3M | Apache-2.0 (model card) | Encoder (mmBERT-small, ModernBERT) + decision head | "state + question + 2–20 options → one option" with probabilities; also `score` (rubric index) and `noul` (yes/no). Card reports 73.15% on its typed-decisions set vs 72.70% for its reference model "Jev". **Not a thinking or generative model**: the card says it "is not a chat or text-generation model". Runs on CPU; FP32 weights 550.5 MiB; ONNX/WebGPU export in `SupersonicLabs/Julia-1-ONNX`. Installed from the HF repo (`pip install -e ./Julia-1`, package `supersonic-julia`, import `julia`). |
| Sentence-embedding router (`sentence-transformers/all-MiniLM-L6-v2`) | 22M | Apache-2.0 | Embedding similarity to option descriptions | The "semantic router" pattern. Zero training, very fast, no reasoning. Baseline. |
| Small generative LLM as router (`Qwen/Qwen2.5-0.5B-Instruct`, grammar-constrained to the label set) | 0.5B | Apache-2.0 | Generative, one label out | The "ask a small LLM" pattern. Slower than an encoder, more flexible. Baseline. |
| Keyword rules | 0 | — | Regex | Floor any model router must beat. |
| `Phocinae/Phocinae-Largha-150M-v1` | 144.3M | UNVERIFIED | Same mmBERT-small base, decision model | A second decision model of the same shape (PerryLink). Not tested yet. |

Existing routers that informed the design but are not used as components:

- **OpenRouter Auto Router** is a hosted service. Its current docs describe "a fast decision model" that "rates eleven aspects of the request in one call" (task kind, whether the task just changed, difficulty, whether speed matters, whether vision or codebase knowledge is needed, whether a bigger model or more thinking would help), then weighs that against live prices, cache status and benchmark performance ([docs](https://openrouter.ai/docs/guides/routing/routers/auto-router.md), [Nov 2026 post](https://openrouter.ai/blog/announcements/auto-and-auto-code-routers/)). The decision model is not named, not open, and has no local option. **What we borrow:** the shape (one fast multi-question rating call, then a policy that combines the rating with external data). In our case the external data is the atlas (quality per sub-area, license tier, compute fit) and the live free-memory reading instead of prices. The `difficulty` score question in `router/decide.py` is the first of those rating aspects; "task changed" (for keeping a model loaded across turns) is a natural second.
- **RouteLLM-style strong/weak routers** decide only between two models. Our problem has many specialists, so they do not fit directly.

## 4. Decision tree from atlas.json

`router/tree.py` builds:

1. **Area** (Julia-1 `choice`, or given by the front end): text, speech, vision, image_generation, retrieval (v1 scope).
2. **Sub-area** (Julia-1 `choice` inside the area, plus a `score` question for difficulty on a 3-level rubric).
3. **Candidates**: atlas records with `norm_score[sub_area]`, sorted high to low. Filters applied before memory: license tier (user setting, for example "A–B only"), `compute_fit` for the user's tier, and the availability of a runnable variant (a GGUF or other local format). The catalog adds the run recipe the atlas does not store.

Option wording matters a lot for Julia-1: the taxonomy definitions describe *models* ("Generating natural speech from text…"), while the router scores a *request* against the option text. `router/decide.py: REQUEST_TEXT` rewrites each sub-area as what a user asking for it wants. The probe in §8 measures the difference.

## 5. Memory-aware selection and fallback tiers

`router/memory.py`:

- Free memory is `psutil.virtual_memory().available` at decision time (on Apple Silicon this is unified memory; a CUDA build would read free VRAM through NVML instead).
- Each candidate carries the memory it needs when loaded. The pilot uses the llama-server resident set size **measured** on the GitHub runner at 4k context (1.5B Q4_K_M: about 2.0 GB; 7B Q4_K_M: about 8.1–8.3 GB). The atlas `min_mem_gb` replaces this once Phase 5 measures it.
- A reserve (1 GB, ASSUMPTION) stays free for the OS, router and server.
- **Walk the chain best-first and take the first model that fits.** Example: 5 GB free, 1 GB reserve → 4 GB budget → a 7B Q4 (8 GB) is skipped and the next candidate is used; the skip and its reason are logged.

Fallback tiers, in order:

| Tier | What | When |
|---|---|---|
| T0 | Best specialist for the sub-area (atlas rank 1 that fits) | Default |
| T1 | Next specialist in the chain | T0 does not fit, fails to load, or times out |
| T2 | Small generalist (the text.chat model) | No specialist fits, or the router's confidence is below a threshold |
| T3 | Large generalist | Only if the atlas ranks it best in that sub-area **and** it fits. Never a default "for everything" model. |
| — | Refuse with a reason ("needs ~8 GB, 4 GB usable") | Nothing fits |

The difficulty score can move a request up the chain (prefer a larger candidate for "hard"), but only among candidates the atlas already lists for that sub-area.

## 6. Serving options

| Option | How on-demand loading works | Fit |
|---|---|---|
| **Own process manager** (`router/serve.py`, used in the pilot) | Start `llama-server` for the chosen GGUF, wait for `/health`, stream the answer, terminate. | Full control and exact timing. Used for measurement. |
| **llama-swap** | Proxy in front of OpenAI-compatible servers; starts the server for the requested model and stops the previous one. `ttl` unloads after idle; `matrix` allows several models at once; unload API `POST /api/models/unload` ([README](https://raw.githubusercontent.com/mostlygeek/llama-swap/main/README.md)). License not verified. | Best ready-made fit for the product. The router just sets the `model` field. |
| **llama-server router mode** | `--models-dir`, `--models-max N`, `--models-autoload`; `POST /models/unload` ([third-party write-up](https://glukhov.org/llm-hosting/llama-cpp/llama-server-router-mode/); flags not yet checked against llama.cpp docs). | No extra component. Verify the flags on the pinned build. |
| **Ollama** | `keep_alive: 0` unloads right after the response; `OLLAMA_MAX_LOADED_MODELS` caps concurrent models (default 3 on CPU) ([FAQ](https://github.com/ollama/ollama/blob/main/docs/faq.md)). | Easiest for users. Less control over quant files and timing. |
| **Docker** | One image: router + llama-swap (or llama-server router mode) + a mounted models volume. | Packaging for the end product, not a different loading mechanism. |

Disk cost of the pilot set: three 1.5B Q4_K_M specialists ≈ 3 × 1.0 GB, plus the router (0.6 GB). The 7B Q4_K_M baseline alone is 4.7 GB on disk and about 8 GB resident.

## 7. Test protocol (runs on GitHub-hosted runners)

Workflow `router-bench` (on push to `claude/**` touching the router, or manual dispatch). All runs on the standard Linux runner (AMD EPYC, 4 vCPU, 16 GB). llama.cpp: newest release that ships a CPU Linux x64 build, tag logged. Greedy decoding, 4k context, 4 threads.

1. **Routing accuracy** (`bench/router/route_eval.py`). 63 hand-written prompts over the 15 v1 sub-areas of taxonomy v0.2.0 (`bench/router/prompts.jsonl`), plus the GSM8K and HumanEval items from step 2 with their dataset labels (text.reasoning, text.coding). Routers: Julia-1 (flat choice over all sub-areas, hierarchical area→sub-area, one yes/no per sub-area), embedding router, 0.5B LLM router, keyword rules. Each in two settings: *blind* (prompt only) and *area_known* (modality given). Julia-1's option wording and instruction are chosen on the hand-written set only.
2. **Task quality per model** (`bench/router/quality.py`). GSM8K test (first 200, exact match on the boxed answer) and HumanEval (all 164, unit tests executed in a subprocess on the ephemeral runner). Models: Qwen2.5-1.5B-Instruct (small generalist), Qwen2.5-Coder-1.5B-Instruct, Qwen2.5-Math-1.5B-Instruct, Qwen2.5-7B-Instruct (large generalist), all Q4_K_M GGUF, all Apache-2.0. Same family on purpose, so the comparison is specialisation vs size, not family vs family. Every model runs on every item, so any routing can be scored after the fact.
3. **System comparison** (`bench/router/aggregate.py`). Routed system = for each item, the first model of the chain for the sub-area the router chose; a misroute to a non-text sub-area counts as wrong. Compared with oracle routing, the 1.5B generalist, and the always-loaded 7B. 95% Wilson intervals; paired bootstrap (10k) for differences vs the 7B.
4. **Latency** (`bench/router/latency.py`). Per model, 5 repeats each of cold load (page cache dropped with `drop_caches`), warm load, time to first token, decode speed, resident memory. Julia-1 load in a fresh process (cold and warm). A 12-request interleaved session (chat, reasoning, coding, summarization in rotation, the worst case for swapping), 3 repeats, served four ways: `big_resident` (7B loaded once), `ondemand_warm` (route, load, answer, unload), `ondemand_cold` (same with the page cache dropped before each load), `lru1` (keep the current model, swap only when the route changes). Reported: time from submit to first token, and to the full answer (256 new tokens max).

Threats to validity: shared runners are noisy (repeats and medians help; the CPU model is logged); the hand-written routing set is small and author-written; GSM8K and HumanEval are likely in the training data of all four models (it affects them alike but inflates absolute numbers); the chat and summarization sub-areas have no automatic quality metric in the pilot; one model family only.

## 8. Pilot results

All numbers are MEASURED on GitHub `ubuntu-latest` runners (4 vCPU AMD EPYC, 16 GB), llama.cpp `b12868`, Q4_K_M, greedy decoding. Runs: latency `router-bench` 46517112829; quality `router-quality` 46534526197 (1.5B and 7B generalist) and 46577352888 (7B specialists); routing `router-route` 46541652883; cross-modal `router-crossmodal` 46534561349. Machine-readable results: `bench/router/results/summary.json` and `report.md`.

### 8.1 Task quality per model (GSM8K n=200, HumanEval n=164)

| Model | Size | GSM8K | HumanEval | Both (n=364) |
|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct | 1.5B | 0.705 | 0.555 | 0.637 |
| Qwen2.5-Coder-1.5B-Instruct | 1.5B | 0.625 | **0.707** | 0.662 |
| Qwen2.5-Math-1.5B-Instruct | 1.5B | **0.845** | 0.268 | 0.585 |
| Qwen2.5-7B-Instruct | 7B | 0.915 | 0.805 | 0.865 |
| Qwen2.5-Coder-7B-Instruct | 7B | 0.905 | **0.872** | 0.890 |
| Qwen2.5-Math-7B-Instruct | 7B | **0.955** | 0.360 | 0.687 |
| Qwen2.5-Omni-7B (any-to-any) | 7B | 0.885 | 0.787 | 0.841 |

### 8.2 Systems on the mixed GSM8K + HumanEval stream (n=364, 95% Wilson CI, paired bootstrap 10k vs the 7B generalist)

| System | Resident memory | Accuracy | Δ vs 7B generalist |
|---|---|---|---|
| 7B generalist, always loaded | 8.1 GB | 0.865 (0.826–0.897) | — |
| **Oracle-routed 7B specialists** (Math-7B / Coder-7B) | 8.1 GB, one at a time | **0.918** (0.885–0.942) | **+0.052 (+0.019 to +0.085)** |
| Oracle-routed 1.5B specialists (Math-1.5B / Coder-1.5B) | 2.0 GB | 0.783 (0.738–0.822) | −0.082 (−0.124 to −0.041) |
| 1.5B generalist | 2.0 GB | 0.637 (0.587–0.685) | −0.228 (−0.277 to −0.179) |
| Omni-7B any-to-any generalist | 14 GB | 0.841 (0.800–0.875) | −0.025 (−0.060 to +0.014) |
| **Routed 7B specialists, trained-embedding or keyword router** | 8.1 GB, one at a time | **0.915** (0.882–0.939) | **+0.049 (+0.016 to +0.082)** |
| Routed 7B specialists, Julia-1 (flat, area known) | 8.1 GB, one at a time | 0.893 (0.857–0.921) | +0.027 (−0.003 to +0.058) |
| Routed 1.5B specialists, trained-embedding router | 2.0 GB | 0.780 (0.735–0.820) | −0.085 (−0.126 to −0.044) |
| Routed 1.5B specialists, keyword router | 2.0 GB | 0.769 (0.723–0.810) | −0.096 (−0.140 to −0.055) |
| Routed 1.5B specialists, Julia-1 (flat, area known) | 2.0 GB | 0.687 (0.637–0.732) | −0.179 (−0.228 to −0.129) |
| Routed 1.5B specialists, Qwen2.5-0.5B LLM router | 2.0 GB | 0.618–0.643 | −0.247 to −0.223 |

Two clear results. **At equal size, focused models beat the generalist**: +14.6 points at 1.5B and +5.2 points at 7B (the 7B interval excludes zero). **A smaller specialist does not beat a larger generalist** on these tasks: the 1.5B specialists stay 8 points under the 7B generalist. The gain survives a real router: with the trained-embedding or keyword router, routed 7B specialists reach 0.915, +4.9 points over the 7B generalist, only 0.3 below the oracle. Zero-shot Julia-1 loses about half of the gain. Full rows for every router configuration are in `summary.json` (`systems`) and `report.md`.

### 8.3 Cross-modal arm (does the any-to-any 7B beat dedicated small models?)

| Task | Dedicated model | Score | Omni-7B | Paired difference |
|---|---|---|---|---|
| ASR, LibriSpeech test-clean (n=200), corpus WER, lower is better | Qwen3-ASR-0.6B | **0.019** (0.015–0.024) | 0.208 (0.142–0.311) | −0.189 (bootstrap 2k: −0.296 to −0.122); 10× lower WER at about 1/12 the parameters |
| DocVQA validation, ANLS (n=187 items both finished) | InternVL3-2B | 0.868 | **0.934** | −0.065 (bootstrap 2k: −0.110 to −0.023) |
| DocVQA (same 187) | SmolVLM2-2.2B | 0.796 | 0.934 | — |

The Omni-7B DocVQA job hit the 6 h job limit after 187 of 200 items; the comparison uses only the items all three models finished. The report's unpaired Omni-7B figure (n=180 saved before the timeout) is 0.931 (0.893–0.964). Omni-7B resident memory was 13.7–15.5 GB, close to the 16 GB runner limit, against 6.0 GB for Qwen3-ASR-0.6B and 8.6 GB for InternVL3-2B in the same jobs. So the pattern holds for speech (a 0.6B specialist wins by a wide margin) but not for document VQA, where the 7B any-to-any model is better than the 2B specialists.

### 8.4 Routing accuracy (hand-written set n=63 over 15 sub-areas; GSM8K/HumanEval labels)

| Router | Hand-written | GSM8K | HumanEval | Median latency |
|---|---|---|---|---|
| Embedding, zero-shot (area known) | **0.67** | 0.98 | 0.04 | 17 ms |
| Embedding + logistic regression (trained on GSM8K/MBPP/Dolly train splits, area known) | 0.51 | **0.99** | 0.93 | 17 ms |
| Keyword rules | 0.51–0.57 | 0.88 | **1.00** | <1 ms |
| Julia-1 flat (blind and area known) | 0.44 | 0.00 | 0.96–0.99 | 220–330 ms |
| Qwen2.5-0.5B, grammar-constrained | 0.24–0.48 | 0.06–0.10 | 0.13–0.35 | 370–390 ms |

Ranges cover the blind and area-known settings. Julia-1 hierarchical (blind) and yes/no-per-sub-area modes were far worse than flat (0.06–0.38 on the hand-written set). Router load times: Julia-1 6.6 s, embedding routers 19–24 s (includes sentence-transformers import), 0.5B LLM 0.5 s. Julia-1's format (request wording, flat, instruction "Which team should handle this request?", 0.444) was picked from a 27-cell probe on the hand-written set only, never on GSM8K/HumanEval. Zero-shot Julia-1 sends every GSM8K word problem to coding, which is why its routed system scores 0.687. The trained embedding router is in-distribution for GSM8K/HumanEval-like text (its training data comes from the same sources' train splits), so its 0.99/0.93 is an upper bound for real traffic; on the out-of-distribution hand-written set it drops to 0.51.

### 8.5 Latency and memory (12-request interleaved session, 3 repeats, 256 new tokens max)

| Strategy | First token, median | Full answer, median | Peak resident |
|---|---|---|---|
| 7B always loaded | 1.35 s | 31.1 s | 8.24 GB |
| On-demand 1.5B, warm page cache | 1.43 s | 7.34 s | 1.96 GB |
| On-demand 1.5B, cold (cache dropped) | 4.00 s | 10.18 s | 1.96 GB |
| Keep last model (LRU-1) | **0.82 s** | **6.52 s** | 1.99 GB |

Per model: 1.5B cold load 3.1–3.5 s, warm 0.95 s, decode about 37 tok/s; 7B cold load 14.2 s, warm 3.2 s, decode 8.4 tok/s. Julia-1 takes 10.2 s (cold) / 7.7 s (warm) to load in a fresh process, so it must stay resident. Resident sizes in the quality jobs were higher (4.2 GB for 1.5B, 12.6 GB for 7B) than in the latency jobs because those processes also held the dataset and scoring state; the latency-job figures are the ones used for memory decisions.

## 9. Is this the paper's "one real finding"?

Partly, and the honest version is more interesting than the original hypothesis.

- **Supported:** "focused beats general at the same memory budget". On math + code, routing between two same-size specialists beats the same-size generalist at 1.5B (+14.6 points) and at 7B (+5.2 points with an oracle, +4.9 with a real 22M-parameter router; both CIs exclude zero), at the same peak memory, because only one model is resident at a time. For speech recognition, a 0.6B dedicated model beats the 7B any-to-any model by 10× in WER.
- **Not supported:** "three small specialists beat one bigger generalist". 1.5B specialists stay 8 points below the 7B generalist on math + code, and the 2B document-VQA models are below Omni-7B. Where the atlas says the big model is best, the router should pick it, which is the design in §5.
- **The bottleneck is the router, not the specialists.** With an oracle the 1.5B system gets 0.783; zero-shot Julia-1 gets 0.687 because it confuses math word problems with coding. A 22M embedding model with a tiny trained head nearly closes the gap on in-distribution text but generalises poorly to the hand-written set.

As a paper finding, "same-budget routing to specialists beats a generalist, and the gain depends on the sub-area" fits the atlas: it is exactly what per-sub-area rankings plus memory fit are for. The evidence is still narrow (one model family, two text tasks, two cross-modal tasks, benchmarks that are likely in training data), so it should appear as a measured case study in the paper, not as the headline claim, unless it is repeated on more families and sub-areas before the January 8 go/no-go.

## 10. Next steps

1. Repeat the same-budget comparison on a second family (for example Llama-3.2-1B/3B or Gemma-3 1B/4B with matching specialists) and a third task (summarization with an automatic metric) to see if the gain survives outside Qwen2.5.
2. Rerun routing with the 20 sub-areas of taxonomy v0.2.1 (the push that added them triggers `router-route`), and grow the hand-written set beyond 63 prompts with a second author so the format probe is not tuned and tested on the same small set.
3. Router: train the embedding head on a broader, labelled mix (not only GSM8K/MBPP/Dolly), and test Julia-1 with a few-shot calibration head or the `Phocinae-Largha-150M` decision model. Use the trained embedding router in the demo until a decision model beats it.
4. Serving: replace the pilot's process manager with llama-swap or llama-server router mode, keep LRU-1 as the default policy (fastest in §8.5), and read `min_mem_gb` from atlas.json once Phase 5 publishes it.
5. Finish the Omni-7B DocVQA run with a longer job split (shards) so the last 13 items are included.
