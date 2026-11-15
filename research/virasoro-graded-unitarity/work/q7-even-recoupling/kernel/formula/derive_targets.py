"""Retune the proved even Racah moments to several resolvent targets.

Run after derive_tail.py, using uv run --with sympy python <this-file>.
"""

import json
from pathlib import Path

import sympy as s

HERE = Path(__file__).resolve().parent
source = json.loads((HERE / 'tail-certificate.json').read_text())
N, k, m, u = s.symbols('N k m u', integer=True, nonnegative=True)
variables = {'N': N, 'k': k}
a = s.sympify(source['C_squared'], locals=variables)
M1 = s.sympify(source['first_moment'], locals=variables)
M2 = s.sympify(source['second_moment'], locals=variables)
x = N*(N + 15)
C22 = 119750400*(18*x*x - 1809*x + 40898)/s.rf(N + 2, 12)


def eigenvalue(j):
    return (-1)**j*s.Rational(840, (j+4)*(j+5)*(j+6)*(j+7))


small = [s.factor(a.subs(k, j)) for j in range(6)]
T0 = 1 - sum(small)
T1 = M1 - sum(eigenvalue(j)*small[j] for j in range(6))
T2 = M2 - sum(eigenvalue(j)**2*small[j] for j in range(6))
records = []
for target in (s.Rational(3, 10), s.Rational(9, 32), s.Rational(253, 900)):
    adverse = 2*eigenvalue(2) - target
    delta = target - 2*eigenvalue(6)
    bound = (sum(small[j]/(target - 2*eigenvalue(j)) for j in range(3, 6))
             + T0/target + 2*T1/target**2 + 4*T2/(target**2*delta))
    difference = s.factor((1 - C22)**2/adverse - bound)
    numerator, denominator = s.fraction(s.factor(difference.subs(N, 2*m)))
    for shift in range(3, 201):
        shifted = s.Poly(numerator.subs(m, u + shift), u)
        coefficients = shifted.all_coeffs()
        if all(coefficient > 0 for coefficient in coefficients):
            break
    else:
        raise RuntimeError(f'No positive shift for target {target}')
    records.append({
        'target': str(target),
        'adverse': str(adverse),
        'delta': str(delta),
        'N_min': 2*shift,
        'm_min': shift,
        'difference': str(difference),
        'even_numerator': str(numerator),
        'even_denominator': str(denominator),
        'shifted_coefficients_descending': [str(c) for c in coefficients],
    })
    print(f'target={target}: {len(coefficients)} positive coefficients, N >= {2*shift}', flush=True)

output = {
    'domain': 'even N; Uv=v and v0=v1=0; quadratic form compression only',
    'C_squared': source['C_squared'],
    'first_moment': source['first_moment'],
    'second_moment': source['second_moment'],
    'C22': str(C22),
    'records': records,
}
(HERE / 'retuned-tail.json').write_text(json.dumps(output, indent=2) + '\n')
