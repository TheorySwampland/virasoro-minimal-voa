"""Exact rational Q4 four-point and mixed TTQQ correlators at c=-68/7."""

from pathlib import Path
import json
import sys

import sympy as s
from flint import fmpq

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "computation"))
from gram import Vacuum, add_scaled


V = Vacuum(fmpq(-68, 7))
Q = {(2, 2): fmpq(1), (4,): fmpq(-3, 5)}
T = {(2,): fmpq(1)}


def mode(n, vector):
    result = {}
    for word, coefficient in vector.items():
        add_scaled(result, V.act(n, word), coefficient)
    return result


def qmode(n, vector):
    weight = sum(next(iter(vector))) if vector else 0
    result = {}
    for k in range(n - weight, -1):
        add_scaled(result, mode(k, mode(n - k, vector)))
    for k in range(-1, weight + 1):
        add_scaled(result, mode(n - k, mode(k, vector)))
    add_scaled(result, mode(n, vector), -fmpq(3, 10) * (n + 2) * (n + 3))
    return result


def inner(left, right):
    return sum((a * b * V.inner(x, y) for x, a in left.items()
                for y, b in right.items()), fmpq(0))


def rat(x):
    return s.Rational(str(x))


def qq_state(h):
    return qmode(4 - h, Q)


def tt_state(h):
    return mode(2 - h, T)


def main():
    z = s.Symbol("z")
    norm = rat(inner(Q, Q))
    qq = {8 - h: rat(inner(qq_state(h), qq_state(h))) for h in range(8)}
    f = norm ** 2 + sum(value * (z ** (-k) + (1 - z) ** (-k))
                       for k, value in qq.items())
    # The mixed function has only poles at 0 and 1, of order at most 8 and 4.
    mixed = [rat(inner(tt_state(h), qq_state(h))) for h in range(12)]
    coeff = s.symbols("b1:5")
    m = sum(mixed[h] * z ** (h - 8) for h in range(8))
    sol = s.solve([sum(coeff[k - 1] * s.binomial(k + j - 1, j)
                      for k in range(1, 5)) - mixed[8 + j]
                   for j in range(4)], coeff)
    m += sum(sol[coeff[k - 1]] / (1 - z) ** k for k in range(1, 5))
    result = {
        "central_charge": str(V.c), "q_norm": str(norm),
        "qqqq_pole_coefficients": {str(k): str(v) for k, v in sorted(qq.items())},
        "qqqq_rational": str(s.factor(f)),
        "ttqq_zero_poles": {str(8 - h): str(mixed[h]) for h in range(8)},
        "ttqq_one_poles": {str(k): str(sol[coeff[k - 1]]) for k in range(1, 5)},
        "ttqq_rational": str(s.factor(m)),
    }
    # First regular coefficients give independent finite Ward continuation data,
    # not an all-weight positivity test.
    result["continuation"] = []
    for h in range(8, 13):
        direct_q = rat(inner(qq_state(h), qq_state(h)))
        series_q = s.expand(s.series(f, z, 0, h - 7).removeO()).coeff(z, h - 8)
        direct_m = rat(inner(tt_state(h), qq_state(h)))
        series_m = s.expand(s.series(m, z, 0, h - 7).removeO()).coeff(z, h - 8)
        result["continuation"].append({"weight": h, "qqqq_match": direct_q == series_q,
                                       "ttqq_match": direct_m == series_m})
    (HERE / "fourpoint.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
