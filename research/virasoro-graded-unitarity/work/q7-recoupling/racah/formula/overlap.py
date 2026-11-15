"""Exact mixed-spin Racah overlap, D4 x D2 x D2, odd total degree.

raw_overlap(N,j,k) = <phi_j, swap(z,w) phi_k> / ||phi_j||^2.
Norms and overlaps are fractions; no polynomial expansion is required.
"""

from fractions import Fraction
from math import comb, factorial, prod


def rising(a, n):
    return prod(range(a, a + n))


def choose(n, k):
    return comb(n, k) if n >= 0 and 0 <= k <= n else 0


def primary_norm(j):
    return Fraction(factorial(j) * rising(11 + j, j),
                    rising(8, j) * rising(4, j))


def channel_norm(N, j):
    n = N - j
    return primary_norm(j) * Fraction(
        factorial(n) * rising(N + j + 15, n),
        rising(12 + 2 * j, n) * rising(4, n),
    )


def raw_overlap(N, j, k):
    assert N % 2 == 1 and 0 <= j <= N and 0 <= k <= N
    result = Fraction(0)
    for r in range(j + 1):
        outer = choose(N - k, j - r)
        if not outer:
            continue
        for a in range(min(k, r) + 1):
            numerator = (outer * comb(k, a) * (-1)**(k - a)
                         * choose(N - k - j + r, r - a))
            denominator = (rising(8, a) * rising(4, j - r)
                           * factorial(3 + k - a)
                           * rising(N - j + 4, k + r + 8))
            result += Fraction(numerator, denominator)
    return ((-1)**(j + 1) * factorial(j) * factorial(11 + 2 * k)
            * result / primary_norm(j))


def eigenvalue(j):
    return Fraction((-1)**j * rising(4, j), rising(8, j))


def positive_part_certificate(N, target=Fraction(2, 7)):
    """Rational congruence of target*I - (D+ + sqrt(D+) U sqrt(D+))."""
    index = list(range(2, N + 1, 2))
    return [[channel_norm(N, j) * (
        ((target / eigenvalue(j) - 1) if j == k else 0)
        - raw_overlap(N, j, k)
    ) for k in index] for j in index]
