"""Exact ADHM tangent characters at the five degree-two rational fixed components.

A weight is represented by (a,b) for a+b*q. No sampling in q is used.
The two affine components are evaluated at their monomial point z=0.
"""

from collections import Counter
from pathlib import Path
import json


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


zero, e1, e2, s = (0, 0), (2, 0), (0, -1), (2, -1)
framing = [zero, s]
components = {
    "first_framing_B1": [zero, e1],
    "first_framing_B2": [zero, e2],
    "second_framing_B1": [s, add(s, e1)],
    "second_framing_B2": [s, add(s, e2)],
    "both_framings": [zero, s],
}


def tangent(grading):
    out = Counter()
    for k in grading:
        for l in grading:
            difference = sub(k, l)
            out[add(e1, difference)] += 1
            out[add(e2, difference)] += 1
            out[difference] -= 1
            out[add(s, difference)] -= 1
        for w in framing:
            out[sub(w, k)] += 1
            out[add(s, sub(k, w))] += 1
    out = {key: value for key, value in out.items() if value}
    assert all(value > 0 for value in out.values())
    assert sum(out.values()) == 8
    return [{"weight_constant": a, "weight_q_coefficient": b,
             "multiplicity": value}
            for (a, b), value in sorted(out.items())]


result = {name: {"grading": grading, "tangent": tangent(grading)}
          for name, grading in components.items()}
path = Path(__file__).with_name("tangent.json")
path.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
