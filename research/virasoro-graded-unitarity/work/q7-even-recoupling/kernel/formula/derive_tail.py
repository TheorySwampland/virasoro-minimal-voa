"""Derive a even-degree resolvent tail certificate from one Racah row.

Run: uv run --with sympy python <this-file>
"""

import json
from pathlib import Path

import sympy as s

N, k, m, u = s.symbols("N k m u", integer=True, nonnegative=True)
x = N * (N + 15)
y = k * (k + 11)
P = 36*x*x - 576*x - 117*x*y + 91*y*y + 780*y
den = (s.rf(N + 1, 11) * s.rf(N + 4, 11) * N * (N - 1)
       * (N + 2) * (N + 3) * (N + 12) * (N + 13)
       * (N + 15) * (N + 16))
base = ((2*k + 11) * s.rf(N + k + 12, 3)
        * s.rf(N - k + 1, 3) * P**2)
C_squared = 330 * base * s.rf(k + 1, 10) * s.rf(k + 4, 4) / den

first_poly = s.Poly(base * s.rf(k + 1, 10), k)
first_sum = sum(
    coefficient * (s.euler(power, 0) + s.euler(power, N + 1)) / 2
    for (power,), coefficient in first_poly.terms()
)
first_moment = s.factor(277200 * first_sum / den)
print("First moment derived", flush=True)

second_poly = s.Poly(base * s.rf(k + 1, 3) * s.rf(k + 8, 3), k)
second_sum = sum(
    coefficient * (s.bernoulli(power + 1, N + 1) - s.bernoulli(power + 1, 0))
    / (power + 1)
    for (power,), coefficient in second_poly.terms()
)
second_moment = s.factor(277200 * 840 * second_sum / den)
print("Second moment derived", flush=True)

lam = s.Rational(3, 10)
def eigenvalue(j):
    return (-1)**j * s.Rational(840, (j+4)*(j+5)*(j+6)*(j+7))

C22 = 119750400 * (18*x*x - 1809*x + 40898) / s.rf(N + 2, 12)
small = [s.factor(C_squared.subs(k, j)) for j in range(6)]
tail0 = 1 - sum(small)
tail1 = first_moment - sum(eigenvalue(j) * small[j] for j in range(6))
tail2 = second_moment - sum(eigenvalue(j)**2 * small[j] for j in range(6))
delta = lam - 2*eigenvalue(6)
lhs_bound = (sum(small[j] / (lam - 2*eigenvalue(j)) for j in range(3, 6))
             + tail0/lam + 2*tail1/lam**2 + 4*tail2/(lam**2*delta))
adverse = 2*eigenvalue(2) - lam
difference = s.factor((1 - C22)**2 / adverse - lhs_bound)
print("Difference factored", flush=True)
even_difference = s.factor(difference.subs(N, 2*m))
numerator, denominator = s.fraction(even_difference)
record = None
for shift in range(3, 151):
    shifted = s.Poly(numerator.subs(m, u + shift), u)
    coefficients = shifted.all_coeffs()
    if all(c > 0 for c in coefficients):
        record = {
            "m_min": shift,
            "N_min": 2*shift,
            "shifted_coefficients_descending": [str(c) for c in coefficients],
        }
        print(f"Positive coefficients for m >= {shift}, N >= {2*shift}", flush=True)
        break

output = {
    "target": str(lam),
    "C_squared": str(s.factor(C_squared)),
    "first_moment": str(first_moment),
    "second_moment": str(second_moment),
    "delta": str(delta),
    "adverse": str(adverse),
    "difference": str(difference),
    "even_numerator": str(numerator),
    "even_denominator": str(denominator),
    "record": record,
}
Path(__file__).with_name("tail-certificate.json").write_text(json.dumps(output, indent=2) + "\n")
