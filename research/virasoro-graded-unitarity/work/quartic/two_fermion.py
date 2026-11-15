"""Rank-one two-fermion map on the full quartic QP space at existing sample weights."""

import json
import sys
from collections import Counter
from math import comb,factorial
from pathlib import Path

from sympy import Matrix,Rational
from flint import fmpq

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'computation'))
from gram import Vacuum


def extreme(word):
    result=-1
    total=word[-1]
    for mode in reversed(word[:-1]):
        result*=total-1
        total+=mode
    return result


def vector(coefficients,basis):
    result={}
    for coefficient,source in zip(coefficients,basis):
        if not coefficient:continue
        for word,value in source:
            word=tuple(word)
            result[word]=result.get(word,0)+coefficient*Rational(value)
    return {word:value for word,value in result.items() if value}


def oscillator(left,right):
    value=Rational(0)
    for word,a in left.items():
        if len(word)!=4 or word not in right:continue
        norm=Rational(1)
        for mode,count in Counter(word).items():
            norm*=factorial(count)*Rational(mode**3-mode,12)**count
        value+=a*right[word]*norm
    return value


def inspect(record):
    h=record['weight'];counts=record['qp_dimensions'];start=counts['2']+counts['3']
    lift=Matrix(record['lift']).applyfunc(Rational)
    quadratic=vector(lift[:,0],record['qp_basis'])
    quartic=[vector(lift[:,i],record['qp_basis']) for i in range(start,lift.cols)]
    metric=Matrix([[oscillator(left,right) for right in quartic] for left in quartic])
    vacuum=Vacuum(-2)
    def inner(left,right):
        return sum((a*b*Rational(str(vacuum.inner(x,y))) for x,a in left.items() for y,b in right.items()),Rational(0))
    a=inner(quadratic,quadratic)
    lower_extreme=sum(value*extreme(word) for word,value in quadratic.items())
    raw=Matrix([sum(value*extreme(word) for word,value in v.items()) for v in quartic])
    coupling=Matrix([inner(quadratic,v) for v in quartic])
    adjusted=raw-(lower_extreme/a)*coupling
    prefactor=comb(2*h-2,h-2)
    full=(prefactor*(adjusted.T*metric.inv()*adjusted))[0]
    cluster=Matrix(record['cluster_coordinates']).applyfunc(Rational)
    cluster_metric=cluster.T*metric*cluster
    cluster_extreme=cluster.T*adjusted
    restricted=(prefactor*(cluster_extreme.T*cluster_metric.inv()*cluster_extreme))[0]
    Vacuum.insert.cache_clear();Vacuum.act.cache_clear();Vacuum.inner.cache_clear()
    return {'weight':h,'full_quartic_dimension':len(quartic),
            'full_negative_two_norm':str(full),'full_negative_two_norm_approx':float(full),
            'cluster_negative_two_norm':str(restricted),'cluster_negative_two_norm_approx':float(restricted),
            'extreme_raw':[str(x) for x in raw],
            'extreme_after_quadratic':[str(x) for x in adjusted],
            'oscillator_gram':[[str(x) for x in metric.row(i)] for i in range(metric.rows)]}


def main():
    output=[inspect(json.loads(line)) for line in (HERE/'anchor.jsonl').read_text().splitlines()]
    (HERE/'two-fermion.json').write_text(json.dumps(output,indent=2)+'\n')
    for row in output:print({k:v for k,v in row.items() if k not in ['extreme_raw','extreme_after_quadratic','oscillator_gram']})


if __name__=='__main__':main()
