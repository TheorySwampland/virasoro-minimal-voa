# /// script
# dependencies = ["sympy", "python-flint"]
# ///
"""Test the first perverse point-span flag against the Virasoro length-one line.

The unique displacement-four isolated point at weight four has geometric
bipartition ((2),(2)), corresponding to AFLT ((1,1),(1,1)).
Its I3 eigenvalue is simple at q=7 and q=9.
"""

from collections import Counter
from math import factorial
from pathlib import Path
import importlib.util
import json
import sympy as sp


HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("gram", HERE.parent / "computation" / "gram.py")
gram = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gram)


def partitions(n, minimum=1, bound=None):
    if n == 0:
        return [()]
    bound = min(n, n if bound is None else bound)
    return [(head,)+tail for head in range(bound, minimum-1, -1)
            for tail in partitions(n-head, minimum, head)]


def run(q):
    x = sp.Rational(2, q)
    c = 13-6*x-6/x
    vir = gram.Vacuum(str(c))
    basis = [(v, b) for hv in range(5) for v in partitions(hv, 2)
             for b in partitions(4-hv)]
    index = {state: i for i, state in enumerate(basis)}

    def b_act(mode, state):
        v, b = state
        if mode < 0:
            return {(v, tuple(sorted(b+(-mode,), reverse=True))): sp.Integer(1)}
        if mode not in b:
            return {}
        remaining = list(b)
        remaining.remove(mode)
        return {(v, tuple(remaining)): x*mode*b.count(mode)/2}

    def word(modes, state):
        current = {state: sp.Integer(1)}
        for mode in reversed(modes):
            result = {}
            for old, a in current.items():
                for new, b in b_act(mode, old).items():
                    result[new] = result.get(new, 0)+a*b
            current = result
        return current

    matrix = sp.zeros(len(basis))
    for j, state in enumerate(basis):
        v, b = state
        for k in list(range(-4, 0))+list(range(1, 5)):
            for vv, coefficient in vir.act(k, v).items():
                for new, coefficient2 in b_act(-k, (vv, b)).items():
                    matrix[index[new], j] += x*sp.Rational(str(coefficient))*coefficient2
        for k in range(1, 5):
            for new, coefficient in word((-k, k), state).items():
                matrix[index[new], j] += 2*(1-x)*k*coefficient
        for m in range(1, 5):
            for n in range(1, 5-m):
                for modes in ((-m, -n, m+n), (-m-n, m, n)):
                    for new, coefficient in word(modes, state).items():
                        matrix[index[new], j] += coefficient

    metric = sp.zeros(len(basis))
    for i, (v, b) in enumerate(basis):
        bnorm = sp.Integer(1)
        for mode, multiplicity in Counter(b).items():
            bnorm *= factorial(multiplicity)*(x*mode/2)**multiplicity
        for j, (vv, bb) in enumerate(basis):
            if b == bb:
                metric[i, j] = sp.Rational(str(vir.inner(v, vv)))*bnorm
    assert metric*matrix == matrix.T*metric
    eigenvalue = 2*x-4*x*x
    nullspace = (matrix-eigenvalue*sp.eye(len(basis))).nullspace()
    assert len(nullspace) == 1
    vector = nullspace[0]
    # Normalize the coefficient of L_{-2}^2 to one when it is nonzero.
    top = index[((2, 2), ())]
    assert vector[top] != 0
    vector /= vector[top]
    norm = (vector.T*metric*vector)[0]
    stress4 = sp.zeros(len(basis), 1)
    stress4[index[((4,), ())]] = 1
    pairing = (vector.T*metric*stress4)[0]
    row = {"q": q, "x": str(x), "c": str(c),
           "basis": basis, "rescaled_I3": [[str(a) for a in matrix.row(i)] for i in range(matrix.rows)],
           "eigenvalue": str(eigenvalue), "eigenspace_dimension": len(nullspace),
           "bad_point_vector": [str(a) for a in vector], "norm": str(norm),
           "pairing_with_L_minus4": str(pairing), "length_one_in_point_span": pairing == 0}
    return row


rows = [run(q) for q in (7, 9)]
(HERE / "flag-test.json").write_text(json.dumps(rows, indent=2)+"\n")
for row in rows:
    print(json.dumps({key: row[key] for key in ("q", "eigenvalue", "norm", "pairing_with_L_minus4", "length_one_in_point_span")}))
