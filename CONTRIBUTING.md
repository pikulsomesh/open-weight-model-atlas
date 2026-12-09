# Contributing

Thanks for helping. The most useful contribution is **speed results from hardware we cannot test** (GPUs, Apple Silicon with more memory, big desktop CPUs). Curated data fixes (licenses, model overrides) are also welcome; open an issue first for anything larger.

## Speed results (community submissions)

You run the harness on your own machine. Only the resulting CSV comes in through a pull request; we never run contributed code on project infrastructure.

### 1. Run the harness

Requirements: Python 3.11+, git, cmake and a C/C++ compiler (Xcode command line tools on macOS). About 10 GB free disk for the larger models; each file is deleted after it is measured unless you pass `--keep-files`.

```bash
git clone https://anonymous.4open.science/r/open-weight-model-atlas && cd open-weight-model-atlas
OUT=bench/results/community/$(date +%F)_<your-machine-slug>.csv

# LLMs (llama.cpp). Pick models from bench/models.yaml; add --quants Q4_K_M,Q8_0 to limit the ladder.
bench/run_llm.sh  --model qwen3-4b      --machine-id <your-machine-slug> --out "$OUT" \
                  --accelerator "<GPU name or none>"
# NVIDIA GPU: build llama.cpp with CUDA yourself and pass --llama-bench <path> --backend llama_cpp_cuda --ngl 99
#   python3 bench/llm_bench.py --model qwen3-4b --llama-bench ~/llama.cpp/build/bin/llama-bench \
#       --backend llama_cpp_cuda --ngl 99 --machine-id <slug> --accelerator "RTX 4090" --out "$OUT"

bench/run_ternary.sh --machine-id <your-machine-slug> --out "$OUT"   # optional, Linux/macOS
bench/run_asr.sh     --machine-id <your-machine-slug> --out "$OUT"   # optional
bench/run_tts.sh     --machine-id <your-machine-slug> --out "$OUT"   # optional
```

On macOS, `run_llm.sh` measures both CPU (`llama_cpp_cpu`) and GPU (`llama_cpp_metal`). Close other heavy apps and keep the machine on mains power. The protocol (warm-up, 3 repeats, what is logged) is in [`docs/project-knowledge/06_speed_protocol.md`](docs/project-knowledge/06_speed_protocol.md).

**Machine slug:** short, lowercase, describes the hardware, e.g. `rtx4090_r9-7950x_64g`, `m3max_64g`, `i7-1260p_32g`. No names or locations.

### 2. Check the CSV

The harness fills hardware columns automatically. Please check by hand:

- `machine_id` is your slug, `measured_by` is `community`.
- `tier_id` is set if your machine matches an atlas tier (see [`config/compute_tiers.yaml`](config/compute_tiers.yaml), e.g. `apple_32g`, `gpu_24g`); leave empty otherwise.
- `accelerator` names your GPU (or `none`).
- Rows with `status=failed` can stay; they tell us what does not work on your setup.

The column layout is in [`bench/results/community/TEMPLATE.csv`](bench/results/community/TEMPLATE.csv).

### 3. Open a pull request

Add only your CSV under `bench/results/community/` and fill in the PR template below. One PR per machine is ideal.

```
### Machine
- machine_id:
- CPU / cores:
- RAM:
- GPU / VRAM (or none):
- OS and version:
- Power mode / notes (laptop on battery? thermal limits?):

### Harness
- repo commit you ran:
- commands:

- [ ] I ran these benchmarks myself on this machine.
- [ ] The CSV contains only results (no code changes).
- [ ] I am fine with the results being published under CC BY 4.0.
```

Community rows are shown as **MEASURED (community)** and never mixed silently with project measurements or estimates.

## Code changes

- Keep the evidence rules: every number is MEASURED, PUBLISHED or PREDICTED, never mixed.
- License classifications quote the clause they rely on and are **not legal advice**.
- No API keys or tokens in code, configs or issues. Use environment variables (`.env.example`).
- Run `make validate` before opening a PR.

By contributing you agree that code is released under the MIT License (`LICENSE`) and data under CC BY 4.0 (`DATA_LICENSE`).
