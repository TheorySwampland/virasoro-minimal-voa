"""Derive exact all-weight Schur tail certificates from Racah row sums.

Run: uv run --with sympy python <this-file>
"""

import json
from pathlib import Path

import sympy as s

N, k, m, ell, u = s.symbols('N k m ell u', integer=True, nonnegative=True)
x = N * (N + 15)
y = k * (k + 11)
polynomial = 36*x*x - 576*x - 117*x*y + 91*y*y + 780*y
summand = ((2*k + 11)*s.rf(k + 1, 10)*s.rf(N + k + 12, 3)
           * s.rf(N - k + 1, 3)*polynomial**2)
polynomial_even = s.Poly(summand.subs({N: 2*m + 1, k: 2*ell}), ell)
summed = sum(coefficient*(s.bernoulli(power + 1, m + 1)
                          - s.bernoulli(power + 1, 2))/(power + 1)
             for (power,), coefficient in polynomial_even.terms())
denominator = (s.rf(N + 1, 11)*s.rf(N + 4, 11)*N*(N - 1)
               * (N + 2)*(N + 3)*(N + 12)*(N + 13)*(N + 15)*(N + 16))
row_sum = s.factor(277200*summed/denominator.subs(N, 2*m + 1))
C22 = (-119750400*(18*x*x - 1809*x + 40898)/s.rf(N + 2, 12))
r2 = s.Rational(5, 18)
rest_bound = s.Rational(7, 33)
records = []
for target in (s.Rational(2, 7), s.Rational(9, 32)):
    difference = s.factor((target - r2*(1 + C22.subs(N, 2*m + 1)))
                          * (target - rest_bound) - r2*row_sum)
    numerator, positive_denominator = s.fraction(difference)
    for shift in range(3, 101):
        shifted = s.Poly(numerator.subs(m, u + shift), u)
        coefficients = shifted.all_coeffs()
        if all(coefficient > 0 for coefficient in coefficients):
            break
    else:
        raise RuntimeError('No positive-coefficient shift found')
    records.append({
        'target': str(target),
        'm_min': shift,
        'N_min': 2*shift + 1,
        'schur_numerator': str(numerator),
        'positive_denominator': str(positive_denominator),
        'shifted_coefficients_descending': [str(c) for c in coefficients],
    })
    print(f'target={target}: all coefficients positive for m >= {shift}, N >= {2*shift+1}')
output = {
    'meaning': 'S_N = sum over even k=4,...,N-1 of R_k C_{2k}^2; N=2m+1',
    'row_sum': str(row_sum),
    'C22': str(C22),
    'records': records,
}
Path(__file__).with_name('tail-certificate.json').write_text(json.dumps(output, indent=2) + '\n')
