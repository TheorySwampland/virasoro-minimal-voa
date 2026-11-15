"""Exact finite remainder for the sharp odd recoupling bound 5/18.

Run: uv run --with python-flint python <this-file>
The analytic resolvent certificate covers every odd N>=29.
"""

from pathlib import Path
import json

from flint import fmpq

from refined import certificate


HERE = Path(__file__).resolve().parent
BOUND = fmpq(5, 18)


if __name__ == "__main__":
    records = []
    for total in range(7, 29, 2):
        record = certificate(total, BOUND)
        records.append(record)
        print(f"N={total}: {record['dimension']} positive sharp LDL pivots", flush=True)
    (HERE / "sharp-certificate.json").write_text(json.dumps(records, indent=2)+"\n")
