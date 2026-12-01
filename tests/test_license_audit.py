"""The curated license audit must pass its own checks and be up to date."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_license_audit_checks_pass_and_output_is_current():
    r = subprocess.run([sys.executable, str(ROOT / "tools" / "build_license_audit.py"), "--check"],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
