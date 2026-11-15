"""Derive the even double-pair endpoint moment and decay certificate.

Run: uv run --with sympy python <this-file>
"""

import json
from fractions import Fraction
from math import prod
from pathlib import Path

import sympy as s

N, n = s.symbols("N n", integer=True, nonnegative=True)
v, r = s.symbols("v r")
difference_density = s.Poly(s.expand(39200 * s.integrate(
    (v+r)**3*(1-v-r)**3*v**3*(1-v)**3, (v, 0, 1-r))), r)
first_moment = s.factor(sum(coefficient/(N+power+1)
                           for (power,), coefficient in difference_density.terms()))
expected_first = 1411200 / s.prod(N+j for j in [1, 3, 5, 7, 8, 10, 12, 14])
assert s.cancel(first_moment - expected_first) == 0
numerator = ((2*n+11)*s.rf(n+1, 3)*s.rf(n+8, 3)
             * s.rf(N-n+1, 3)*s.rf(N+n+12, 3))
denominator = s.rf(n+4, 4)**2
quotient, remainder = s.div(s.Poly(numerator, n), s.Poly(denominator, n))
polynomial_sum = sum(
    coefficient*(s.bernoulli(power+1, N+1)-s.bernoulli(power+1, 0))/(power+1)
    for (power,), coefficient in quotient.terms()
)
parts = []
moment_sum = polynomial_sum
for j in range(4, 8):
    regular = s.cancel((n+j)**2 * numerator / denominator)
    double = s.factor(regular.subs(n, -j))
    simple = s.factor(s.diff(regular, n).subs(n, -j))
    parts.append({"j": j, "simple": str(simple), "double": str(double)})
    moment_sum += simple*(s.harmonic(N+j)-s.harmonic(j-1))
    moment_sum += double*(s.harmonic(N+j, 2)-s.harmonic(j-1, 2))

reconstruction = quotient.as_expr() + sum(
    s.sympify(item["simple"], locals={"N": N})/(n+item["j"])
    + s.sympify(item["double"], locals={"N": N})/(n+item["j"])**2
    for item in parts
)
assert s.cancel(reconstruction - numerator/denominator) == 0
moment = 98784000 * moment_sum / s.rf(N+1, 14)

def rational_bound(total):
    harmonic = sum((Fraction(1, k) for k in range(1, total+2)), Fraction())
    return Fraction(197568000, prod(range(total+4, total+12))) * harmonic

bound50 = rational_bound(50)
bound22 = rational_bound(22)
assert bound22 < Fraction(1, 700)
assert bound50 < Fraction(1, 56500)
output = {
    "first_moment": str(first_moment),
    "beta_difference_density": str(s.factor(difference_density.as_expr())),
    "second_moment": str(moment),
    "partial_fraction_polynomial": str(s.factor(quotient.as_expr())),
    "partial_fraction_polynomial_sum": str(s.factor(polynomial_sum)),
    "partial_fraction": parts,
    "R50": str(bound50),
    "R22": str(bound22),
    "comparison": "R50 < 1/56500",
}
Path(__file__).with_name("endpoint.json").write_text(json.dumps(output, indent=2)+"\n")
print("Exact endpoint partial fraction identity verified.")
print("Beta-difference first moment verified.")
print("R50 =", bound50, "< 1/56500")
print("R22 =", bound22, "< 1/700")
