"""Exact scalar Volterra norm and its global quasiprimary projection.

This computes a rank-one map, not a finite cutoff positivity test.
"""

import argparse
import json
from collections import Counter
from functools import cache
from itertools import product
from math import comb,factorial
from pathlib import Path

from flint import fmpq

HERE=Path(__file__).resolve().parent


@cache
def partitions_exact(total,length,maximum=None):
    if length==0:return ((),) if total==0 else ()
    maximum=min(total-2*(length-1),maximum if maximum is not None else total)
    return tuple((n,)+tail for n in range(maximum,1,-1)
                 for tail in partitions_exact(total-n,length-1,n))


@cache
def splits(word):
    counts=sorted(Counter(word).items(),reverse=True)
    output=[]
    for selected in product(*(range(m+1) for _,m in counts)):
        left=tuple(n for (n,_),m in zip(counts,selected) for _ in range(m))
        right=tuple(n for (n,m),k in zip(counts,selected) for _ in range(m-k))
        output.append((left,right))
    return tuple(output)


@cache
def hill(word):
    if not word:return fmpq(1)
    total=sum(word)
    result=fmpq(0)
    for n in set(word):
        index=word.index(n)
        result-=fmpq(n**3-n,2)*hill(word[:index]+word[index+1:])
    return result/(total*(total+1))


@cache
def reciprocal(word):
    if not word:return fmpq(1)
    return -sum((hill(left)*reciprocal(right) for left,right in splits(word) if left),fmpq(0))


@cache
def current(word):
    return sum((reciprocal(left)*reciprocal(right) for left,right in splits(word)),fmpq(0))


def full_norm(weight,degree=4):
    norm=fmpq(0)
    for word in partitions_exact(weight,degree):
        value=current(word)
        factorials=1;oscillator=fmpq(1)
        for n,multiplicity in Counter(word).items():
            factorials*=factorial(multiplicity)
            oscillator*=fmpq(n**3-n,12)**multiplicity
        norm+=value*value*factorials/oscillator
    return norm/(weight-1)**2


def projected_norm(weight,norms,degree=4):
    value=fmpq(0)
    coefficient=fmpq(1)
    for j in range(weight-2*degree+1):
        if j:
            coefficient*= -fmpq((weight-j-1)**2,j*(2*weight-j-1))
        value+=coefficient*norms[weight-j]
    return comb(2*weight-2,weight-2)*value


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--max-weight',type=int,default=40)
    parser.add_argument('--degree',type=int,default=4)
    parser.add_argument('--output',type=Path,default=HERE/'sequence.jsonl')
    args=parser.parse_args()
    norms={}
    with args.output.open('w') as output:
        for h in range(2*args.degree,args.max_weight+1):
            norms[h]=full_norm(h,args.degree)
            projected=projected_norm(h,norms,args.degree)
            record={'weight':h,'degree':args.degree,'full_functional_norm':str(norms[h]),
                    'raw_qp_two_fermion_norm':str(projected),'approx':float(projected)}
            output.write(json.dumps(record)+'\n');output.flush()
            print(json.dumps(record),flush=True)


if __name__=='__main__':main()
