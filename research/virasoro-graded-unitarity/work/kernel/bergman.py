"""Compare the induced length-layer dual metric with product disk Bergman.

Run: uv run --with python-flint --with sympy python <this-file>
"""

from pathlib import Path
import sys

import sympy as s

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "computation"))
from gram import Vacuum, partitions


def rat(x):
    return s.Rational(str(x))


def admissible(state):
    return all(a - b >= 2 for a, b in zip(state, state[1:]))


def compositions(n, p):
    if p == 0:
        return [()] if n == 0 else []
    return [(i,) + tail for i in range(n + 1)
            for tail in compositions(n - i, p - 1)]


def layer_data(h, p):
    v = Vacuum("-22/5")
    lower = sorted((t for t in partitions(h) if admissible(t) and len(t) < p), key=lambda t: (len(t), t))
    upper = sorted(t for t in partitions(h) if admissible(t) and len(t) == p)
    if not upper:
        return
    all_basis = lower + upper
    gram = s.Matrix([[rat(v.inner(a, b)) for b in all_basis] for a in all_basis])
    k = len(lower)
    c = gram[k:, k:]
    if k:
        c -= gram[k:, :k] * gram[:k, :k].inv() * gram[:k, k:]
    exponents = compositions(h - 2*p, p)
    eval_matrix = s.Matrix([[rat(v.inner(a, tuple(i+2 for i in e))) for e in exponents] for a in all_basis])
    f = eval_matrix[k:, :]
    if k:
        f -= gram[k:, :k] * gram[:k, :k].inv() * eval_matrix[:k, :]
    z = s.symbols(f"z0:{p}")
    polynomials = [s.Poly(sum(f[i,j] * s.prod(z[t]**e[t] for t in range(p))
                              for j,e in enumerate(exponents)), *z) for i in range(len(upper))]
    moments = [s.prod(s.Rational(2, (i+1)*(i+2)*(i+3)) for i in e) for e in exponents]
    b = f * s.diag(*moments) * f.T
    return upper, c, f, b, z, exponents, polynomials


def layer(h, p):
    data = layer_data(h, p)
    if data is None:
        return
    upper, c, f, b, z, exponents, polynomials = data
    q = (b.inv() * ((-1)**p * c))
    print("weight", h, "length", p, "basis", upper)
    print("C", c)
    print("relative eigenvalue", q.eigenvals())
    if len(upper) <= 2:
        print("polynomial", [s.factor(t.as_expr()) for t in polynomials])
        print("B", b)


def primary_three():
    """The first two-dimensional primary multiplicity space, weight eighteen."""
    upper, c, f, b, z, exponents, polynomials = layer_data(18, 3)
    delta = s.prod(z[i]-z[j] for i in range(3) for j in range(i+1, 3))
    u = sum((z[i]-z[j])**2 for i in range(3) for j in range(i+1, 3))
    v = s.prod(sum(z)-3*z[i] for i in range(3))
    target = [s.Poly(delta**2 * u**3, *z), s.Poly(delta**2 * v**2, *z)]
    coeff = s.Matrix([[t.coeff_monomial(e) for t in target] for e in exponents])
    change = f.T.gauss_jordan_solve(coeff)[0]
    m = -change.T * c * change
    bp = change.T * b * change
    r = bp.inv() * m
    print("primary p3 h18, u=sum differences squared, v=prod(sum(z)-3zi)")
    print("M", m)
    print("B", bp)
    print("relative operator", r)
    print("eigenvalue", r.eigenvals())
    print("approximate", [n.evalf() for n in r.eigenvals()])


if __name__ == "__main__":
    for p, weights in [(1, range(2, 5)), (2, range(6, 11)), (3, range(12, 16))]:
        for h in weights:
            layer(h, p)
    primary_three()
