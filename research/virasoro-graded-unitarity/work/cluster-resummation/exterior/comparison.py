"""Exact bounded comparison with the one-color linear exterior reference.

Run: uv run --with python-flint --with sympy python <this-file>
Stops after a negative direction, or after the three requested blocks.
"""

from collections import defaultdict
from functools import cache
import json
from math import prod
from pathlib import Path
import sys

import sympy as s

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "computation"))
from gram import Vacuum, partitions


def admissible(state):
    return all(a-b >= 2 for a,b in zip(state,state[1:]))


def exterior(word):
    if len(word) != len(set(word)):
        return None, 0
    inversion = sum(word[i] > word[j] for i in range(len(word))
                    for j in range(i+1,len(word)))
    return tuple(sorted(word)), (-1)**inversion


@cache
def pure_image(modes):
    if not modes:
        return (((), 1),)
    result = defaultdict(int)
    n = modes[0]
    for word, coefficient in pure_image(modes[1:]):
        for i in range(1,n):
            target, sign = exterior(word+((0,i),(1,n-i)))
            if sign:
                result[target] -= coefficient*sign
    return tuple((word, coefficient) for word,coefficient in result.items() if coefficient)


def reference_gram(basis):
    vectors = [dict(pure_image(state)) for state in basis]
    return s.Matrix([[sum(coefficient*right.get(word,0)*prod(i for flavor,i in word)
                           for word,coefficient in left.items())
                      for right in vectors] for left in vectors])


def layer_gram(h,p):
    vacuum = Vacuum("-22/5")
    lower = sorted((t for t in partitions(h) if admissible(t) and len(t)<p),
                   key=lambda t:(len(t),t))
    upper = sorted(t for t in partitions(h) if admissible(t) and len(t)==p)
    basis = lower+upper
    full = s.Matrix([[s.Rational(str(vacuum.inner(a,b))) for b in basis] for a in basis])
    k=len(lower)
    c=full[k:,k:]
    if k:
        c-=full[k:,:k]*full[:k,:k].inv()*full[:k,k:]
    return upper,(-1)**p*c


def congruence(matrix):
    a=matrix.copy()
    t=s.eye(a.rows)
    pivots=[]
    for k in range(a.rows):
        index=next((i for i in range(k,a.rows) if a[i,i]!=0),None)
        if index is None:
            pair=next(((i,j) for i in range(k,a.rows) for j in range(i+1,a.rows)
                       if a[i,j]!=0),None)
            if pair is None:
                return {"positive":len(pivots),"zero":a.rows-k,"pivots":list(map(str,pivots))}
            i,j=pair
            witness=t[:,i]-s.sign(a[i,j])*t[:,j]
            return {"negative_witness":[str(x) for x in witness],
                    "witness_norm":str((witness.T*matrix*witness)[0]),
                    "pivots":list(map(str,pivots))}
        if index!=k:
            a.row_swap(index,k);a.col_swap(index,k);t.col_swap(index,k)
        d=a[k,k]
        if d<0:
            witness=t[:,k]
            return {"negative_witness":[str(x) for x in witness],"witness_norm":str(d),
                    "pivots":list(map(str,pivots))}
        pivots.append(d)
        for j in range(k+1,a.rows):
            factor=a[k,j]/d
            t[:,j]=t[:,j]-factor*t[:,k]
        for i in range(k+1,a.rows):
            for j in range(i,a.rows):
                a[i,j]=a[j,i]=a[i,j]-a[i,k]*a[k,j]/d
        for i in range(k+1,a.rows):
            a[i,k]=a[k,i]=0
    return {"positive":len(pivots),"zero":0,"pivots":list(map(str,pivots))}


def matrix_strings(matrix):
    return [[str(x) for x in row] for row in matrix.tolist()]


def main():
    alpha=s.Rational(11,5)
    output=[]
    for p,h in [(3,14),(3,18),(4,24)]:
        basis,H=layer_gram(h,p)
        Q=reference_gram(basis)
        difference=H-alpha**p*Q
        record={"p":p,"weight":h,"basis":basis,"alpha":str(alpha),
                "H":matrix_strings(H),"Q":matrix_strings(Q),
                "difference":matrix_strings(difference),
                "certificate":congruence(difference)}
        output.append(record)
        (HERE/"comparison.json").write_text(json.dumps(output,indent=2)+"\n")
        print(json.dumps({"p":p,"weight":h,"dimension":len(basis),
                          "certificate":record["certificate"]}),flush=True)
        if "negative_witness" in record["certificate"]:
            break


if __name__=="__main__":
    main()
