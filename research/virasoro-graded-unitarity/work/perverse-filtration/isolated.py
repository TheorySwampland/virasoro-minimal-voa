"""Isolated rational-torus fixed points and their displacement statistic.

This enumerates only bipartitions through the first discriminating degree.
Zero tangent weights are retained as unresolved positive-dimensional components.
"""

from collections import Counter
from pathlib import Path
import json


def partitions(n, bound=None):
    if n == 0:
        yield ()
        return
    if bound is None:
        bound = n
    for head in range(min(n, bound), 0, -1):
        for tail in partitions(n-head, head):
            yield (head,) + tail


def tangent(q, grading):
    s = 2-q
    out = Counter()
    for k in grading:
        for l in grading:
            out[2+k-l] += 1
            out[-q+k-l] += 1
            out[k-l] -= 1
            out[s+k-l] -= 1
        for w in (0, s):
            out[w-k] += 1
            out[s+k-w] += 1
    out = {key: value for key, value in out.items() if value}
    assert all(value > 0 for value in out.values())
    assert sum(out.values()) == 4*len(grading)
    return out


def grading(q, first, second):
    return [offset+2*col-q*row
            for offset, shape in ((0, first), (2-q, second))
            for row, length in enumerate(shape)
            for col in range(length)]


rows = []
for q in (5, 7, 9):
    for degree in range(5):
        isolated = []
        unresolved = []
        counts = Counter()
        for first_size in range(degree+1):
            for first in partitions(first_size):
                for second in partitions(degree-first_size):
                    weights = tangent(q, grading(q, first, second))
                    npositive = sum(value for key, value in weights.items() if key > 0)
                    row = {"pair": [first, second], "grading": grading(q, first, second),
                           "tangent": weights,
                           "half_displacement": 2*degree-npositive}
                    if weights.get(0, 0):
                        unresolved.append(row)
                    else:
                        isolated.append(row)
                        counts[row["half_displacement"]] += 1
        rows.append({"q": q, "degree": degree,
                     "isolated_by_half_displacement": dict(sorted(counts.items())),
                     "isolated": isolated, "positive_dimensional_labels": unresolved})

out = Path(__file__).with_suffix(".json")
out.write_text(json.dumps(rows, indent=2)+"\n")
for row in rows:
    print(json.dumps({key: row[key] for key in ("q", "degree", "isolated_by_half_displacement")}))
