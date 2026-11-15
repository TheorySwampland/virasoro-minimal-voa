# /// script
# dependencies = ["sympy"]
# ///
"""Exact weight-two AFLT calculation; run with uv run check.py."""

import sympy as sp

s = sp.symbols("s", positive=True)
d = s - 1 / s
c = 1 - 6 * d**2

# b = i*s, Q = i*d, P = Q/2; columns in (T, a_-1^2, a_-2).
v2 = sp.Matrix([-2 * d / s, 2 * d * (2 * d - 1 / s), 2 * d * (2 * d - 1 / s) / s])
v11 = sp.Matrix([2 * s * d, 2 * d * (2 * d + s), -2 * s * d * (2 * d + s)])
vm = sp.Matrix([-1, 1, d])
change = sp.Matrix.hstack(v2, v11, vm)
gram = sp.diag(c / 2, sp.Rational(1, 2), 1)
aflt_gram = (change.T * gram * change).applyfunc(sp.factor)
print("AFLT Gram matrix in s, with 0 < s^2 <= 2/5:")
print(aflt_gram)
assert all(aflt_gram[i, j] == 0 for i in range(3) for j in range(3) if i != j)

sign = change * sp.diag(1, 1, -1) * change.inv()
stress = sp.Matrix([1, 0, 0])
expected = stress + 3 * c / (c + 2) * vm
assert (sign * stress - expected).applyfunc(sp.simplify) == sp.zeros(3, 1)
print("J_A T:")
print(expected.applyfunc(sp.factor))
print("Projected pairing S(pi v2, pi vm):", sp.factor(v2[0] * vm[0] * c / 2))
