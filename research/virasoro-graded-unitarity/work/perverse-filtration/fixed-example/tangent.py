"""Exact degree-four ADHM characters for the classified fixed components.

Weights are pairs (a,b), representing a+b*q. The geometry and compact-image
calculation are proved in README.md; this file only computes the characters.
"""

from collections import Counter
from pathlib import Path
import json


def partitions(n, largest=None):
    if n == 0:
        yield ()
        return
    if largest is None:
        largest = n
    for first in range(min(n, largest), 0, -1):
        for tail in partitions(n-first, first):
            yield (first,) + tail


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def sub(x, y):
    return x[0]-y[0], x[1]-y[1]


zero, e1, e2, symplectic = (0, 0), (2, 0), (0, -1), (2, -1)
framing = [zero, symplectic]


def grading(pair):
    return sorted(add(framing[color], (2*column, -row))
                  for color, partition in enumerate(pair)
                  for row, length in enumerate(partition)
                  for column in range(length))


def tangent(weights):
    out = Counter()
    for k in weights:
        for l in weights:
            difference = sub(k, l)
            out[add(e1, difference)] += 1
            out[add(e2, difference)] += 1
            out[difference] -= 1
            out[add(symplectic, difference)] -= 1
        for w in framing:
            out[sub(w, k)] += 1
            out[add(symplectic, sub(k, w))] += 1
    out = {key: value for key, value in out.items() if value}
    assert all(value > 0 for value in out.values())
    assert sum(out.values()) == 4*len(weights)
    return out


def signature_q_ge_9(character):
    positive = negative = zero_count = 0
    for (a,b), multiplicity in character.items():
        value_at_9 = a+9*b
        if a == b == 0:
            zero_count += multiplicity
        elif value_at_9 > 0 and b >= 0:
            positive += multiplicity
        elif value_at_9 < 0 and b <= 0:
            negative += multiplicity
        else:
            raise AssertionError((a,b,"sign not certified uniformly q>=9"))
    return positive, negative, zero_count


def saved_signature(q, pair, saved):
    signs = [0,0,0]
    for weight, multiplicity in saved[q, pair]["tangent"].items():
        value=int(weight)
        signs[0 if value>0 else 1 if value<0 else 2] += multiplicity
    return tuple(signs)


def component_type(pairs, q):
    if len(pairs)==2:
        return "P1_times_A1"
    left,right=pairs[0]
    n=sum(left)
    if n in (3,4):
        return "A1"
    if n==2 and left!=right:
        return "A1"
    if q==5 and not left and right==(4,):
        return "A1"
    return "point"


components = {}
for n in range(5):
    for left in partitions(n):
        for right in partitions(4-n):
            pair = (left,right)
            weights = tuple(grading(pair))
            record = components.setdefault(weights,{"monomial_points":[]})
            record["monomial_points"].append(pair)

rows=[]
source=Path(__file__).resolve().parent.parent / "isolated.json"
saved={}
for item in json.loads(source.read_text()):
    if item["degree"]==4 and item["q"] in (5,7):
        for point in item["isolated"]+item["positive_dimensional_labels"]:
            pair=tuple(tuple(shape) for shape in point["pair"])
            saved[item["q"],pair]=point
distributions={"q_ge_9":Counter(),"q7":Counter(),"q5":Counter()}
for weights, record in components.items():
    character=tangent(weights)
    row={"grading":weights,"monomial_points":record["monomial_points"],
         "character":[{"a":a,"b":b,"multiplicity":multiplicity}
                      for (a,b),multiplicity in sorted(character.items())]}
    pair=record["monomial_points"][0]
    for label, signs, q in (("q_ge_9",signature_q_ge_9(character),9),
                            ("q7",saved_signature(7,pair,saved),7),
                            ("q5",saved_signature(5,pair,saved),5)):
        positive,negative,zero_count=signs
        kind = component_type(record["monomial_points"],q)
        assert {"point":0,"A1":1,"P1_times_A1":2}[kind] == zero_count
        row[label]={"positive":positive,"negative":negative,
                    "zero":zero_count,"component":kind,
                    "hyperbolic_shift":16-2*positive}
        if kind == "point":
            distributions[label][16-2*positive]+=1
    rows.append(row)

result={"degree":4,"monomial_points":20,"graded_components":len(rows),
        "finite_source":"../isolated.json (q5 and q7 reused, not recomputed)",
        "geometry_source":"README.md (component types proved there, not inferred from tangent dimensions)",
        "compact_image_shift_distribution":{key:dict(sorted(value.items()))
                                             for key,value in distributions.items()},
        "rows":rows}
Path(__file__).with_suffix(".json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({key:value for key,value in result.items() if key!="rows"},indent=2))
