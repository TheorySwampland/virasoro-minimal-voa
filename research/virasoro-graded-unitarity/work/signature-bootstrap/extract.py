"""Extract the existing Kent evidence used by the Lee–Yang bootstrap."""

from hashlib import sha256
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "algebraic" / "signature-comparison.json"
source_bytes = SOURCE.read_bytes()
source = next(row for row in json.loads(source_bytes) if row["q"] == 5)


def layer_dimension(length, weight):
    excess = weight - length * (length + 1)
    if excess < 0:
        return 0
    coefficients = [1] + [0] * excess
    for part in range(1, length + 1):
        for degree in range(part, excess + 1):
            coefficients[degree] += coefficients[degree - part]
    return coefficients[excess]


rows = []
for weight in range(30, 44):
    dimensions = [layer_dimension(length, weight) for length in range(7)]
    signed_dimension = sum((-1) ** length * value
                           for length, value in enumerate(dimensions))
    rows.append({"weight": weight, "dimension_by_length": dimensions,
                 "kent_signature": source["kent"][weight],
                 "signed_dimension": signed_dimension,
                 "match": signed_dimension == source["kent"][weight]})

certificate = {
    "q": 5,
    "source": str(SOURCE.relative_to(HERE.parent.parent.parent)),
    "source_sha256": sha256(source_bytes).hexdigest(),
    "source_record_completed": source["matches"],
    "new_full_filtration_weight_range": [23, 43],
    "bootstrap_signature_range": [30, 43],
    "rows": rows,
    "passed": all(row["match"] for row in rows),
    "scope": "Dimension/signature extraction; analytic nondegeneracy and sign deduction in README.md.",
}
(HERE / "certificate.json").write_text(json.dumps(certificate, indent=2) + "\n")
print(json.dumps({"passed": certificate["passed"], "rows": len(rows)}))
