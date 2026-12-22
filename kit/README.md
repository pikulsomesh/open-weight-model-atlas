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

The first run creates `kit/.venv`, installs a few Python packages and downloads `llama-server`
from the official llama.cpp releases if you do not have it. When the kit answers, it opens
`http://127.0.0.1:8765/demo/#backend=kit`: the Try it live page, run by your computer. Each model
downloads the first time a request needs it, so the first answer for each task takes a while.

Chat, maths, code, summaries, photos, documents and transcription work after `up`. Three tasks need
extra packages, so they are separate:

```bash
./kit/atlas-local add speech    # read text aloud (about 100 MB)
./kit/atlas-local add images    # make pictures (installs PyTorch, 1 to 3 GB)
./kit/atlas-local add video     # make short clips (needs a model whose license is not cleared for commercial use)
```

| Command | What it does |
|---|---|
| `./kit/atlas-local doctor` | Checks this computer and says what to fix |
| `./kit/atlas-local pull` | Lists the models; `pull first` downloads the first choice for each task |
| `./kit/atlas-local pull Qwen/Qwen3-4B` | Downloads one model ahead of time |
| `./kit/atlas-local profile` | Rebuilds the model list from the atlas for this computer; the next start uses it |
| `./kit/atlas-local status` | Shows what is in memory now |
| `./kit/atlas-local mock` | Starts with pretend models: no downloads, for trying the page |

Settings (environment variables): `ATLAS_LOCAL_PORT` (default 8765), `ATLAS_LOCAL_HOME` (where models
are kept, default `~/.cache/atlas-local`), `ATLAS_LOCAL_PROFILE` (a model list to use), `PYTHON`
(which Python), `ATLAS_LOCAL_PLANNER` (`rules` or `model`, see below), `HF_TOKEN` (for models that ask you to accept a license first).

## What it needs

- Python 3.10 or newer, on macOS or Linux (Windows through WSL).
- Memory: models may use the total minus 3 GB, and at most 16 GB. A 16 GB computer gives them 13 GB.
- Disk: about 1 GB for the kit, then the size of each model (a 7B model at 4 bits is about 4.7 GB).

## If something goes wrong

Run `./kit/atlas-local doctor` first. The usual cases:

| Message | What to do |
|---|---|
| Python is too old or missing | Install Python 3.10 or newer, or point to one: `PYTHON=python3.12 ./kit/atlas-local up` |
| Could not install llama.cpp | `brew install llama.cpp` on a Mac, or download a build from its releases page and put `llama-server` on your `PATH` |
| Port 8765 is in use | `ATLAS_LOCAL_PORT=8770 ./kit/atlas-local up` |
| Not enough disk space | Free some space, or set `ATLAS_LOCAL_HOME` to a folder on another disk |
| A model asks you to accept its license | Accept it on the model's Hugging Face page, set `HF_TOKEN`, start again |
| No model for a task fits this computer | Close other programs, or run `profile` to list smaller models |

## Which models it uses

`kit/profile_from_atlas.py` reads the atlas and keeps up to three models for each task. A model is
listed only if all of these hold:

- the kit can start it: a GGUF file for llama.cpp, or a recipe in `kit/runners.yaml`;
- the atlas says it fits this kind of computer, at 4 bits or more;
- its license is commercially usable (license tier A or B);
- it comes from the original maker, not a third-party re-tune or merge.

Models are ordered by atlas score. If the first does not fit in free memory, the next one is used.
Often only the original model has a score, not the compressed file the kit runs. The list then uses
the original's score and says so (`score_of: original`). Compressing usually lowers quality a little.
Scores that the atlas predicts come after published and measured ones.

| Profile | For | Tasks | Entries |
|---|---|---|---|
| `profiles/edge-16gb.yaml` | 16 GB computers | 9 | 29 |
| `profiles/laptop-8gb.yaml` | 8 GB laptops | 8 | 19 |

`./kit/atlas-local profile --license open` keeps tier A only; `--license any` adds non-commercial
models for personal use. License information is guidance, not legal advice.

## How long answers take

One request each on GitHub's free Linux machine (4 processor cores, 16 GB, no graphics card),
2026-12-22, once the model was downloaded and loaded (loading took 1 to 6 seconds):

| Request | Model | Seconds |
|---|---|---|
| One-sentence answer | Qwen2.5-7B-Instruct | 10 |
| Short Python function | Yi-Coder-9B-Chat | 12 |
| Maths question, with thinking | Qwen3.5-9B | 281 |
| Question about a picture | InternVL3-8B | 90 |
| Total on a receipt | MiniCPM-o-2_6 | 64 |
| Transcribe one sentence | Qwen3-ASR-1.7B | 3 |
| Read one sentence aloud | kitten-tts-nano-0.8 | 0.5 |
| Draw a picture (512 x 512) | sd-turbo | 29 |

Maths models think before they answer, which is slow without a graphics card. The kit stops the
thinking after 5 minutes, answers from the working so far, and says so. Check such answers: a 1.7B
model got this question wrong both times it was stopped after 2 minutes, and right after 5. Change the limit with `HOTSWAP_THINK_S` (seconds). A Mac with an M-series chip or a
computer with a graphics card should be faster; that has not been measured yet.

## How well it understands requests

The kit decides which models a request needs with written rules, in under a millisecond. On 270
requests that were kept aside and never looked at while the rules were written, it got the whole plan
right for 174 (64%). The rules it replaces got 62 (23%). It does best on one-step requests and worst
on requests with three steps.

A 4B model does this better: 218 of the same 270 (81%), and 35 of 45 three-step requests against 19.
It needs a 16 GB computer, takes about 4 GB of memory away from the other models, and adds about
7 seconds before each answer on a 4-core computer without a graphics card. To use it: `ATLAS_LOCAL_PLANNER=model ./kit/atlas-local up`

With either one, naming each step ("describe this photo, then read it aloud") helps, and
the Model menu on the page lets you choose yourself. Method and limits:
[`docs/hotswap_design.md`](../docs/hotswap_design.md) §8.

## How it works

```
browser page (Try it live)  ──HTTP──►  127.0.0.1:8765  router.hotswap.server
                                          │  planner (rules), always ready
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
