"""Exact centered-kernel bound for the finite q7 endpoint prefix."""

from fractions import Fraction as F
from functools import cache
from math import comb, factorial
from pathlib import Path
import json


@cache
def interval_moment(degree):
    return F(2, degree + 1) if degree % 2 == 0 else F(0)


@cache
def ordered_moment(r, s):
    return sum((F(comb(2, a) * comb(2, b) * (-1)**b, r + a + 1)
                * (interval_moment(r + s + a + b + 1)
                   - (-1)**(r + a + 1) * interval_moment(s + b))
                for a in range(3) for b in range(3)), F(0))


@cache
def green_moment(r, s):
    ar = F(1, 2 * (r + 1) * (r + 3)) if r % 2 == 0 else F(0)
    ass = F(1, 2 * (s + 1) * (s + 3)) if s % 2 == 0 else F(0)
    return 16 * ar * ass + (ordered_moment(r, s) + ordered_moment(s, r)) / 16


def endpoint_bound(h):
    n, x = h - 8, h * (h - 1)
    norm = sum((comb(r + 3, 3) * comb(s + 3, 3)
                * comb(n - r - s + 7, 7) * green_moment(r, s)**2
                for r in range(n + 1) for s in range(n - r + 1)), F(0)) / 4**n
    pg = F((x - 30) * (x - 12) * (x - 2)
           * (x**4 - 68*x**3 + 1212*x*x - 5040*x + 2822400), 101606400)
    fh = F(factorial(h - 1)**2, factorial(2*h - 2))
    bound = 4374 * F(1568352, 8575)**2 * norm / (2 * F(999, 1000) * fh * pg)
    return {"weight": h, "centered_functional_squared_norm": str(norm),
            "normalized_squared_bound": str(bound), "less_than_26000": bound < 26000}


rows = [endpoint_bound(h) for h in range(30, 68, 2)]
maximum = max(rows, key=lambda row: F(row["normalized_squared_bound"]))
record = {
    "q": 7, "weights": [row["weight"] for row in rows],
    "method": "Exact full homogeneous product-D2 norm of the centered endpoint functional; bounds its quasiprimary restriction.",
    "coefficient_magnitude": "1568352/8575", "cluster_retention_lower_bound": "999/1000",
    "green_moment_00": str(green_moment(0, 0)), "rows": rows,
    "maximum_weight": maximum["weight"],
    "maximum_squared_bound": maximum["normalized_squared_bound"],
    "passed": all(row["less_than_26000"] for row in rows),
}
Path(__file__).with_suffix(".json").write_text(json.dumps(record, indent=2) + "\n")
print(json.dumps({"passed": record["passed"], "count": len(rows),
                  "maximum_weight": maximum["weight"],
                  "maximum_approximation": float(F(maximum["normalized_squared_bound"]))}))
