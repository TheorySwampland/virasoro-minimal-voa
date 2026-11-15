"""Exact even mixed-spin clustered recoupling forms.

Run: uv run --with python-flint python <this-file>
The finite prefix is paired with a separate all-degree tail proof.
"""

from pathlib import Path
import sys
import json

from flint import fmpq

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "q7-recoupling" / "racah"))
from refined import multiply, power, midpoint, zw, vandermonde
from finite import coupled_vector, inner, positive_ldl, rising


def matrix(total, bound=fmpq(3, 10)):
    assert total >= 6 and total % 2 == 0
    basis = [multiply(vandermonde, multiply(power(midpoint, total-6-2*k),
                                            power(zw, 2*k)))
             for k in range((total-6)//2+1)]
    channels = [coupled_vector(j, total) for j in range(total+1)]
    norms = [inner(v, v) for v in channels]
    overlap = [[inner(g, v) for v in channels] for g in basis]
    assert all(row[0] == 0 and row[1] == 0 for row in overlap)
    result = []
    for i, left in enumerate(basis):
        row = []
        for k, right in enumerate(basis):
            value = sum((fmpq((-1)**j*rising(4, j), rising(8, j))
                         * overlap[i][j]*overlap[k][j]/norms[j]
                         for j in range(2, total+1)), start=fmpq(0))
            row.append(bound*inner(left, right)-2*value)
        result.append(row)
    return result


if __name__ == "__main__":
    records = []
    for total, bound in [(6, fmpq(1, 3)), (8, fmpq(1, 3)),
                         (10, fmpq(1, 3)), (12, fmpq(3, 10))]:
        pivots = positive_ldl(matrix(total, bound))
        records.append({"N": total, "bound": str(bound),
                        "positive_ldl_pivots": [str(p) for p in pivots]})
        print(total, "bound", bound, "positive pivots", len(pivots), flush=True)
    zero = matrix(6, fmpq(0))[0][0]
    norm = matrix(6, fmpq(1))[0][0]-zero
    output = {"prefix": records,
              "N6_counterexample": {"vector": "(X-z)^2(X-w)^2(z-w)^2",
                                     "norm_squared": str(norm),
                                     "rayleigh_quotient": str(-zero/norm)}}
    (HERE / "finite-certificate.json").write_text(json.dumps(output, indent=2)+"\n")
