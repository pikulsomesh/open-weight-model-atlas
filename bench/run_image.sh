#!/usr/bin/env bash
# Text-to-image speed (s per 1024x1024 image at fixed steps). Deferred: a 4 vCPU runner cannot
# run SDXL-class models in useful time. Protocol: docs/project-knowledge/06_speed_protocol.md (section 6).
# Must log: hardware (lscpu / sysctl), OS, backend version, threads, quant, repeats.
set -euo pipefail
echo "bench/run_image.sh: not implemented yet (Phase 5)" >&2
exit 0
