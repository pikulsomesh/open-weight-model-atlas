"""data/user_speeds/reports.jsonl -> user_speeds.json (site/speeds.html) and user_speeds.csv (download).

    python tools/build_user_speeds.py [output folder, default site/data]
"""
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from speedtest import reports  # noqa: E402


def main(out: str = "site/data") -> int:
    kept = reports.load()
    Path(out).mkdir(parents=True, exist_ok=True)
    (Path(out) / "user_speeds.json").write_text(json.dumps(reports.site_table(kept)) + "\n")
    rows = reports.rows(kept)
    if rows:
        with open(Path(out) / "user_speeds.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    print(f"user speeds: {len(kept)} report(s), {len(rows)} row(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(*sys.argv[1:2]))
