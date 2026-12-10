# Local kit: many small models on your own machine

The local kit runs the atlas's hot-swap idea on your computer. A small router stays in memory.
Specialist models (chat, reasoning, code, vision, speech, images, video) stay on disk, load when
a request needs them, and unload when memory is needed for something else. A session memory
outside the models carries the conversation from one model to the next. It is the same design
as the in-browser **Try it live** page, with bigger models: up to about 9B at 4-bit within 16 GB.

Nothing leaves your machine. The server listens on `127.0.0.1` only, and models are cached in
`~/.cache/atlas-local`.

## Quick start

```bash
git clone <this repository>
cd open-weight-model-atlas
./kit/atlas-local up
```

The first run creates `kit/.venv`, installs a few Python packages, and fetches a prebuilt
`llama-server` from the official llama.cpp releases if none is on your `PATH`. On macOS,
`brew install llama.cpp` works too. Then it opens `http://127.0.0.1:8765/demo/#backend=kit`:
the Try it live page, driven by your machine instead of the browser.

Other commands:

| Command | What it does |
|---|---|
| `./kit/atlas-local doctor` | Checks Python, llama.cpp, memory, disk and the engine |
| `./kit/atlas-local mock` | Starts with mock workers: no downloads, for trying the interface |
| `./kit/atlas-local profile` | Rebuilds the model list from the atlas for this machine (`kit/profiles/auto.yaml`) |
| `./kit/atlas-local pull Qwen/Qwen3-4B` | Downloads one model ahead of time |
| `./kit/atlas-local status` | Shows what is in memory now |

Environment variables: `ATLAS_LOCAL_PORT` (default 8765), `ATLAS_LOCAL_HOME` (default
`~/.cache/atlas-local`), `ATLAS_LOCAL_PROFILE` (a profile file), `PYTHON` (interpreter).

## What it needs

- Python 3.10 or newer, macOS or Linux (Windows through WSL).
- Memory: the model budget is total RAM minus 3 GB, capped at 16 GB. A 16 GB machine gets
  13 GB for models; the router and planner take under 1 GB of it.
- Disk: about 2 GB to start. Each model adds its file size (a 7B model at 4-bit is about 4.7 GB).

## Which models it uses

The kit does not hard-code models. `kit/profile_from_atlas.py` reads the atlas snapshot and,
for each task, keeps the top three models that the atlas says fit your machine's compute tier,
with licenses that allow commercial use (tier A or B), at 4 bits or more. It prefers a GGUF
build (run by llama.cpp) when the atlas lists one. The order is the fallback chain: if the
first model does not fit in free memory, the next one is used.

| Profile | Compute tier | Tasks | Candidates |
|---|---|---|---|
| `profiles/edge-16gb.yaml` | `cpu_4c_16g` (4-core CPU, 16 GB) | 15 | 40 |
| `profiles/laptop-8gb.yaml` | `cpu_4c_8g` (8 GB laptop) | 9 | 25 |

Each entry carries the atlas score (percent of the best open model in that sub-area) and its
evidence level (MEASURED, PUBLISHED or PREDICTED), copied from the atlas, not recomputed.
License information is guidance, not legal advice. Use `--license open` for tier A only,
or `--license any` to include non-commercial models for personal use.

## How it works

```
browser page (Try it live)  ──HTTP──►  127.0.0.1:8765  router.hotswap.server
                                          │  router (MiniLM, 22M) + planner (~0.5B), always loaded
                                          │  plan: one prompt → steps → a model per step
                                          │  session memory: summary, pinned facts, text versions of images/audio
                                          ▼
                       ~/.cache/atlas-local/models  ── load on demand ──►  llama-server / other runners
                                                    ◄── unload (LRU, budget) ──
```

The API is OpenAI-compatible (`POST /v1/chat/completions` with `model: "auto"`), plus
`/atlas/status`, `/atlas/route`, `/atlas/catalog`, `/atlas/session/{id}` and
`/atlas/artifact/{session}/{id}`. The full contract is in
[`docs/hotswap_contract.md`](../docs/hotswap_contract.md). The engine lives in `router/hotswap/`.

## Why a directory in this repository

The kit is a folder in this repository, not a separate branch, worktree or repository:

- **It reads the atlas directly.** Profiles come from `site/data/atlas.json`, and the page it
  serves is `site/`. A `git pull` updates models, scores and the interface together.
- **One clone, one command.** A branch or worktree would need you to know which one to check
  out, and it would fall behind main. Git worktrees are a tool for developers working on
  several branches at once; they do not help someone who just wants to run it.
- **A separate package later.** Once the engine API settles, the kit can also ship as a
  `pip install` package that downloads the atlas snapshot. That is a packaging step on top of
  this folder, not a different design.
