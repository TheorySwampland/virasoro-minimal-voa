"""Exact endpoint-functional norms, without Virasoro Gram matrices."""

import json
from collections import Counter
from functools import cache
from math import comb, factorial
from pathlib import Path
import sys

from flint import fmpq

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "volterra-bound/scalar"))
from sequence import current, partitions_exact, splits


@cache
def fourth_reciprocal(word):
    return sum((current(left) * current(right) for left, right in splits(word)), fmpq(0))


@cache
def endpoint_coefficient(word):
    """Coefficient in S(0) S(1) u(1)^(-4), before physical prefactor."""
    if 2 not in word:
        return fmpq(0)
    tail = list(word)
    tail.remove(2)
    result = fmpq(0)
    for n in set(tail):
        remaining = tail.copy()
        remaining.remove(n)
        result += (n**3 - n) * fourth_reciprocal(tuple(remaining))
    return 6 * result


def full_norm(h):
    result = fmpq(0)
    for word in partitions_exact(h, 4):
        value = endpoint_coefficient(word)
        if not value:
            continue
        multiplicity = 1
        oscillator = fmpq(1)
        for n, count in Counter(word).items():
            multiplicity *= factorial(count)
            oscillator *= fmpq(n**3 - n, 12)**count
        result += value * value * multiplicity / oscillator
    return result


def qp_norm(h, full):
    result = full[h]
    coefficient = fmpq(1)
    for j in range(1, h - 8 + 1):
        coefficient *= -fmpq((h - j)**2, j * (2 * h - j - 1))
        result += coefficient * full[h - j]
    return result


def source_norm(h):
    x = h * (h - 1)
    polynomial = fmpq((x - 30) * (x - 12) * (x - 2)
                      * (x**4 - 68*x**3 + 1212*x**2 - 5040*x + 2822400),
                      101606400)
    return 2 * polynomial / comb(2*h - 2, h - 1)


def main():
    full = {}
    output = []
    prefactor = fmpq(-34, 7) * fmpq(31, 35)**2
    for h in range(8, 67):
        full[h] = full_norm(h)
        projected = qp_norm(h, full)
        if h % 2:
            assert projected == 0
            continue
        assert projected > 0
        bound = prefactor**2 * projected / source_norm(h) * fmpq(1000, 999)
        record = {"weight": h, "full_norm": str(full[h]),
                  "qp_norm": str(projected),
                  "normalized_endpoint_squared_bound": str(bound),
                  "bound_approx": float(bound)}
        output.append(record)
        print(json.dumps(record), flush=True)
    (HERE / "scalar.json").write_text(json.dumps(output, indent=2) + "\n")


if __name__ == "__main__":
    main()
