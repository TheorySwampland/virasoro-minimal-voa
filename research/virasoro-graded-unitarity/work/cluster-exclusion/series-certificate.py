"""Exact finite arithmetic certificate for the clustered pair-series constant."""

from fractions import Fraction
from math import comb, prod


def term(j: int) -> Fraction:
    schmidt_squared = Fraction(
        comb(2 * j, j) * comb(2 * j + 6, j + 3),
        comb(4 * j + 6, 2 * j + 3),
    )
    prefactor = Fraction(
        48 * (4 * j + 7) * (4 * j * j + 14 * j + 11),
        prod(2 * j + k for k in range(2, 7)),
    )
    return prefactor * (1 + (2 * j - 1) * schmidt_squared)


upper_tenths = (36, 31, 25, 21, 18, 15, 13, 11, 10, 9)
for j, numerator in enumerate(upper_tenths, start=1):
    assert term(j) < Fraction(numerator, 10)

prefix_upper = sum(Fraction(numerator, 10) for numerator in upper_tenths)
assert prefix_upper == Fraction(189, 10)
assert prefix_upper < 19
assert Fraction(3) < Fraction(7, 4) ** 2
assert 2 + 16 * Fraction(7, 4) == 30

print("All ten exact prefix inequalities hold.")
print("Prefix < 19; analytic tail < 30; full series < 49.")
