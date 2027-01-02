# Open-Weight Model Atlas

**[Open the atlas](https://pikulsomesh.github.io/open-weight-model-atlas/)**: find a small AI model that runs on your own device.

Pick a task and a device. The atlas shows the best free-to-download ("open-weight") models that fit, how good they are, how fast they run, how much memory they need and whether the license lets you use them at work. It is free and needs no sign-up.

[![The atlas home page: the best speech-to-text models for a PC with 16 GB of memory](docs/images/finder.png)](https://pikulsomesh.github.io/open-weight-model-atlas/)

## What you can do

| I want to | Go to |
|---|---|
| Find a model for my task and device | [Find a model](https://pikulsomesh.github.io/open-weight-model-atlas/) |
| See the top models for one task | [Best models by task](https://pikulsomesh.github.io/open-weight-model-atlas/tasks/) |
| See everything my device can run | [What your device can run](https://pikulsomesh.github.io/open-weight-model-atlas/kit.html) |
| Put models side by side | [Compare models](https://pikulsomesh.github.io/open-weight-model-atlas/compare.html) |
| Learn what quantization, tokens and licenses mean | [How to pick a model](https://pikulsomesh.github.io/open-weight-model-atlas/guide.html) |
| Try small models in the browser | [Try it live](https://pikulsomesh.github.io/open-weight-model-atlas/demo/) |
| Follow new models and new best picks | [What's new](https://pikulsomesh.github.io/open-weight-model-atlas/whats-new.html) |
| Download the data as tables | [Get the data](https://pikulsomesh.github.io/open-weight-model-atlas/downloads.html) |
| Run a set of models on my own computer | [Local kit](kit/README.md) |
| Time models on my own computer | [Speed test](https://pikulsomesh.github.io/open-weight-model-atlas/speeds.html) |

## What it covers

- **Tasks:** chat, coding, reasoning, long documents, speech to text, text to speech, image understanding, image and video generation, search (embeddings and rerankers), music and more.
- **Devices:** ordinary laptops and PCs, Macs, phones, Raspberry Pi and Jetson boards, and consumer graphics cards. Larger models are listed only as a yardstick.
- **Updates:** new models are looked up every day, and all scores are rebuilt every week.

Current totals, and what each one counts, are on the [Research page](https://pikulsomesh.github.io/open-weight-model-atlas/about.html#coverage-sec). They are computed in `tools/atlas_counts.py`; entries in the data also include load-time 8-bit settings, so the number of entries is neither a number of models nor of files.

## How to read the numbers

**Quality** is a percentage of the best open-weight model for the same task. Where only our own tests exist, it is a percentage of the best small model we tested.

Every number says where it comes from, and the three kinds are never mixed silently:

- **MEASURED:** we ran it.
- **PUBLISHED:** it comes from a paper, model card or leaderboard.
- **PREDICTED:** we calculated it.

Speeds that people send from their own computers are **USER-REPORTED**. They have their own page and change no score or pick.

Many listed models have no quality score yet. The atlas shows them as unscored and leaves them out of the top picks.

**License tiers** run from A (commercial use OK) to E (not reviewed yet). They are guidance, **not legal advice**. Where a license is debatable, the atlas takes the stricter reading and marks it with an asterisk.

## Help improve it

- **Speed results from your machine** are the most useful contribution, especially from GPUs and Macs. One command runs the [speed test](speedtest/README.md), and you see the result before you decide to share it.
- **A wrong number, license or missing model?** [Open an issue](https://github.com/pikulsomesh/open-weight-model-atlas/issues/new) with a link to the source.

## For developers

```bash
python3 -m pip install -e ".[dev]"   # Python 3.11+
cp .env.example .env                 # optional keys; scripts fall back to no-key tiers
make unpack                          # site/data/atlas.json from the committed atlas.json.gz
make validate                        # check configs + schema fixture
tools/build_site.sh _site            # build the site; then: python3 -m http.server -d _site
```

API keys are read from environment variables only. Never commit `.env`.

| Path | What |
|---|---|
| [`docs/`](docs/README.md) | Definitions, test protocols and notes on how each part works |
| [`results/`](results/README.md) | Findings, negative results, run records and limitations |
| [`docs/handover.md`](docs/handover.md) | Start here to take over or join the project |
| [`docs/results.md`](docs/results.md) | Where every result is, and the code that made it |
| `config/` | Machine-readable versions of those definitions |
| `curated/` | Hand-checked data: license audit, model overrides, quantization retention |
| `pipeline/` | Ingest, classify, estimate, normalize, build, validate |
| `bench/`, `quality/`, `retention/`, `ifeval/`, `mmau/` | Speed, quality and compression-loss tests |
| `speedtest/` | Speed test for anyone's computer, and the checks on shared results |
| `kit/`, `router/` | Local kit and the router that loads one model at a time |
| `site/` | The website (plain HTML, CSS and JavaScript) |
| [`snapshots/`](snapshots/README.md) | Dated copies of the data that never change |
| `paper/` | Analysis and figure code that the site also uses |
| `submission/` | Anonymous copies for double-blind review |

## Cite it

Use "Cite this repository" on GitHub (from [CITATION.cff](CITATION.cff)) and give the date of the data you used.

Snapshot 2026-12.2 is archived with a permanent DOI: [10.5281/zenodo.25891124](https://doi.org/10.5281/zenodo.25891124). Cite it when you need data that never changes.

## Licenses

Code: MIT ([LICENSE](LICENSE)). Data: CC BY 4.0 ([DATA_LICENSE](DATA_LICENSE)), except benchmark scores from others, which keep their sources' terms.

## How this was made

Built with AI assistance (code, data pipeline, analysis and drafting). The author reviewed, verified and edited all of it and is responsible for the result.
