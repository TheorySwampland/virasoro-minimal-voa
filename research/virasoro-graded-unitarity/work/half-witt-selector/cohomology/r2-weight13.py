"""One exact positive-Witt cohomology block: r=2, total weight h=13."""

from functools import cache
import json
from pathlib import Path

import sympy as S

s, p = S.symbols("s p")


@cache
def power(k):
    if k == 0:
        return S.Integer(2)
    if k == 1:
        return s
    return S.expand(s * power(k - 1) - p * power(k - 2))


@cache
def basis(degree):
    return tuple(s ** (degree - 2 * j) * p**j for j in range(degree // 2 + 1))


@cache
def raising(n, degree):
    source = basis(degree)
    target = basis(degree + n)
    multiplier = (n + 5) * power(n) + sum(
        (power(k) * power(n - k) for k in range(1, n)), S.Integer(0)
    )
    columns = []
    for f in source:
        value = S.Poly(S.expand(power(n + 1) * S.diff(f, s)
                               + p * power(n) * S.diff(f, p)
                               + multiplier * f), s, p)
        columns.append([value.coeff_monomial(monomial) for monomial in target])
    return S.Matrix(len(target), len(source), lambda i, j: columns[j][i])


def lowering(n, degree):
    return raising(n, degree - n).T


def main():
    h, base = 13, 6
    degree = h - base
    offsets = {}
    size = 0
    for n in range(1, degree + 1):
        offsets[n] = size
        size += len(basis(degree - n))
    d0 = S.zeros(size, len(basis(degree)))
    for n, offset in offsets.items():
        matrix = lowering(n, degree)
        d0[offset:offset + matrix.rows, :] = matrix
    blocks = []
    pair_labels = []
    for n in range(1, degree):
        for m in range(n + 1, degree + 1):
            if n + m > degree:
                continue
            dimension = len(basis(degree - n - m))
            block = S.zeros(dimension, size)
            an = lowering(n, degree - m)
            am = lowering(m, degree - n)
            block[:, offsets[m]:offsets[m] + an.cols] += an
            block[:, offsets[n]:offsets[n] + am.cols] -= am
            block[:, offsets[n + m]:offsets[n + m] + dimension] -= (n - m) * S.eye(dimension)
            blocks.append(block)
            pair_labels.extend([[n, m, j] for j in range(dimension)])
    d1 = S.Matrix.vstack(*blocks)
    assert d1 * d0 == S.zeros(d1.rows, d0.cols)
    r0, r1 = d0.rank(), d1.rank()
    answer = {
        "r": 2, "weight": h, "relative_degree": degree,
        "dimension_C0": d0.cols, "dimension_C1": size, "dimension_C2": d1.rows,
        "rank_d0": r0, "rank_d1": r1,
        "dimension_H1": size - r0 - r1,
        "cochain_offsets": offsets,
        "two_cochain_rows": pair_labels,
        "d0": [[str(x) for x in d0.row(i)] for i in range(d0.rows)],
        "d1": [[str(x) for x in d1.row(i)] for i in range(d1.rows)],
        "d0_pivot_columns": list(d0.rref()[1]),
        "d1_pivot_columns": list(d1.rref()[1]),
    }
    assert answer["dimension_H1"] == 0
    path = Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(answer, indent=2) + "\n")
    print(json.dumps({key: answer[key] for key in (
        "r", "weight", "dimension_C0", "dimension_C1", "dimension_C2", "rank_d0", "rank_d1", "dimension_H1"
    )}))


if __name__ == "__main__":
    main()
