"""Exact finite remainder for the all-weight q=7 recoupling estimate.

Run: uv run --with python-flint python <this-file>
No floating-point eigenvalues are used. The analytic tail covers odd N>=27.
"""

from collections import defaultdict
from functools import cache
from math import comb, factorial, prod
from pathlib import Path
import json

from flint import fmpq


HERE = Path(__file__).resolve().parent
BOUND = fmpq(2, 7)


def rising(a, n):
    return prod(range(a, a+n))


def coupled_vector(j, total):
    """Couple D4(X) and D2(z) at excitation j, then D2(w)."""
    result = defaultdict(fmpq)
    relative = total-j
    for k in range(relative+1):
        common = fmpq(comb(relative, k)*(-1)**(relative-k),
                      rising(12+2*j, k))
        for a in range(k+1):
            coefficient = common*comb(k, a)*rising(8+j, a)*rising(4+j, k-a)
            for b in range(j+1):
                key = (a+b, k-a+j-b, relative-k)
                result[key] += coefficient*comb(j, b)*(-1)**(j-b)
    return {key: value for key, value in result.items() if value}


@cache
def monomial_norm(exponents):
    return prod((fmpq(factorial(k), rising(weight, k))
                 for k, weight in zip(exponents, (8, 4, 4))), start=fmpq(1))


def inner(left, right, swap=False):
    result = fmpq(0)
    for key, value in left.items():
        target = (key[0], key[2], key[1]) if swap else key
        result += value*right.get(target, 0)*monomial_norm(key)
    return result


def positive_ldl(matrix):
    """Return exact pivots; positive pivots prove strict positive definiteness."""
    work = [row[:] for row in matrix]
    pivots = []
    for k in range(len(work)):
        pivot = work[k][k]
        assert pivot > 0, (k, str(pivot))
        pivots.append(pivot)
        for i in range(k+1, len(work)):
            for j in range(k+1, i+1):
                work[i][j] -= work[i][k]*work[j][k]/pivot
                work[j][i] = work[i][j]
    return pivots


def certificate(total):
    channels = list(range(2, total+1, 2))
    vectors = [coupled_vector(j, total) for j in channels]
    norms = [inner(v, v) for v in vectors]
    overlap = [[inner(v, w, swap=True) for w in vectors] for v in vectors]
    matrix = [[-entry for entry in row] for row in overlap]
    for i, j in enumerate(channels):
        r = fmpq(rising(4, j), rising(8, j))
        matrix[i][i] += norms[i]*(BOUND/r-1)
    pivots = positive_ldl(matrix)
    return {"N": total, "dimension": len(channels), "bound": str(BOUND),
            "positive_ldl_pivots": [str(pivot) for pivot in pivots]}


if __name__ == "__main__":
    records = []
    for total in range(7, 27, 2):
        record = certificate(total)
        records.append(record)
        print(f"N={total}: {record['dimension']} positive exact LDL pivots", flush=True)
    (HERE / "finite-certificate.json").write_text(json.dumps(records, indent=2)+"\n")
