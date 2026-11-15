"""Exact Dirichlet–Jacobi boundary coefficients; no Virasoro Gram calculation.

Run: uv run python <this-file>
"""

from fractions import Fraction as Q
from math import factorial, prod


def rising(a, n):
    return prod(a + i for i in range(n))


def power_coefficients(coefficient, power, maximum):
    result = [Q(1)] + [Q(0)] * maximum
    for _ in range(power):
        result = [
            sum((result[k] * coefficient(n - k)
                 for k in range(n + 1)), Q(0))
            for n in range(maximum + 1)
        ]
    return result


def raw_identity(n, a):
    h = n + 8
    return Q(4374 * (16 * 200200)**2,
             factorial(15) * (h - 1) * h * (2*h - 1)) * a


maximum = 16
j4 = power_coefficients(
    lambda k: Q(6 * (k + 1), (k + 2) * (k + 3)), 4, maximum)
xi = [Q(rising(16, m) * factorial(m), rising(8, m)**2) * j4[m]
      for m in range(maximum + 1)]
for n in (4, 12, 16):
    a = (2*n + 15) * sum(
        ((-1)**(n - m)
         * Q(rising(16 + m, n - 1), factorial(m) * factorial(n - m))
         * xi[m] for m in range(n + 1)), Q(0))
    print(f"N={n}: a_N={a}; identity raw={raw_identity(n, a)}")

l4 = power_coefficients(
    lambda k: Q(3 * (k + 1), (2*k + 1) * (2*k + 3)), 4, 6)
d6 = Q(rising(Q(8), 12), rising(Q(17, 2), 12))
bound = raw_identity(12, l4[6] / d6)
print(f"c_6={l4[6]}; d_6={d6}")
print(f"uniform identity bound={bound}; decimal={float(bound)}")
