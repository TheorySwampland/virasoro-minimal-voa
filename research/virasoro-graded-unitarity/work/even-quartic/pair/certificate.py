"""Exact endpoint and polynomial certificate for the even pair tail bound."""

from fractions import Fraction as F
from math import prod


def multiply(left, right):
    out = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return out


def factors(constants):
    value = [1]
    for constant in constants:
        value = multiply(value, [constant, 1])
    return value


denominator = factors(range(4, 8))
denominator = multiply(denominator, denominator)
numerator = multiply([11, 2], factors([1, 1, 2, 3, 8, 9, 10]))
difference = [2 * a - b for a, b in zip(denominator, numerator)]
assert all(coefficient >= 0 for coefficient in difference)
assert difference[-1] == 0
assert list(reversed(difference[:-1])) == [
    9, 414, 7596, 72558, 391887, 1206468, 1984428, 1363680
]

excitation = 20
denominator = prod(excitation + j for j in range(4, 12))
s = F(6652800, denominator)
harmonic = sum((F(1, j) for j in range(1, excitation + 2)), F(0))
remainder = F(197568000, denominator) * harmonic
assert s == F(11, 525915) < F(1, 45000)
assert remainder == F(132006371, 58299571044) < F(1, 400)
assert F(2401, 44700) < F(1, 16)
assert F(19, 9) + F(1, 4) < F(5, 2)
assert F(42, 45000) < F(1, 1000)
print("Exact polynomial and endpoint inequalities passed.")
