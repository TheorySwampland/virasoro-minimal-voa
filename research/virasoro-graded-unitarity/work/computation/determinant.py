"""Generic-c determinant factors for length filtration and qp quotient.

Run: uv run --with python-flint python determinant.py --max-weight 20
Only c-dependent factors are retained. The qp-layer determinant factors at
(p,h) are D(p,h)D(p-1,h-1)/[D(p-1,h)D(p,h-1)], up to nonzero constants.
"""

import argparse
import json
from collections import Counter
from pathlib import Path

from flint import fmpq_poly
from gram import Vacuum, partitions


def determinant(matrix):
    a = [list(row) for row in matrix]
    n = len(a)
    if not n:
        return fmpq_poly([1])
    previous = fmpq_poly([1])
    sign = 1
    for k in range(n-1):
        if not a[k][k]:
            pivot = next(i for i in range(k+1,n) if a[i][k])
            a[k],a[pivot] = a[pivot],a[k]
            sign *= -1
        pivot = a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                a[i][j] = (pivot*a[i][j]-a[i][k]*a[k][j])/previous
        previous = pivot
    return sign*a[-1][-1]


def factorkey(poly):
    leading = poly[poly.degree()]
    return tuple(str(coefficient/leading) for coefficient in poly)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-weight", type=int, default=20)
    parser.add_argument("--max-length", type=int, default=3)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    vacuum = Vacuum(0)
    vacuum.c = fmpq_poly([0,1])
    determinant_factors = {}
    handle = args.output.open("w") if args.output else None
    try:
        for weight in range(args.max_weight+1):
            for p in range(1,args.max_length+1):
                basis = sorted((state for state in partitions(weight) if len(state)<=p),
                               key=lambda state: (len(state),state))
                matrix = [[fmpq_poly(vacuum.inner(left,right)) for right in basis]
                          for left in basis]
                det = determinant(matrix)
                _, factors = det.factor()
                current = Counter({factorkey(poly): power for poly,power in factors})
                determinant_factors[p,weight] = current
                qp = current.copy()
                qp.update(determinant_factors.get((p-1,weight-1),{}))
                qp.subtract(determinant_factors.get((p-1,weight),{}))
                qp.subtract(determinant_factors.get((p,weight-1),{}))
                record = {"p":p,"weight":weight,"dimension":len(basis),
                          "determinant_factors":[[list(k),v] for k,v in current.items()],
                          "qp_layer_factors":[[list(k),v] for k,v in qp.items() if v]}
                line = json.dumps(record)
                print(line,flush=True)
                if handle:
                    handle.write(line+"\n")
                    handle.flush()
    finally:
        if handle:
            handle.close()


if __name__ == "__main__":
    main()
