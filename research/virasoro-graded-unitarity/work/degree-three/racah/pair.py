"""Exact pair-Casimir operator on symmetric triple quasiprimary polynomials.

Run: uv run --with sympy python pair.py
This tests the proposed c^2 coefficient operator, not the full cubic Gram form.
"""

import json
from functools import cache

import sympy as s


x, y, z = s.symbols("x y z")
mean = (x+y+z)/3
e2 = (x-mean)*(y-mean)+(y-mean)*(z-mean)+(z-mean)*(x-mean)
e3 = (x-mean)*(y-mean)*(z-mean)


@cache
def pair_operator(degree):
    """r(C12), where C12 has spectrum (4+n)(3+n)."""
    matrix = s.zeros(degree+1)
    for a in range(degree+1):
        b = degree-a
        matrix[a,a] = 2*a*b+4*a+4*b+12
        if a:
            matrix[a-1,a] = -a*(b+4)
        if b:
            matrix[a+1,a] = -b*(a+4)
    identity = s.eye(degree+1)
    return 288*(matrix-identity)*(matrix*(matrix-2*identity)*(matrix-6*identity)).inv()


def apply_pair(polynomial):
    terms = s.Poly(polynomial,x,y,z).as_dict()
    result = 0
    degree = s.Poly(polynomial,x,y,z).total_degree()
    for k in range(degree+1):
        pair = {a:coefficient for (a,b,kk),coefficient in terms.items() if kk==k}
        if not pair:
            continue
        m = degree-k
        vector = pair_operator(m)*s.Matrix([pair.get(a,0) for a in range(m+1)])
        result += sum(vector[a]*x**a*y**(m-a)*z**k for a in range(m+1))
    return s.expand(result)


def inner(left,right):
    a = s.Poly(left,x,y,z).as_dict()
    b = s.Poly(right,x,y,z).as_dict()
    return sum(coefficient*b.get(monomial,0)*s.prod(s.factorial(n)/s.rf(4,n) for n in monomial)
               for monomial,coefficient in a.items())


def main():
    for degree in range(11):
        basis = [s.expand(e2**a*e3**b) for a in range(degree//2+1)
                 for b in range(degree//3+1) if 2*a+3*b==degree]
        if not basis:
            continue
        gram = s.Matrix([[inner(left,right) for right in basis] for left in basis])
        # For symmetric bra and ket, all three pair contributions coincide.
        correction = 3*s.Matrix([[inner(left,apply_pair(right)) for right in basis] for left in basis])
        matrix = gram.inv()*correction
        print(json.dumps({"weight":degree+6,"dimension":len(basis),
                          "trace":str(s.factor(s.trace(matrix))),
                          "characteristic_polynomial":str(s.factor(matrix.charpoly().as_expr()))}),flush=True)


if __name__ == "__main__":
    main()
