# Hot-swap local router: architecture and evaluation plan

*Status: design 0.1, 2026-12-08. Builds on the router pilot (`docs/router_design.md` §8–9). Code:
`router/hotswap/`, benchmark: `bench/hotswap/`, workflow: `.github/workflows/hotswap-bench.yml`.
API and session format shared with the browser demo and the local kit: `docs/hotswap_contract.md`
(owned by the site/kit thread; this file follows it).*

## 1. Goal

A 16 GB machine with a 4-core CPU runs a conversation that touches many open-weight models
("help me write an image prompt" → "now make the image" → "turn it into a video" → "read the
caption aloud") without the user picking a model and without keeping every model in memory.

Only the decision layer stays resident. Every specialist lives on disk and is loaded when a
step needs it. A session memory outside every model carries the conversation across swaps.
The questions the case study answers:

1. **Swap cost.** How much latency does load-on-demand add per turn, and how much of it do
   residency policies and prefetch win back, at 8, 12 and 16 GB?
2. **Context across swaps.** When the model that answers turn 5 has never seen turns 1–4,
   how much does it still know, and which handoff format keeps it (no memory, last turn,
   full transcript, structured packet)? Does recall fall with the number of swaps since a
   fact was stated ("context rot across models")?
3. **Routing and planning.** One prompt can need several models. How often does the resident
   planner pick the right models in the right order?
4. **Value.** Does the routed kit do tasks no single edge model can (text + image + video +
   speech in one session), and where it overlaps with a generalist, how does quality compare
   at the same memory?

## 2. Related work (checked 2026-12-08)

| Work | What it measures | Why it is not enough here |
|---|---|---|
| m&m's (Ma et al., ECCV 2024, [arXiv 2403.11085](https://arxiv.org/abs/2403.11085)) | Planning of 1–3-step multimodal tool chains (882 eval tasks, 33 tools incl. image gen, captioning, VQA, ASR); tool-F1, argname-F1, pass rate | Single turn, plans only (no session memory), no audio/video generation, no memory budget. **Reused** as an external test of our planner (tool-F1 on the ML-model subset). |
| TaskBench (Shen et al., NeurIPS 2024 D&B, [arXiv 2311.18760](https://arxiv.org/abs/2311.18760)) | Task decomposition into tool graphs (HuggingGPT-style), node/edge F1 | Same: planning only, single turn. Metric definitions reused (node F1, edge F1). |
| GTA (Wang et al., NeurIPS 2024 D&B, [arXiv 2407.08713](https://arxiv.org/abs/2407.08713)) | Real user queries with real tools and images | Agentic tool use with large LLMs; no local memory constraint. |
| INTERMT ([NeurIPS 2025 D&B](https://papers.nips.cc/paper_files/paper/2025/file/8eb88844dafefa92a26aaec9f3acad93-Paper-Datasets_and_Benchmarks_Track.pdf)) | Multi-turn interleaved image-text preference data | Vision-language only (the paper names audio/video as future work), CC BY-NC. |
| MMMG ([arXiv 2505.17613](https://arxiv.org/abs/2505.17613)), WEAVE ([arXiv 2511.11434](https://arxiv.org/abs/2511.11434)) | Multitask multimodal generation; in-context interleaved comprehension and generation | Evaluate one model's generation quality, not a multi-model session under a memory budget. |
| JointServe ([arXiv 2610.19822](https://arxiv.org/abs/2610.19822)) | Serving multi-model agents on one memory-constrained GPU: partial-residency streaming swaps, intent-based prefetch from the planner's tool-call header, Markov fallback, cost-per-byte eviction | GPU/HBM and agent workloads; no cross-modal generation, no session-memory quality. Closest systems design; our prefetch and eviction follow the same ideas on CPU + page cache. |
| EdgeLoRA ([arXiv 2507.01438](https://arxiv.org/abs/2507.01438), MobiSys 2025) | Many LoRA adapters on one edge base model; router picks the adapter; LRU adapter cache | Adapters over one base, not different model families and modalities. |
| llama-swap, Ollama `keep_alive`, llama-server router mode | Load on request, unload on idle / cap on loaded models | Mechanisms without a planner, a session memory or an evaluation. |

**Conclusion:** no public benchmark runs one session across text, vision, speech, image
generation and video with a memory budget and scores both task quality and context retention
across model swaps. We use m&m's for planner accuracy and build a small session benchmark
(§6) for the rest.

## 3. Architecture

```
               ┌──────────── resident (always in RAM, < 2 GB) ────────────┐
 user turn ──► │ cue rules ─► embedder router (MiniLM-L6, 22M) ─► planner  │
 + uploads     │ (attachments, verbs)            (Qwen2.5-1.5B Q4, JSON)    │
               └──────┬───────────────────────────────────────────────────┘
                      │ plan: steps [{route, inputs, depends_on}], new pinned facts
                      ▼
               ┌──────────── engine ───────────────────────────────────────┐
               │ for each step: pick model (atlas rank × fit) ─► slot mgr  │
               │   slot mgr: ensure loaded (evict by policy) ; prefetch    │
               │   next step (page-cache warm / preload into spare budget) │
               │ build handoff packet from session store ─► worker.run()   │
               │ record outputs + artifact cards ─► session store          │
               └──────┬───────────────────────────────────────────────────┘
                      ▼
   disk: models/ (GGUF, diffusers)   sessions/<id>/session.json + artifacts/
   workers = one OS process per loaded model (llama-server, or a Python worker for
   diffusers / TTS). Unload = terminate the process, so memory returns to the OS at once.
```

### 3.1 Resident layer

- **Cue rules** (no model): an attached audio file means the first step is speech, an image
  means vision; verbs like "draw / picture / image of" → `imagegen.t2i`, "animate / video" →
  video, "read aloud / say / voice" → `speech.tts`. In the pilot, rules routed HumanEval
  100% and GSM8K 88% (§8.4 of the pilot doc), better than zero-shot Julia-1.
- **Embedder router** (all-MiniLM-L6-v2): nearest request-description per clause; also the
  retriever for older turns in the handoff packet. ~0.1 GB.
- **Planner** (small instruct LLM, grammar-constrained JSON): splits a prompt into steps,
  resolves references ("it", "that image" → artifact id), extracts pinned facts. Candidate
  sizes 0.5B / 1.5B are compared; the pilot showed a 0.5B model is a poor single-label
  router, so the planner's labels are checked against the rules and the embedder (hybrid).

### 3.2 Specialists (default "edge kit", all open weights)

Chosen from atlas MEASURED rows where they exist; the kit file (`router/hotswap/kit.yaml`)
lists the source of every choice. Memory figures are first estimates, replaced by the
runner measurements of `hotswap-bench` (`profile` job).

| Route (sub-area) | Default model | Runtime | Est. RAM |
|---|---|---|---|
| text.chat / summarization / reasoning | Qwen3-4B-Instruct-2507 Q4_K_M | llama-server | 3.0 GB |
| text.coding | Qwen2.5-Coder-3B-Instruct Q4_K_M | llama-server | 2.4 GB |
| vision.vqa / ocr_document | InternVL3-2B Q4_K_M + mmproj | llama-server | 2.6 GB |
| speech.asr | Qwen3-ASR-0.6B Q8_0 + mmproj | llama-server | 1.5 GB |
| speech.tts | Kokoro-82M | Python worker | 0.9 GB |
| imagegen.t2i | SD-Turbo (512 px, 2–4 steps) | Python worker (diffusers) | 5.5 GB |
| video.i2v / t2v | LTX-Video 0.9.5 (256 px, 17 frames, staged encoder → denoiser) | Python worker (diffusers) | ~10 GB peak |

The video model cannot share 16 GB with most others, so every video step forces evictions:
that is the stress case for the policies.

### 3.3 Slot manager (residency policies)

Inputs per model: measured resident size, cold-load time (page cache empty), warm-load time
(file in page cache), plus the usable budget (total − reserve − resident layer).

| Policy | Rule |
|---|---|
| `cold` | Unload after every step (Ollama `keep_alive=0`). |
| `lru1` | Keep only the last model (pilot's best). |
| `lru` | Keep as many as fit; evict least recently used. |
| `group` | At most one model per group (text, vision, speech, generation), LRU inside the budget. |
| `cost` | Evict the model with the lowest expected reload cost per GB: P(used within the next h steps) × load time / size, with P from the plan (known next steps) and a session-level route-transition (Markov) table. GreedyDual-style. |
| `belady` | Offline oracle: evict the model whose next use is farthest. Lower bound, simulation only. |

Prefetch (orthogonal flag, any policy):

- **Warm**: while step *i* runs, read the next step's model files into the OS page cache
  (`posix_fadvise(WILLNEED)` + sequential read in a background thread). Costs disk I/O and
  reclaimable page cache, not committed RAM. Turns a cold load into a warm load.
- **Preload**: if the next model fits in the spare budget, start its worker in parallel.
  Competes with the running step for CPU, so it is measured, not assumed to be free.

### 3.4 Session memory and the handoff packet

Store: `sessions/<id>/session.json` (`atlas-session/0.1`) plus `artifacts/`. Every non-text
artifact gets a text surrogate (the prompt that made it, a caption, or a transcript), because
text is what every model can read. Captions of generated images are made lazily, only when a
later text step needs to talk about the image.

Handoff strategies compared (same session, same models, only the packet changes):

| Strategy | What the cold model receives |
|---|---|
| `none` | The current step's instruction only. |
| `last` | Plus the previous user and assistant turn. |
| `full` | Plus the whole transcript, oldest dropped first to fit the context budget. |
| `packet` (ours) | Pinned facts → rolling summary → relevant artifact cards → last k turns → retrieved older turns, trimmed bottom-up to the budget (contract §3). |

For generation models (image, video, TTS) the packet is compiled into the model's own input:
the step's prompt is rewritten by the planner to carry the pinned constraints ("watercolor",
"the dog is a corgi"), and the source artifact is passed as a file.

## 4. Engine API

Python: `Engine(kit, policy, prefetch, memory).turn(session_id, text, attachments) -> TurnResult`.
HTTP: contract §6 on `127.0.0.1:8765`, `python -m router.hotswap.server`. `--mock` runs fake
workers with realistic sleep times and sizes from the kit file, so the UI and the tests run
without models.

## 5. Where it runs

GitHub-hosted `ubuntu-latest` runners only (4 vCPU, 16 GB; mixed CPU SKUs, logged). The cloud
development container cannot reach Hugging Face. Each runner job runs a shard of sessions end to
end, samples the resident set of the whole process tree at 10 Hz, and writes a JSONL trace per
turn. Scoring runs in a separate job (it loads CLIP and an ASR model, which must not distort the
memory measurements).

## 6. Benchmark: cross-modal sessions (XSB)

Sessions of 3–5 turns built from templates over public inputs (COCO val2017 images, LibriSpeech
test-clean audio, DocVQA pages; seeds fixed). Every session has gold routes per step, facts
planted early and **probe turns** later that can only be answered from earlier turns.

| Template | Turns (gold routes) | Automatic checks |
|---|---|---|
| T1 idea → image → video | chat (write a prompt for *subject* in *style*) → t2i ("now make it") → i2v ("animate it, *motion*") → chat probe ("which style did we pick?") | prompt mentions subject+style; CLIPScore(image, subject); zero-shot style accuracy over the style set; video: CLIP frame-to-source similarity, motion > 0; probe exact match |
| T2 photo → describe → speak → animate | vqa (uploaded COCO photo) → tts ("read that aloud") → i2v → chat probe ("was there a *category*?") | description mentions GT categories (recall); ASR round-trip WER of the speech vs the description; frame similarity; probe yes/no |
| T3 voice memo → text → speech | asr (uploaded LibriSpeech audio) → summarization → tts → chat probe ("quote the first words") | WER vs GT; summary keyword overlap with GT transcript; round-trip WER; probe token overlap |
| T4 named pet across modalities | chat (pet name + breed, short poem) → t2i ("draw him") → coding ("Python function that returns his name") → chat probe ("what breed?") | CLIP breed accuracy; code executes and returns the name; probe exact match |
| T5 one prompt, many models | single turn: "describe this photo, then make a *style* illustration of the same scene, and read the description aloud" | plan exact match, node/edge F1 (TaskBench); per-step checks as above |
| T6 document → explain | ocr_document (DocVQA page + question) → chat ("explain that in plain words") → probe | ANLS; explanation contains the answer; probe |

Planted facts are probed after 1–4 model swaps, so recall can be plotted against swaps since
the fact.

**Metrics per session:** routing accuracy per step and plan exact match; task checks above;
probe accuracy (context retention); per turn: time to first output, load time, evictions,
cache hits; session completion time; peak resident set of the process tree; budget violations.

**Runs:** (a) `profile`: per model cold/warm load, run time, resident size (5 repeats);
(b) `sessions`: all templates × handoff strategies (`none`, `last`, `full`, `packet`) under
the `cost`+warm policy at 16 GB; (c) `policies`: one handoff strategy × policies (`cold`,
`lru1`, `lru`, `group`, `cost`, ± prefetch) on the same session traces; (d) trace-driven
simulation of every policy at 6–24 GB from (a) and the recorded traces, validated against (c).

## 7. Results (runs 48152573447, 48169792433; simulation `bench/hotswap/results/sim_measured.json`)

All runs on GitHub-hosted `ubuntu-latest` runners (4 vCPU, 16 GB). The full run spans six CPU SKUs
(EPYC 7763/9V45/9V74, Xeon 6973P-C/6975P-C/Platinum 8573C; listed in `summary.json`), so wall-clock
comparisons between configurations are confounded by hardware; counts (model loads, hit rate) and
quality checks are not. Figure: `paper/figures/fig_hotswap.pdf` (`python -m bench.hotswap.figures`).

**Swap cost (profile, EPYC 9V74 with fast BF16).** Cold load 3.1–15.7 s per model, warm 0.7–4.2 s;
resident size 1.4 GB (Kokoro-82M) to 9.8 GB (LTX-Video text encoder). Python workers memory-map
weights, so part of the cold read lands in the first request; `measured_profile.json` stores the
effective cold cost (load + extra first-request time).

**Session memory across swaps (60 sessions, 240 turns per strategy, cost+warm, rule planner).**
Probe accuracy (Wilson 95% CI): none 0.12 (0.06–0.22), last turn 0.37 (0.26–0.49), full transcript
0.90 (0.80–0.95), packet 0.88 (0.78–0.94). Packet and full transcript tie on recall, but the packet
wins on generation steps that must carry an earlier fact into a prompt for a model that never saw
the conversation: pet breed in the drawn image 10/10 vs 0/10 (full), chosen style recognised by
zero-shot CLIP 0.77 vs 0.55, CLIPScore to the subject 26.5 vs 19.2. Without memory, follow-up steps
lose their inputs ("animate it": video produced 0/22; code returning the pet name 0/10). Packet
recall does not fall with the number of model loads between fact and probe (0.97, n=32, after 3
loads). Sessions are short (3–5 turns), so the packet is not smaller than the transcript here
(median 280 vs 172 tokens); its gain is structure (pinned facts first), not compression.

**Residency policies (packet memory, rule planner).** Model loads over 60 sessions: unload after
each step 282, keep last 227, cost-aware 163, cost-aware + preload 141; the trace simulation
predicted 282, 225, 153, 133 (within 7%). Probe accuracy is identical across policies (0.88).
In simulation at 16 GB, cost-aware + preload cuts load time from 2,466 s to 1,665 s (-32%) and total
session time by 13%, within 0.2% of the Belady oracle (5,077 vs 5,069 s). Below 12 GB the kit
cannot run video (encoder 9.8 GB): 22 steps fail at 12 GB.

**Memory ceiling.** Process-tree peak RSS stayed at or below 16.1 GB; 5 of 2,160 scored turns
measured above 16.0 GB (max 16.09 GB, mapped weight pages counted as RSS); minimum available
memory 0.6 GB (LLM planner run, planner resident).

**Planner.** On XSB the rule planner routes 240/240 turns correctly, but XSB is its development set.
On the held-out m&m's subset (101 tasks whose tools map to kit routes; split
test_human_verified_filtered): rules exact plan 13.9% (8.4–21.9%), tool F1 0.59; MiniLM embedding
router 7.9%, 0.58; Qwen2.5-1.5B with JSON-schema decoding 27.7% (19.9–37.1%), 0.72, median 12.5 s per
plan (an earlier run gave 25.7% and 8.4 s). End to end on XSB the LLM planner gets 0.77 route exact
match and 0.72 probe accuracy, so the rule planner stays the default and the LLM planner is the
fallback for requests no rule matches.

**Task quality (packet, cost+warm).** Transcription WER 0.017 (n=10); TTS round-trip WER 0.012
(n=30); code executes and returns the planted value 10/10; DocVQA ANLS 0.25 (n=8, InternVL3-2B);
video turns produced 22/22.

## 8. Planning on requests it was not tuned on (2026-12-22)

XSB cannot test the rule planner, because the rules were tuned on it until they got 240/240. So 540
new requests with gold step lists were written blind: by separate model sessions that did not see this
repository, in two batches (240, then 300). Each batch was split into a half for tuning (`dev`, `dev2`)
and a half kept aside (`test`, `test2`), for which the scorer prints totals only. About a fifth are
deliberately misleading. A plan counts only if every step is right and in order.

| Rule planner | test (120) | test2 (150) | both (270) | XSB (240, tuned on) |
|---|---|---|---|---|
| v1, before this work | 31 (25.8%) | 31 (20.7%) | 62 (23.0%) | 240 |
| v2, tuned on `dev` | 74 (61.7%) | 89 (59.3%) | 163 (60.4%) | not recorded |
| v3, tuned on `dev` + `dev2` | 81 (67.5%; 95% CI 58.7–75.2) | 93 (62.0%; 54.0–69.4) | 174 (64.4%) | 240 |

- v2 had seen nothing of batch 2 when it was scored on it: 187/300 (62.3%), against 64/300 for v1.
- v3 gets 97.5% and 98% on the halves it was tuned on. The gap to 64% is overfitting, and it is why only
  the kept-aside numbers are quoted.
- The second round of tuning gained 11 of 270, so more rules of this kind will bring little.
- By number of steps (v3, both test halves): one step 103/147, two steps 52/78, three steps 19/45.

A resident model instead of rules (4-bit files on 4-core runners, run 50954583040, one pass over each half):

| Planner | test (120) | test2 (150) | both (270) | one / two / three steps | Median time per request |
|---|---|---|---|---|---|
| Rules v3 | 81 | 93 | 174 (64.4%) | 103/147, 52/78, 19/45 | under 1 ms |
| Qwen2.5-1.5B-Instruct | 44 | 43 | 87 (32.2%) | 40/147, 37/78, 10/45 | about 7 s |
| Qwen3-4B-Instruct-2507 | 98 | 120 | 218 (80.7%) | 117/147, 66/78, 35/45 | 21 s and 48 s |

The 4B model plans better than the rules, most of all on requests with three steps. It costs about
4 GB of memory that the other models then cannot use, and time before every answer. The times
above processed the fixed instructions again for each request. The kit now keeps them in cache, which
brings the 4B model to a median of 7.4 s per request (run 50982587946, the 120 `dev` requests, 4-core runner).
The rules therefore stay the default, and the 4B planner is an option for 16 GB computers
(`ATLAS_LOCAL_PLANNER=model`). The prompt of both models was written with the tuning halves in view only.

Limits. Each batch has one author (a language model) and no second annotator, and all requests are
English. The kept-aside halves were scored twice with totals visible (v2, v3), so v3 is slightly less
blind than v2. After v3 three small rules were added (asking for a file that was not attached; "write
the function, then summarize it"; "in one sentence, what is ...") and the test halves were not scored again. The m&m's plan errors
of the old planner were looked at early in this work, so m&m's is no longer held out for v2 and later.

## 9. Threats to validity

Template sessions are author-written and short; probes check recall of planted facts, not open
conversation quality. CLIP-based checks are proxies. Shared runners mix CPU SKUs (BF16 video on
CPUs without AVX-512 BF16 is ~100× slower; dtype is chosen from CPU flags and logged). Single
kit configuration; a second kit (smaller models, 8 GB) tests whether conclusions hold.
XSB was used to develop the rule planner (240/240 routes), so its routing numbers are not a
generalization claim; see §8 for requests it was not tuned on. Per-check n is small (8–30), and each
configuration ran once over 60 sessions, split across three runners that may differ in CPU.
