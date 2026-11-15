"""Exact beta-integral certificate for the cubic L=0 spectator edge.

Run with:
    uv run --with sympy python multicluster-certificate.py
"""

import sympy as sp


M = sp.symbols("M", integer=True, nonnegative=True)
a, x, y, d = sp.symbols("a x y d")

# Ordered insertion points a < a+x < a+x+y, with d=1-a-x-y.
g11 = a * (x + y + d)
g22 = (a + x) * (y + d)
g33 = (a + x + y) * d
g12 = a * (y + d)
g13 = a * d
g23 = (a + x) * d
permanent = sp.Poly(
    sp.expand(
        8 * g11 * g22 * g33
        + 4 * (g12**2 * g33 + g13**2 * g22 + g23**2 * g11)
        + 4 * g12 * g23 * g13
    ),
    a, x, y, d,
)

outside = 0
middle = 0
for (ia, ix, iy, id_), coefficient in permanent.terms():
    outside += (
        coefficient
        * sp.factorial(ia) * sp.factorial(ix) * sp.factorial(id_)
        / sp.rf(M + iy + 1, 9 - iy)
    )
    middle += (
        coefficient
        * sp.factorial(ia) * sp.factorial(ix)
        * sp.factorial(iy) * sp.factorial(id_)
        / sp.factorial(ix + iy + 1)
        / sp.rf(M + ix + iy + 2, 8 - ix - iy)
    )

# Four orders put the spectator outside the pair; two put it between.
integral = sp.factor(4 * outside + 2 * middle)
expected_integral = (
    8 * (M**2 + 15 * M + 32)
    / (3 * (M + 1) * (M + 2) * (M + 3)
       * (M + 4) * (M + 7) * (M + 8))
)
assert sp.factor(integral - expected_integral) == 0

# B_{M+6}/G_M after cancellation of factorials.
target_over_source = (
    sp.prod(2 * M + j for j in range(7, 11))
    * (M + 1) * (M + 2) * (M + 3)
    / (36 * (M + 4))
)
squared_coefficient = sp.factor(
    972 * target_over_source * integral**2 / (M + 5)**2
)
expected_coefficient = (
    768 * (2 * M + 7) * (2 * M + 9) * (M**2 + 15 * M + 32)**2
    / ((M + 1) * (M + 2) * (M + 3) * (M + 4)**2
       * (M + 5) * (M + 7)**2 * (M + 8)**2)
)
assert sp.factor(squared_coefficient - expected_coefficient) == 0
assert sp.limit(M**4 * squared_coefficient, M, sp.oo) == 3072
print("Exact beta integral, coefficient formula, and leading constant verified.")
