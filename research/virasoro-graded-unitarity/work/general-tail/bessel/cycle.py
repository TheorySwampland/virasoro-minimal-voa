"""Exact all-degree cycle constant from the positive Bessel recurrence.

Run: uv run python <this-file> <degree>
"""

import argparse
from fractions import Fraction
from math import factorial


def cycle_constant(degree):
    """Return a_degree=d_degree/degree!, d_degree, and Tr(K**degree)."""
    if degree < 0:
        raise ValueError("degree must be nonnegative")
    trace = [Fraction(0) for _ in range(degree + 1)]
    coefficient = [Fraction(1)] + [Fraction(0) for _ in range(degree)]
    for n in range(1, degree + 1):
        trace[n] = (Fraction(1) if n == 1 else
                    sum((trace[j] * trace[n - j] for j in range(1, n)),
                        Fraction(0)) / n)
        coefficient[n] = 2 * sum(
            (trace[k] * coefficient[n - k] for k in range(1, n + 1)),
            Fraction(0)) / n
    return (coefficient[degree], factorial(degree) * coefficient[degree],
            trace[degree] if degree else None)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degree", type=int)
    args = parser.parse_args()
    a, d, trace = cycle_constant(args.degree)
    print(f"degree={args.degree}; a={a}; d={d}; trace={trace}")
