"""Exact counterexample to the literal FNO-PBW continuous-charge chamber.

Run: uv run --with python-flint python <this-file>
This tests a fixed admissible PBW section away from its minimal central charge.
"""

import json
from math import factorial
from pathlib import Path
import sys

from flint import fmpq, fmpq_mat


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "computation"))
from gram import Vacuum, add_scaled, inertia, partitions


WEIGHT = 20
BASIS = sorted(
    (word for word in partitions(WEIGHT)
     if len(word) <= 3
     and all(word[i] - word[i+1] >= 2 for i in range(len(word)-1))),
    key=lambda word: (len(word), word),
)
LOWER = sum(len(word) <= 2 for word in BASIS)
TOP = {(9, 7, 4): 1, (10, 6, 4): 2, (10, 7, 3): 2}


def plane_gram(vacuum):
    towers = []
    for word in BASIS:
        tower = [{word: fmpq(1)}]
        while tower[-1]:
            successor = {}
            for state, coefficient in tower[-1].items():
                add_scaled(successor, vacuum.act(1, state), coefficient)
            if not successor:
                break
            tower.append(successor)
        towers.append(tower)
    matrix = []
    for left in towers:
        row = []
        for right in towers:
            value = fmpq(0)
            for j in range(min(len(left), len(right))):
                value += sum((a*b*vacuum.inner(v, w)
                              for v, a in left[j].items()
                              for w, b in right[j].items()), fmpq(0)) / factorial(j)**2
            row.append(value)
        matrix.append(row)
    return matrix


def record(charge):
    vacuum = Vacuum(charge)
    matrix = [[vacuum.inner(a, b) for b in BASIS] for a in BASIS]
    lower = fmpq_mat([row[:LOWER] for row in matrix[:LOWER]])
    vector = fmpq_mat([[fmpq(TOP.get(word, 0))] for word in BASIS])
    gram = fmpq_mat(matrix)
    lower_pairing = fmpq_mat([[sum(matrix[i][j]*vector[j, 0]
                                     for j in range(len(BASIS)))]
                             for i in range(LOWER)])
    correction = lower.inv() * lower_pairing
    residual = fmpq_mat([[vector[i, 0] - (correction[i, 0] if i < LOWER else 0)]
                        for i in range(len(BASIS))])
    paired = gram * residual
    assert all(paired[i, 0] == 0 for i in range(LOWER))
    norm = (residual.transpose() * paired)[0, 0]
    result = {
        "central_charge": str(charge),
        "lower_inertia": list(inertia([row[:LOWER] for row in matrix[:LOWER]])),
        "full_inertia": list(inertia(matrix)),
        "projected_witness_norm": str(norm),
        "lower_projection_coefficient": [str(correction[i, 0]) for i in range(LOWER)],
    }
    if charge == -6:
        assert norm > 0
        assert result["lower_inertia"] == [8, 1, 0]
        assert result["full_inertia"] == [9, 10, 0]
        result["gram_matrix"] = [[str(entry) for entry in row] for row in matrix]
        plane = plane_gram(vacuum)
        plane_lower = fmpq_mat([row[:LOWER] for row in plane[:LOWER]])
        plane_pairing = fmpq_mat([[sum(plane[i][j]*vector[j, 0]
                                         for j in range(len(BASIS)))]
                                 for i in range(LOWER)])
        plane_correction = plane_lower.inv() * plane_pairing
        plane_residual = fmpq_mat([
            [vector[i, 0] - (plane_correction[i, 0] if i < LOWER else 0)]
            for i in range(len(BASIS))
        ])
        plane_paired = fmpq_mat(plane) * plane_residual
        assert all(plane_paired[i, 0] == 0 for i in range(LOWER))
        plane_norm = (plane_residual.transpose() * plane_paired)[0, 0]
        plane_lower_inertia = list(inertia([row[:LOWER] for row in plane[:LOWER]]))
        plane_full_inertia = list(inertia(plane))
        assert plane_norm > 0
        assert plane_lower_inertia == [8, 1, 0]
        assert plane_full_inertia == [9, 10, 0]
        result["plane_pairing"] = {
            "formula": "B(a,b)=sum_j S(L1^j a,L1^j b)/(j!)^2",
            "lower_inertia": plane_lower_inertia,
            "full_inertia": plane_full_inertia,
            "projected_witness_norm": str(plane_norm),
            "lower_projection_coefficient": [str(plane_correction[i, 0]) for i in range(LOWER)],
            "gram_matrix": [[str(entry) for entry in row] for row in plane],
        }
    if charge == -8:
        assert result["lower_inertia"] == [8, 1, 0]
        assert result["full_inertia"] == [8, 11, 0]
    Vacuum.act.cache_clear()
    Vacuum.insert.cache_clear()
    Vacuum.inner.cache_clear()
    return result


if __name__ == "__main__":
    output = {
        "m": 1,
        "associated_minimal_q": 5,
        "weight": WEIGHT,
        "basis": [list(word) for word in BASIS],
        "lower_dimension": LOWER,
        "top_witness": [[list(word), coefficient] for word, coefficient in TOP.items()],
        "record": [record(-6), record(-8)],
    }
    (HERE / "literal-certificate.json").write_text(json.dumps(output, indent=2) + "\n")
    for item in output["record"]:
        print("c =", item["central_charge"], "lower inertia =", item["lower_inertia"],
              "full inertia =", item["full_inertia"])
        print("projected witness norm =", item["projected_witness_norm"])
        if "plane_pairing" in item:
            print("plane projected witness norm =",
                  item["plane_pairing"]["projected_witness_norm"])
