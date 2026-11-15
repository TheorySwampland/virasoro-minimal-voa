"""Test Cherednik self-adjointness against the recorded Virasoro dual metric.

Run: uv run --with sympy python <this-file>
The target metric is the exact h=8 matrix already derived in
../kernel/jack/README.md; this calculation tests a new operator identity.
"""

import sympy as sp


z, w = sp.symbols("z w")
coupling = sp.Rational(1, 2)
basis = [(z - w)**2 * (z**2 + w**2), (z - w)**2 * z * w]


def dunkl(polynomial, coordinate, other, parameter=coupling):
    reflected = polynomial.xreplace({coordinate: other, other: coordinate})
    return sp.cancel(
        sp.diff(polynomial, coordinate)
        - parameter * (polynomial - reflected) / (coordinate - other)
    )


def operator(polynomial):
    return sp.expand(
        z * dunkl(z * dunkl(polynomial, z, w), z, w)
        + w * dunkl(w * dunkl(polynomial, w, z), w, z)
    )


columns = []
for polynomial in basis:
    result = operator(polynomial)
    first = result.coeff(z, 4)
    second = sp.expand(result - first * basis[0]).coeff(z, 3).coeff(w, 1)
    assert sp.expand(result - first * basis[0] - second * basis[1]) == 0
    columns.append(sp.Matrix([first, second]))

operator_matrix = sp.Matrix.hstack(*columns)
target_metric = sp.Matrix([
    [sp.Rational(883, 41943), -sp.Rational(791, 83886)],
    [-sp.Rational(791, 83886), sp.Rational(581, 83886)],
])
defect = target_metric * operator_matrix - operator_matrix.T * target_metric
print("K =", operator_matrix)
print("M K - K^T M =", defect)
print("Cherednik-eigenvector pairing =", (sp.Matrix([[1, sp.Rational(6, 5)]])
      * target_metric * sp.Matrix([0, 1]))[0])


def sign_module_pairing(left, right):
    value = 0
    for (z_power, w_power), coefficient in sp.Poly(left, z, w).terms():
        result = right
        for _ in range(z_power):
            result = dunkl(result, z, w, -coupling)
        for _ in range(w_power):
            result = dunkl(result, w, z, -coupling)
        value += coefficient * result.subs({z: 0, w: 0})
    return sp.simplify(value)


# Multiplication by z-w intertwines the sign standard module at c=1/2
# with the two-equals ideal. Set the squared norm of z-w to one.
sign_basis = [sp.cancel(polynomial / (z - w)) for polynomial in basis]
cherednik_metric = sp.Matrix([
    [sign_module_pairing(left, right) for right in sign_basis]
    for left in sign_basis
])
assert cherednik_metric * operator_matrix == operator_matrix.T * cherednik_metric
print("Unitary Cherednik Gram, ||z-w||^2=1:", cherednik_metric)
