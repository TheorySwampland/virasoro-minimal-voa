"""Exact fermion-sector decomposition of the exported quartic anchor vectors."""

from collections import defaultdict
from fractions import Fraction as F
from functools import cache
import json
from math import prod
from pathlib import Path


def exterior(word):
    if len(word) != len(set(word)):
        return None, 0
    inversion = sum(word[i] > word[j] for i in range(len(word))
                    for j in range(i + 1, len(word)))
    return tuple(sorted(word)), (-1) ** inversion


@cache
def action(n, word):
    result = defaultdict(int)
    for j, (flavor, mode) in enumerate(word):
        changed = list(word)
        changed[j] = (flavor, mode + n)
        target, sign = exterior(changed)
        if sign:
            result[target] += mode * sign
    for mode in range(1, n):
        target, sign = exterior(list(word) + [(0, n - mode), (1, mode)])
        if sign:
            result[target] -= sign
    return tuple((word, coefficient) for word, coefficient in result.items()
                 if coefficient)


@cache
def image(modes):
    if not modes:
        return (((), 1),)
    result = defaultdict(int)
    for word, coefficient in image(modes[1:]):
        for target, factor in action(modes[0], word):
            result[target] += coefficient * factor
    return tuple((word, coefficient) for word, coefficient in result.items()
                 if coefficient)


def vector(terms):
    result = defaultdict(F)
    for modes, coefficient in terms:
        for word, factor in image(tuple(modes)):
            result[word] += F(coefficient) * factor
    return {word: coefficient for word, coefficient in result.items()
            if coefficient}


def sector(left, right, pairs):
    return sum(coefficient * right.get(word, 0) * (-1) ** pairs
               * prod(mode for flavor, mode in word)
               for word, coefficient in left.items() if len(word) == 2 * pairs)


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    rows = json.loads((root / "quartic/fermion-lift.json").read_text())
    output = []
    for row in rows:
        answer = {"weight": row["weight"], "oscillator_gram": row["oscillator_gram"]}
        for name in ("raw_quartic", "quadratic_orthogonal_at_minus_two"):
            vectors = [vector(terms) for terms in row[name]]
            answer[name] = {
                str(2 * pairs): [[str(sector(left, right, pairs)) for right in vectors]
                                for left in vectors]
                for pairs in range(1, 5)
            }
        output.append(answer)
        print(json.dumps(answer), flush=True)
    (Path(__file__).parent / "sector.json").write_text(json.dumps(output, indent=2) + "\n")
