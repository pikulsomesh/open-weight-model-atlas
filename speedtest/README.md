# Speed test for your own computer

One Python file that times a few open models on your computer and, if you agree, shares the result
with the atlas. It costs nothing, needs no account to run, and installs nothing: it uses Python 3.8
or newer and a ready-made [llama.cpp](https://github.com/ggml-org/llama.cpp) program.

```bash
# Mac or Linux
curl -LO https://raw.githubusercontent.com/pikulsomesh/open-weight-model-atlas/main/speedtest/atlas_speedtest.py
python3 atlas_speedtest.py

# Windows
curl.exe -LO https://raw.githubusercontent.com/pikulsomesh/open-weight-model-atlas/main/speedtest/atlas_speedtest.py
py atlas_speedtest.py
```

| Mode | Models | Download |
|---|---|---|
| `--mode quick` | Qwen3 0.6B | 0.4 GB |
| `--mode standard` (default) | Qwen3 0.6B, 1.7B and 4B, at 4 bits | 4.0 GB |
| `--mode full` | nine files up to 8B, at 4 and 8 bits, on processor and graphics chip, also after a long text | 20 GB |

Models that need more memory than you have are left out. Each file is deleted after it is timed;
`--keep` keeps them. Other options: `--what` (show what is recorded, then stop), `--cpu-only`,
`--no-share`, `--llama-bench PATH` (your own build, for example with CUDA; the ready-made build uses
Vulkan on NVIDIA and AMD cards, which can be slower).

## What it records

Processor, graphics chip and core counts; memory size, free memory and whether swap is in use; system
name and version; mains or battery power; the llama.cpp build and its settings; three timings of each
test; the memory each run used; the date.

It does not record names, folders, serial numbers, network addresses or file contents.

## How sharing works

1. The test prints the whole report and saves it as `atlas-speed-report.json`.
2. It asks whether to open GitHub's form with the report filled in. Saying no sends nothing.
3. Opening the form passes the report to GitHub in the page address. It is posted when you press the
   button there. The form is public and shows your GitHub account name.
4. An automatic check reads it (`check_report.py`):
   - **Added:** stored in `data/user_speeds/reports.jsonl` with the issue number, not your account name.
     The issue is closed and the site updates.
   - **Held for a person to look at:** a speed above what the memory can deliver, a larger model faster
     than a smaller one, results more than three times away from others on the same hardware, identical
     repeats, an account under two weeks old, or more than five reports from one account in a week.
   - **Sent back:** not a report this test can write, or an exact repeat. Edit the issue to try again.

If you run the test again on the same computer, the new report replaces your earlier one. To have a report taken out, open
a [removal request](https://github.com/pikulsomesh/open-weight-model-atlas/issues/new?template=removal.yml).

## How the numbers are used

They are labelled **USER-REPORTED** and shown on their own page (`site/speeds.html`). They are never
counted as MEASURED, never change a score or a pick, and are not used to fit the speed predictions. The
checks catch mistakes and junk. They cannot prove that a plausible number is honest.

`reports.rows()` gives one flat row per speed, with the column names of `bench/results`.

## For maintainers

- To add a held report, put the label `speed-approved` on its issue. If the sender edits the issue
  before it is added, approve it again.
- To remove one, delete its line from `data/user_speeds/reports.jsonl`.
- `speedtest-check.yml` runs the quick test on Linux, macOS and Windows when this folder changes.
- To move to a newer llama.cpp, change `LLAMA_BUILD` and every digest in `LLAMA_FILES`. Raise
  `TEST_VERSION`, because speeds from different builds are not quite comparable.
