"""Restricted cubic exterior-map singular spectrum in orthonormal coordinates.

Run: uv run --with numpy --with scipy python <this-file> --weight 12 15 20
This examines E3 on two tangent and one normal matrix factor, not VOA positivity.
"""

import argparse
import json
from functools import lru_cache
from math import sqrt

import numpy as np
from scipy.linalg import null_space


@lru_cache(None)
def tangent(n):
    norm = (n**3 - n) / 12
    return {(i, n-i): sqrt(i*(n-i)/norm) for i in range(1, n)}


@lru_cache(None)
def normal(n):
    indices = [(i, n-i) for i in range(1, n//2+1)]
    metric = np.array([i*j/(2 if i == j else 1) for i, j in indices])
    tangent_row = np.sqrt(metric)[None, :]
    orthogonal = null_space(tangent_row)
    vectors = []
    for column in orthogonal.T:
        pair = {}
        for (i, j), coefficient in zip(indices, column):
            pair[i, j] = coefficient * (sqrt(2) if i == j else 1)
            if i != j:
                pair[j, i] = coefficient
        vectors.append(pair)
    return vectors


def multiply(state, pair):
    result = {}
    for (left, right), coefficient in state.items():
        for (i, j), factor in pair.items():
            if i in left or j in right:
                continue
            parity = len(right) + sum(k > i for k in left) + sum(k > j for k in right)
            key = (tuple(sorted((*left, i))), tuple(sorted((*right, j))))
            result[key] = result.get(key, 0.0) + (-1)**parity * coefficient * factor
    return {key: value for key, value in result.items() if abs(value) > 1e-13}


@lru_cache(None)
def two_tangent(a, b):
    result = multiply(multiply({((), ()): 1.0}, tangent(a)), tangent(b))
    if a == b:
        result = {key: value/sqrt(2) for key, value in result.items()}
    return result


def inspect(weight, full=False):
    columns = []
    for a in range(2, weight-5):
        for b in range(a, weight-a-3):
            n = weight-a-b
            for vector in normal(n):
                columns.append(multiply(two_tangent(a, b), vector))
    states = sorted(set().union(*(column.keys() for column in columns))) if columns else []
    index = {state: i for i, state in enumerate(states)}
    matrix = np.zeros((len(states), len(columns)))
    for j, column in enumerate(columns):
        for state, coefficient in column.items():
            matrix[index[state], j] = coefficient
    singular = np.linalg.svd(matrix, compute_uv=False)
    eigenvalues = singular**2
    record = {"weight": weight, "input_dimension": len(columns),
            "output_dimension": len(states), "max_norm_squared": float(eigenvalues[0]) if len(eigenvalues) else 0,
            "top_eigenvalues": eigenvalues[:8].tolist()}
    if full:
        record["spectrum"] = eigenvalues[eigenvalues > 1e-9].tolist()
    return record


def quasiprimary(weight):
    current = inspect(weight, full=True)
    previous = inspect(weight-1, full=True)
    remaining = current.pop("spectrum")
    for eigenvalue in previous["spectrum"]:
        index = min(range(len(remaining)), key=lambda i: abs(remaining[i]-eigenvalue))
        assert abs(remaining[index]-eigenvalue) < 1e-7
        remaining.pop(index)
    current["new_quasiprimary_spectrum"] = remaining
    return current


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--weight", nargs="+", type=int, default=[12, 15, 18, 20, 24])
    parser.add_argument("--quasiprimary", action="store_true")
    args = parser.parse_args()
    for weight in args.weight:
        print(json.dumps(quasiprimary(weight) if args.quasiprimary else inspect(weight)), flush=True)
