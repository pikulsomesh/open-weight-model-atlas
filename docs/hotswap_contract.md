# Hot-swap router: shared contract (browser demo, local kit, Python engine)

Status: draft 0.1 (2026-12-08). Owners: the Python engine lives in `router/hotswap/`
(entry point `python -m router.hotswap.server`); the browser demo lives in `site/demo/`;
the downloadable local kit lives in `kit/`. All three follow this file. Change it here first.

## 1. Idea in one paragraph

Only the decision layer stays in memory: a router (MiniLM-L6 embedder, 22M) plus, locally,
a small planner LLM (about 0.5B at 4-bit), together under 1 GB. Every other model sits on disk
(or in the browser cache) and is loaded when a step needs it, then evicted when memory is
needed for something else. One user prompt can become a plan of several steps that touch
several models ("describe this photo, then read the description aloud"). A session memory
outside every model carries the conversation across swaps, so a model that starts cold
still sees what happened before.

## 2. Session memory: `atlas-session/0.1`

```json
{
  "schema": "atlas-session/0.1",
  "session_id": "s_20261208_ab12",
  "pinned_facts": ["watercolor style", "dog named Biscuit"],
  "summary": "User asked for a logo idea, then an image of it ...",
  "turns": [
    {"id": "t1", "role": "user", "text": "Describe this photo, then read it aloud",
     "artifacts": [{"id": "a1", "kind": "image", "ref": "blob:or/atlas/artifact/s/a1",
                    "surrogate_text": "", "produced_by": null, "spec": null}],
     "plan": [{"id": "p1", "route": "describe-image", "model": "HuggingFaceTB/SmolVLM-256M-Instruct",
               "depends_on": [], "status": "done"},
              {"id": "p2", "route": "speak", "model": "Xenova/speecht5_tts",
               "depends_on": ["p1"], "status": "done"}]},
    {"id": "t2", "role": "assistant", "step": "p1", "route": "describe-image",
     "model": "HuggingFaceTB/SmolVLM-256M-Instruct", "text": "A brown dog on a beach ...",
     "artifacts": []},
    {"id": "t3", "role": "assistant", "step": "p2", "route": "speak", "model": "Xenova/speecht5_tts",
     "text": "", "artifacts": [{"id": "a2", "kind": "audio", "ref": "...",
     "surrogate_text": "Spoken audio of: A brown dog on a beach ...",
     "produced_by": {"model": "Xenova/speecht5_tts", "step": "p2"}, "spec": "A brown dog on a beach ..."}]}
  ]
}
```

- `kind` is one of `text | image | audio | video`. Every non-text artifact gets a
  `surrogate_text` (caption, transcript, or the prompt that made it). **Text is the lingua
  franca between models**: a text model never sees pixels, but it sees the caption.
- `pinned_facts`: user constraints and named entities. Extracted by the planner locally;
  in the browser, by rules plus anything the user pins by hand.

## 3. Handoff packet (what a cold model receives)

In this order, trimmed from the bottom up to the target model's context budget
(estimate 4 characters per token in the browser; the tokenizer locally):

1. System prompt for the route.
2. Pinned facts.
3. Rolling summary of turns older than the last k.
4. Artifact cards relevant to this step (id, kind, surrogate text, who made it).
5. Last k turns verbatim (k = 4 in the browser by default).
6. Retrieved older turns (by the resident embedder), if room is left.
7. The current step's instruction and input.

Both runtimes show the packet to the user on request ("what the model saw"), with its
token count per part. The engine benchmarks this packet against none, last-k only and the
full transcript.

## 4. Residency and swapping

- The router (and, locally, the planner) is always resident.
- Everything else is budget-based with LRU eviction. "One model per group"
  (text, speech, vision, generation) is one policy among several the engine compares
  (cold, LRU-1, group slots, cost-aware eviction with plan lookahead). The browser uses
  group slots plus LRU under its budget by default.
- Prefetch, two levels: (a) bring the file to disk or browser cache (download, or warm the
  OS page cache locally; no committed RAM); (b) full preload into spare budget. Both are
  driven by the plan (next step is known) and, beyond the plan, by route-transition counts.
- The browser runs one Web Worker per loaded model, so unloading a model terminates its
  worker and its WebAssembly heap goes back to the system.

## 5. Routes

Browser route names (left) and atlas sub-areas (right). The engine uses sub-area ids.

| Route | Sub-area | Browser | Local kit |
|---|---|---|---|
| chat | text.chat | yes | yes |
| reasoning | text.reasoning | WebGPU | yes |
| code | text.coding | yes | yes |
| summarize | text.summarization | yes | yes |
| similarity | retrieval.embeddings | yes (router embedder) | yes |
| transcribe | speech.asr | yes | yes |
| speak | speech.tts | yes | yes |
| describe-image | vision.vqa / vision.ocr_document | yes | yes |
| classify-image | vision.classification_detection | yes | yes |
| make-image | imagegen.t2i | WebGPU | yes |
| make-video | video.i2v / video.t2v | no (kit only) | where it fits |

## 6. Local HTTP API (127.0.0.1:8765)

CORS allows the Pages origin and `http://localhost:*`, so the live site can drive a local kit.

| Method and path | What |
|---|---|
| `POST /v1/chat/completions` | OpenAI-compatible. `model: "auto"` or a model key. `stream: true` gives SSE. Non-text steps return when done, with progress events. The response carries an `atlas` object. |
| `POST /atlas/route` | Dry run: plan and routes, nothing loaded. |
| `GET /atlas/status` | Resident models, budget, used memory, disk cache. |
| `GET /atlas/catalog` | Routes and candidate models with size, license tier, evidence. |
| `GET` / `POST /atlas/session/{id}` | Read or replace a session (`atlas-session/0.1`). |
| `GET /atlas/artifact/{session}/{id}` | Artifact bytes (image, audio, video). |

The `atlas` object:

```json
{"session_id": "...", "plan": [...], "route": "code", "model": "...",
 "timings": {"route_ms": 4, "swap_ms": 2100, "load_ms": 2050, "ttft_ms": 310, "total_ms": 4100},
 "evicted": ["..."], "prefetched": ["..."], "peak_rss_gb": 3.1, "artifacts": [...]}
```

The engine also has a mock-worker mode (no model downloads) so the kit UI and its tests run offline.
