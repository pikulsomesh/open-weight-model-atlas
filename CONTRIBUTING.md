# Contributing

Thanks for helping. The most useful contribution is **speed results from hardware we cannot test** (GPUs, Apple Silicon with more memory, big desktop CPUs). Curated data fixes (licenses, model overrides) are also welcome; open an issue first for anything larger.

## Speed results from your computer

One command times a few models and, if you agree, opens a filled-in form with the result. You see
everything before it is sent, and you need no copy of this repository:

```bash
curl -LO https://raw.githubusercontent.com/pikulsomesh/open-weight-model-atlas/main/speedtest/atlas_speedtest.py
python3 atlas_speedtest.py
```

[`speedtest/README.md`](speedtest/README.md) says what the test records, how reports are checked and
how to have one removed. Reports are labelled **USER-REPORTED**. They are never counted as MEASURED,
which is kept for runs the atlas did itself, and they change no score or pick.

## Code changes

- Keep the evidence rules: every number is MEASURED, PUBLISHED or PREDICTED, never mixed. Speeds sent by users are USER-REPORTED and stay outside these three.
- License classifications quote the clause they rely on and are **not legal advice**.
- No API keys or tokens in code, configs or issues. Use environment variables (`.env.example`).
- Run `make validate` before opening a PR.

By contributing you agree that code is released under the MIT License (`LICENSE`) and data under CC BY 4.0 (`DATA_LICENSE`).
