"""Reproduce the fixed-parameter Jack obstruction using exact arithmetic.

Run: uv run --with python-flint --with sympy python <this-file>
"""

from pathlib import Path
import sys

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "computation"))
from gram import Vacuum, partitions


z, w = sp.symbols("z w")
vacuum = Vacuum("-22/5")


def dual_metric(degree):
    weight = degree + 6
    basis = sorted(
        (state for state in partitions(weight)
         if len(state) <= 2
         and all(state[i] - state[i + 1] >= 2
                 for i in range(len(state) - 1))),
        key=len,
    )
    gram = sp.Matrix([
        [sp.Rational(str(vacuum.inner(left, right))) for right in basis]
        for left in basis
    ])
    lower = sum(len(state) < 2 for state in basis)
    schur = (gram[lower:, lower:]
             - gram[lower:, :lower] * gram[:lower, :lower].inv()
             * gram[:lower, lower:])
    polynomials = [
        sp.expand((z - w)**2 * (
            z**a * w**(degree - a)
            + (z**(degree - a) * w**a if a != degree - a else 0)))
        for a in range(degree, (degree + 1)//2 - 1, -1)
    ]
    coefficients = sp.Matrix([
        [sp.Poly(f, z, w).coeff_monomial(
            z**(state[0] - 2) * w**(state[1] - 2))
         for f in polynomials]
        for state in basis[lower:]
    ])
    return coefficients.T * schur.inv() * coefficients


for degree in (2, 4):
    metric = dual_metric(degree)
    coefficient = -metric[-2, -1]/metric[-1, -1]
    forced_parameter = sp.factor(2/coefficient - 1)
    print(f"degree={degree}, metric={metric}")
    print(f"forced Jack parameter={forced_parameter}")
