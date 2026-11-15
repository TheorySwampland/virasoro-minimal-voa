"""Exact clustered-prefix certificate for the sharper bound Kz+Kw <= 9/32.

Run: uv run --with python-flint python <this-file>
The symbolic tail certificate covers every odd N>=35.
"""

from collections import defaultdict
from math import comb
from pathlib import Path
import json

from flint import fmpq

from finite import coupled_vector, inner, positive_ldl, rising


HERE = Path(__file__).resolve().parent
BOUND = fmpq(9, 32)
ONE = {(0, 0, 0): fmpq(1)}


def multiply(left, right):
    result = defaultdict(fmpq)
    for a, av in left.items():
        for b, bv in right.items():
            result[tuple(x+y for x, y in zip(a, b))] += av*bv
    return {key: value for key, value in result.items() if value}


def power(poly, n):
    result = ONE
    for _ in range(n):
        result = multiply(result, poly)
    return result


Xz = {(1, 0, 0): fmpq(1), (0, 1, 0): fmpq(-1)}
Xw = {(1, 0, 0): fmpq(1), (0, 0, 1): fmpq(-1)}
zw = {(0, 1, 0): fmpq(1), (0, 0, 1): fmpq(-1)}
midpoint = {(1, 0, 0): fmpq(1), (0, 1, 0): fmpq(-1, 2),
            (0, 0, 1): fmpq(-1, 2)}
vandermonde = multiply(multiply(power(Xz, 2), power(Xw, 2)), power(zw, 2))


def certificate(total, bound=BOUND):
    basis = [multiply(vandermonde, multiply(power(midpoint, total-6-2*k),
                                            power(zw, 2*k)))
             for k in range((total-7)//2+1)]
    channels = [coupled_vector(j, total) for j in range(total+1)]
    norms = [inner(v, v) for v in channels]
    overlap = [[inner(g, v) for v in channels] for g in basis]
    assert all(row[0] == 0 and row[1] == 0 for row in overlap)
    matrix = []
    for i, left in enumerate(basis):
        row = []
        for k, right in enumerate(basis):
            diagonal_pairing = sum((
                fmpq((-1)**j*rising(4, j), rising(8, j))
                * overlap[i][j]*overlap[k][j]/norms[j]
                for j in range(2, total+1)), start=fmpq(0))
            row.append(bound*inner(left, right)-2*diagonal_pairing)
        matrix.append(row)
    pivots = positive_ldl(matrix)
    return {"N": total, "dimension": len(basis), "bound": str(bound),
            "positive_ldl_pivots": [str(pivot) for pivot in pivots]}


if __name__ == "__main__":
    records = []
    for total in range(7, 35, 2):
        record = certificate(total)
        records.append(record)
        print(f"N={total}: {record['dimension']} positive clustered LDL pivots", flush=True)
    (HERE / "refined-certificate.json").write_text(json.dumps(records, indent=2)+"\n")
