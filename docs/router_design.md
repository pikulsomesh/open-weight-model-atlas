# On-demand model router: design and pilot

*Status: design + pilot prototype, 2026-11-30. Not part of the frozen Phase 1 definitions and not on the ICML critical path. Code: `router/`, benchmark: `bench/router/`, workflow: `.github/workflows/router-bench.yml`.*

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
- **The tree is the atlas taxonomy.** Level-1 labels are `config/taxonomy.yaml` areas, level-2 labels are its v1 sub-areas (15 routable, under Julia-1's 20-option limit). `text.small_edge` (a size view) and `text.long_context` (decided from input length) are not router labels (`router/tree.py: NOT_ROUTABLE`).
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

1. **Routing accuracy** (`bench/router/route_eval.py`). 63 hand-written prompts over all 15 v1 sub-areas (`bench/router/prompts.jsonl`), plus the GSM8K and HumanEval items from step 2 with their dataset labels (text.reasoning, text.coding). Routers: Julia-1 (flat choice over 15, hierarchical area→sub-area, one yes/no per sub-area), embedding router, 0.5B LLM router, keyword rules. Each in two settings: *blind* (prompt only) and *area_known* (modality given). Julia-1's option wording and instruction are chosen on the hand-written set only.
2. **Task quality per model** (`bench/router/quality.py`). GSM8K test (first 200, exact match on the boxed answer) and HumanEval (all 164, unit tests executed in a subprocess on the ephemeral runner). Models: Qwen2.5-1.5B-Instruct (small generalist), Qwen2.5-Coder-1.5B-Instruct, Qwen2.5-Math-1.5B-Instruct, Qwen2.5-7B-Instruct (large generalist), all Q4_K_M GGUF, all Apache-2.0. Same family on purpose, so the comparison is specialisation vs size, not family vs family. Every model runs on every item, so any routing can be scored after the fact.
3. **System comparison** (`bench/router/aggregate.py`). Routed system = for each item, the first model of the chain for the sub-area the router chose; a misroute to a non-text sub-area counts as wrong. Compared with oracle routing, the 1.5B generalist, and the always-loaded 7B. 95% Wilson intervals; paired bootstrap (10k) for differences vs the 7B.
4. **Latency** (`bench/router/latency.py`). Per model, 5 repeats each of cold load (page cache dropped with `drop_caches`), warm load, time to first token, decode speed, resident memory. Julia-1 load in a fresh process (cold and warm). A 12-request interleaved session (chat, reasoning, coding, summarization in rotation, the worst case for swapping), 3 repeats, served four ways: `big_resident` (7B loaded once), `ondemand_warm` (route, load, answer, unload), `ondemand_cold` (same with the page cache dropped before each load), `lru1` (keep the current model, swap only when the route changes). Reported: time from submit to first token, and to the full answer (256 new tokens max).

Threats to validity: shared runners are noisy (repeats and medians help; the CPU model is logged); the hand-written routing set is small and author-written; GSM8K and HumanEval are likely in the training data of all four models (it affects them alike but inflates absolute numbers); the chat and summarization sub-areas have no automatic quality metric in the pilot; one model family only.

## 8. Pilot results

RESULTS_PLACEHOLDER

## 9. Is this the paper's "one real finding"?

ASSESSMENT_PLACEHOLDER

## 10. Next steps

NEXT_PLACEHOLDER
