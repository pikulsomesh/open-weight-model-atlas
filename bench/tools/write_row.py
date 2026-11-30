"""Append one status row (failed/skipped) for a job that could not run. Usage:
write_row.py <out.csv> <machine_id> <task> <model_id> <status> <note>"""
import argparse
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from lib.common import CsvSink, base_row, sysinfo  # noqa: E402

out, machine, task, model, status, note = sys.argv[1:7]
a = argparse.Namespace(run_id=os.environ.get("GITHUB_RUN_ID", "local"), measured_by="project",
                       machine_id=machine, tier_id=None, accelerator="none")
CsvSink(out).write(base_row(a, sysinfo(), None) | {"task": task, "model_id": model, "test": "all",
                                                   "status": status, "notes": note})
