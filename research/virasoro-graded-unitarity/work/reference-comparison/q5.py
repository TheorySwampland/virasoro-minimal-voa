"""New exact degree-five Lee--Yang comparison with the linear exterior metric.

Only requested weights are evaluated. Previous degree-three/four comparisons
are not repeated. Stops immediately if a negative direction is found.
"""

import hashlib
import argparse
import json
import sys
import time
from math import prod
from pathlib import Path

from flint import fmpq,fmpq_mat

sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
WORK=HERE.parent
sys.path.insert(0,str(WORK/'computation'))
from gram import Vacuum,partitions,inertia
sys.path.insert(0,str(WORK/'cluster-resummation'/'exterior'))
from comparison import pure_image


def admissible(state):
    return all(a-b>=2 for a,b in zip(state,state[1:]))


def rows(matrix):
    return [[matrix[i,j] for j in range(matrix.ncols())] for i in range(matrix.nrows())]


def encode(matrix):
    return [[str(x) for x in row] for row in rows(matrix)]


def positive_pivots(matrix):
    data=rows(matrix);pivots=[]
    for k in range(len(data)):
        pivot=data[k][k]
        if pivot<=0:return None
        pivots.append(str(pivot))
        for i in range(k+1,len(data)):
            factor=data[i][k]/pivot
            for j in range(i,len(data)):
                data[i][j]-=factor*data[k][j]
                data[j][i]=data[i][j]
    return pivots


def inspect(weight,p=5):
    started=time.monotonic();vacuum=Vacuum(-fmpq(22,5))
    lower=sorted((s for s in partitions(weight) if len(s)<p and admissible(s)),key=lambda s:(len(s),s))
    upper=sorted(s for s in partitions(weight) if len(s)==p and admissible(s))
    basis=lower+upper;n=len(basis);k=len(lower)
    print(json.dumps({'starting_weight':weight,'lower_dimension':k,'layer_dimension':len(upper)}),flush=True)
    gram=[[fmpq(0) for _ in basis] for _ in basis]
    for i in range(n):
        for j in range(i+1):gram[i][j]=gram[j][i]=vacuum.inner(basis[i],basis[j])
    a=fmpq_mat([row[:k] for row in gram[:k]])
    b=fmpq_mat([row[k:] for row in gram[:k]])
    d=fmpq_mat([row[k:] for row in gram[k:]])
    lower_inertia=list(inertia(rows(a)))
    expected=[sum(len(s)%2==0 for s in lower),sum(len(s)%2==1 for s in lower),0]
    assert lower_inertia==expected
    h=(-1)**p*(d-b.transpose()*a.inv()*b)
    images=[dict(pure_image(state)) for state in upper]
    q=fmpq_mat([[sum((value*right.get(word,0)*prod(index for flavor,index in word)
                     for word,value in left.items()),0) for right in images] for left in images])
    alpha=fmpq(11,5)
    difference=h-alpha**p*q
    result={'q':5,'m':1,'c':'-22/5','p':p,'weight':weight,'alpha':'11/5',
            'lower_basis':[list(s) for s in lower],'basis':[list(s) for s in upper],
            'lower_dimension':k,'layer_dimension':len(upper),
            'lower_inertia':lower_inertia,'H':encode(h),'Q':encode(q),
            'difference':encode(difference),'difference_inertia':list(inertia(rows(difference))),
            'difference_positive_pivots':positive_pivots(difference),
            'reference_inertia':list(inertia(rows(q))),
            'seconds':time.monotonic()-started}
    if result['difference_inertia'][1]:
        from comparison import congruence
        import sympy as s
        result['negative_witness_certificate']=congruence(s.Matrix(encode(difference)))
    Vacuum.insert.cache_clear();Vacuum.act.cache_clear();Vacuum.inner.cache_clear()
    return result


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--weight',type=int,nargs='+',default=[30,32,34])
    parser.add_argument('--append',action='store_true')
    args=parser.parse_args()
    path=HERE/'q5.jsonl'
    records=[json.loads(line) for line in path.read_text().splitlines()] if args.append else []
    assert not {r['weight'] for r in records}&set(args.weight)
    with path.open('a' if args.append else 'w') as output:
        for weight in args.weight:
            record=inspect(weight);records.append(record)
            output.write(json.dumps(record)+'\n');output.flush()
            print(json.dumps({key:record[key] for key in ['q','p','weight','layer_dimension','difference_inertia',
                                                         'difference_positive_pivots','seconds']}),flush=True)
            if record['difference_inertia'][1]:break
    result={'status':'counterexample' if any(r['difference_inertia'][1] for r in records) else 'passed',
            'q':5,'p':5,'weights':[r['weight'] for r in records],
            'candidate':'H_(5,5,h) >= (11/5)^5 Q_(1,5,h)',
            'data_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
            'scope':'Only these new finite matrix blocks; no all-weight or all-length implication is inferred.',
            'review_status':'exact comparison experiment; not independently reviewed'}
    (HERE/'q5-certificate.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2),flush=True)


if __name__=='__main__':main()
