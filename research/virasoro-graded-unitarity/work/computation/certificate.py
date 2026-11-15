"""Check the finite determinant root certificate and exact scan coverage."""

import hashlib
import json
from collections import Counter
from functools import cache
from pathlib import Path

from flint import fmpq, fmpq_poly
from gram import Vacuum, add_scaled


HERE = Path(__file__).resolve().parent


def counter(entries):
    return Counter({tuple(factor): exponent for factor, exponent in entries})


@cache
def normal_order(word):
    for i in range(len(word)-1):
        a,b = word[i:i+2]
        if a < b:
            result = dict(normal_order(word[:i]+(b,a)+word[i+2:]))
            add_scaled(result, normal_order(word[:i]+(a+b,)+word[i+2:]), b-a)
            return result
    return {word:fmpq(1)} if not word or word[-1]>=2 else {}


def action(vacuum, mode, vector):
    result = {}
    for state, coefficient in vector.items():
        add_scaled(result, vacuum.act(mode, state), coefficient)
    normalized = {}
    for word,coefficient in result.items():
        add_scaled(normalized,normal_order(word),coefficient)
    return normalized


def main():
    path = HERE / "determinant.jsonl"
    rows = [json.loads(line) for line in path.read_text().splitlines()]
    records = {(row["p"], row["weight"]): row for row in rows}
    assert set(records) == {(p,h) for p in range(1,4) for h in range(35)}
    shift = fmpq_poly([-fmpq(22,5),-1])
    exceptional = ("68/7","1")
    boundary = ("22/5","1")
    factor_count = 0
    for (p,h), row in records.items():
        def factors(i,j):
            return counter(records[i,j]["determinant_factors"]) if (i,j) in records else Counter()
        expected = factors(p,h)
        expected.update(factors(p-1,h-1))
        expected.subtract(factors(p-1,h))
        expected.subtract(factors(p,h-1))
        expected = Counter({key:value for key,value in expected.items() if value})
        observed = counter(row["qp_layer_factors"])
        assert expected == observed
        assert observed[exceptional] == (1 if (p,h)==(3,6) else 0)
        expected_boundary = int((p,h)==(2,4) or (p==3 and h>=6 and h!=7))
        assert observed[boundary] == expected_boundary
        for coefficients, exponent in row["qp_layer_factors"]:
            if tuple(coefficients) == exceptional:
                continue
            polynomial = fmpq_poly([fmpq(s) for s in coefficients])
            transformed = polynomial(shift)
            signs = {1 if coefficient > 0 else -1 for coefficient in transformed if coefficient}
            assert len(signs) == 1, (p,h,coefficients)
            if tuple(coefficients) != boundary:
                assert transformed[0] != 0, (p,h,coefficients)
            factor_count += 1
    # These two exact singular vectors give genuine radical directions at
    # the boundary charges. Their sl2 descendants remain inside the filtration.
    singular = {
        5: {(2,2):fmpq(1),(4,): -fmpq(3,5)},
        7: {(2,2,2):fmpq(1),(4,2):-fmpq(11,7),
            (3,3):-fmpq(1,7),(6,):-fmpq(38,49)},
    }
    for q, vector in singular.items():
        vacuum = Vacuum(fmpq(13)-fmpq(12,q)-3*q)
        weight = q-1
        assert all(not action(vacuum,n,vector) for n in range(1,weight+1))
    scan_path = HERE / "scan.jsonl"
    scan = [json.loads(line) for line in scan_path.read_text().splitlines()]
    assert {(r["q"],r["weight"]) for r in scan} == {(q,h) for q in range(5,18,2) for h in range(23)}
    assert all(f["nondegenerate"] and f["sign_correct"] for r in scan for f in r["filtration"])
    output = {
        "status":"passed",
        "arithmetic":"exact FLINT rational and rational polynomial",
        "determinant_weight_range":[0,34],
        "determinant_length_range":[1,3],
        "determinant_records":len(rows),
        "shifted_factor_occurrences_checked":factor_count,
        "shift":"c=-22/5-x",
        "exception":"c+68/7 occurs once, only in the p=3,h=6 qp layer",
        "boundary":"c+22/5 occurs once at p=2,h=4 and at p=3,h>=6,h!=7",
        "scan_q":[5,7,9,11,13,15,17],
        "scan_weight_range":[0,22],
        "scan_records":len(scan),
        "scan_filtration_checks":sum(len(r["filtration"]) for r in scan),
        "singular_vector_action_checks":"all positive modes up to weights 4 and 6 vanish",
        "determinant_sha256":hashlib.sha256(path.read_bytes()).hexdigest(),
        "scan_sha256":hashlib.sha256(scan_path.read_bytes()).hexdigest(),
        "review_status":"computer-assisted result; not independently reviewed",
    }
    (HERE / "certificate.json").write_text(json.dumps(output,indent=2)+"\n")
    print(json.dumps(output,indent=2))


if __name__ == "__main__":
    main()
