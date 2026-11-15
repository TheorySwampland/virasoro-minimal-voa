"""Exact vacuum Virasoro Gram matrices and filtration inertia.

Run with: uv run --with python-flint python gram.py --q 5 7 --max-weight 16
The universal vacuum PBW basis consists of decreasing partitions with parts >=2.
At a minimal central charge its full Gram radical is removed implicitly: the
dimension of each filtered image is the rank of its columns in the full matrix.
"""

from __future__ import annotations

import argparse
import json
from functools import cache
from pathlib import Path

from flint import fmpq, fmpq_mat


@cache
def partitions(weight: int, maximum: int | None = None):
    if weight == 0:
        return ((),)
    maximum = min(weight, maximum if maximum is not None else weight)
    return tuple((part,) + tail for part in range(maximum, 1, -1)
                 for tail in partitions(weight-part, part))


def add_scaled(target, source, scale=1):
    for state, coefficient in source.items():
        target[state] = target.get(state, 0) + scale * coefficient
        if not target[state]:
            del target[state]


class Vacuum:
    def __init__(self, c):
        self.c = fmpq(c)

    @cache
    def insert(self, part, state):
        if not state:
            return {(part,): fmpq(1)} if part >= 2 else {}
        first, rest = state[0], state[1:]
        if part >= first:
            return {(part,) + state: fmpq(1)}
        result = {}
        for tail, coefficient in self.insert(part, rest).items():
            result[(first,) + tail] = coefficient
        add_scaled(result, self.insert(part + first, rest), first - part)
        return result

    @cache
    def act(self, mode, state):
        if mode < 0:
            return self.insert(-mode, state)
        if mode == 0:
            return {state: fmpq(sum(state))} if state else {}
        if not state:
            return {}
        first, rest = state[0], state[1:]
        result = {}
        for tail, coefficient in self.act(mode, rest).items():
            add_scaled(result, self.insert(first, tail), coefficient)
        add_scaled(result, self.act(mode-first, rest), mode + first)
        if mode == first:
            add_scaled(result, {rest: self.c * (mode**3-mode)/12})
        return result

    @cache
    def inner(self, left, right):
        if not left:
            return fmpq(not right)
        return sum((coefficient * self.inner(left[1:], state)
                    for state, coefficient in self.act(left[0], right).items()), fmpq(0))

    def gram(self, weight):
        basis = sorted(partitions(weight), key=lambda state: (len(state), state))
        matrix = [[fmpq(0) for _ in basis] for _ in basis]
        for i, left in enumerate(basis):
            for j in range(i+1):
                matrix[i][j] = matrix[j][i] = self.inner(left, basis[j])
        return basis, matrix


def inertia(matrix):
    """Rational congruence elimination, including genuine 2x2 pivots."""
    a = [list(row) for row in matrix]
    positive = negative = 0
    n = len(a)
    k = 0
    while k < n:
        pivot = next((i for i in range(k, n) if a[i][i]), None)
        if pivot is None:
            pair = next(((i, j) for i in range(k, n) for j in range(i+1, n)
                         if a[i][j]), None)
            if pair is None:
                break
            i, j = pair
            # Replacing e_i by e_i + e_j produces a nonzero diagonal.
            for t in range(n):
                a[i][t] += a[j][t]
            for t in range(n):
                a[t][i] += a[t][j]
            pivot = i
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            for row in a:
                row[k], row[pivot] = row[pivot], row[k]
        d = a[k][k]
        positive += d > 0
        negative += d < 0
        for i in range(k+1, n):
            factor = a[i][k]/d
            if factor:
                for j in range(i, n):
                    a[i][j] -= factor*a[k][j]
                    a[j][i] = a[i][j]
        k += 1
    return positive, negative, n-positive-negative


def inspect(q, weight, vacuum=None):
    c = fmpq(13)-fmpq(12,q)-3*q
    vacuum = vacuum or Vacuum(c)
    basis, matrix = vacuum.gram(weight)
    n = len(basis)
    record = {"q": q, "c": str(c), "weight": weight, "universal_dimension": n,
              "simple_dimension": fmpq_mat(matrix).rank() if n else 0, "filtration": []}
    previous_pos = previous_neg = previous_dim = 0
    for p in range(weight//2+1):
        indices = [i for i, state in enumerate(basis) if len(state) <= p]
        principal = [[matrix[i][j] for j in indices] for i in indices]
        pos, neg, zero = inertia(principal)
        image_dimension = fmpq_mat([[matrix[i][j] for i in range(n)] for j in indices]).rank() if indices else 0
        dim_delta = image_dimension-previous_dim
        expected = (dim_delta, 0) if p % 2 == 0 else (0, dim_delta)
        observed = (pos-previous_pos, neg-previous_neg)
        record["filtration"].append({"p": p, "dimension": image_dimension,
                                      "inertia": [pos,neg], "presentation_nullity": zero,
                                      "nondegenerate": pos+neg == image_dimension,
                                      "sign_correct": observed == expected})
        previous_pos, previous_neg, previous_dim = pos,neg,image_dimension
    return record


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--q", type=int, nargs="+", default=[5,7,9,11])
    parser.add_argument("--min-weight", type=int, default=0)
    parser.add_argument("--max-weight", type=int, default=16)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args()
    handle = args.output.open("w") if args.output else None
    try:
        for q in args.q:
            vacuum = Vacuum(fmpq(13)-fmpq(12,q)-3*q)
            for weight in range(args.min_weight,args.max_weight+1):
                record = inspect(q, weight, vacuum)
                line = json.dumps(record)
                if not args.quiet:
                    print(line, flush=True)
                if handle:
                    handle.write(line+"\n")
                    handle.flush()
            Vacuum.insert.cache_clear()
            Vacuum.act.cache_clear()
            Vacuum.inner.cache_clear()
    finally:
        if handle:
            handle.close()


if __name__ == "__main__":
    main()
