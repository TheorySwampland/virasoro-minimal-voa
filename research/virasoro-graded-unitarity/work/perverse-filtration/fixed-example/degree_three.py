"""The degree-three compact-image input needed for semismall subtraction.

Finite q=5,7 characters are reused from the parent's saved calculation.
The symbolic affine-in-q character certifies the entire tail q>=9.
"""

from collections import Counter
from pathlib import Path
import json


HERE=Path(__file__).resolve().parent
# Load the pure character functions without rerunning degree-four output.
namespace={}
exec((HERE/"tangent.py").read_text().split("components = {}")[0],namespace)
source=json.loads((HERE.parent/"isolated.json").read_text())
saved={}
for row in source:
    if row["degree"]==3 and row["q"] in (5,7):
        for point in row["isolated"]+row["positive_dimensional_labels"]:
            pair=tuple(tuple(shape) for shape in point["pair"])
            saved[row["q"],pair]=point

rows=[]
distributions={label:Counter() for label in ("q5","q7","q_ge_9")}
for n in range(4):
    for left in namespace["partitions"](n):
        for right in namespace["partitions"](3-n):
            pair=(left,right)
            character=namespace["tangent"](namespace["grading"](pair))
            kind="A1" if n>=2 else "point"
            row={"pair":pair,"component":kind,
                 "character":[{"a":a,"b":b,"multiplicity":m}
                              for (a,b),m in sorted(character.items())]}
            for label,signs in (
                ("q5",namespace["saved_signature"](5,pair,saved)),
                ("q7",namespace["saved_signature"](7,pair,saved)),
                ("q_ge_9",namespace["signature_q_ge_9"](character))):
                positive,negative,zero=signs
                assert zero==(1 if kind=="A1" else 0)
                shift=12-2*positive
                row[label]={"positive":positive,"negative":negative,
                            "zero":zero,"hyperbolic_shift":shift}
                if kind=="point":
                    distributions[label][shift]+=1
            rows.append(row)

result={"degree":3,"geometric_components":{"A1":5,"point":5},
        "finite_source":"../isolated.json",
        "compact_image_shift_distribution":{label:dict(sorted(counts.items()))
                                             for label,counts in distributions.items()},
        "rows":rows}
(HERE/"degree-three.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({key:value for key,value in result.items() if key!="rows"}))
